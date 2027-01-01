// Fake transport only, including the success path. Never opens a device.
#include "firmware/src/rails.h"
#include <assert.h>
#include <stdio.h>
using rails::Plan;
struct Spy {
    int cut=-1, calls=0, writes=0;
    bool inhibit=true, on=false;
    uint16_t word[4]={}, config[4]={};
    uint16_t ioDir[2]={0,0}, ioLatch[2]={0xffff,0xffff};
    int stuck=-1,stuckReg=-1,stuckBit=0;
    bool signalWriteVerify(int addr,int reg,uint16_t value) {
        assert(!on && inhibit && (addr==0x20 || addr==0x21));
        int k=addr-0x20;
        assert((reg==6 && value==0xffff) || (reg==2 && !value && ioDir[k]==0xffff));
        if(!pass())return false;
        uint16_t &actual=(reg==6?ioDir[k]:ioLatch[k]);
        actual=value;
        if(k==stuck && reg==stuckReg)actual^=uint16_t(1u<<stuckBit);
        return actual==value;
    }
    bool signalsQuiet(int addr) {
        int k=addr-0x20;
        assert(k==0 || k==1);
        return pass() && ioDir[k]==0xffff && ioLatch[k]==0;
    }
    bool pass(){return calls++!=cut;}
    bool high=false, late=false, badV=false;
    int pulses=0, changed=-1;
    int samples=0, stuckDuringSample=0, stuckOnPulse=0, surgeOnPulse=0;
    int pulseCall=-1, flipOnPulse=0, railBit=0;
    void beatLow() {}
    bool beatIsLow(){return pass() && !high;}
    bool beforeDeadline(){return pass() && on && !late;}
    bool verifyAll(Plan p) {
        for(int i=0;i<4;i++)
            if(!pass() || i==changed || config[i] || word[i]!=p.word(i)) return false;
        return true;
    }
    rails::Sample measure() {
        if(++samples==stuckDuringSample)high=true;
        return {5100,on ? (badV?5300U:5000U) : 10U,80,true,pass(),true};
    }
    bool singlePulse() {
        assert(!inhibit && !high);
        for(int k=0;k<2;k++) assert(ioDir[k]==65535 && !ioLatch[k]);
        if(!pass())return false;
        pulseCall=calls-1;
        ++pulses;
        if(pulses==stuckOnPulse) high=true;
        if(pulses==surgeOnPulse) badV=true;
        if(pulses==flipOnPulse) {
            // Bits 0..63 are outputs, 64..127 are directions.
            auto &bank=railBit<64 ? word : config;
            bank[(railBit/16)%4]^=uint16_t(1u<<(railBit%16));
        }
        on=true;
        return true;
    }
    void reset(bool active) {
        if(active)on=false;
        else assert(!high);
        inhibit=active;
        if(active) for(int k=0;k<4;k++){word[k]=65535;config[k]=65535;}
    }
    bool interlocks(Plan){return pass();}
    bool discharged(){assert(!on);return pass();}
    bool ready(){return pass();}
    bool writeVerify(int a,int reg,uint16_t val){
        assert(!inhibit && !on && a>=0x74 && a<=0x77);
        ++writes;
        if(reg==2) word[a-0x74]=val;
        else {assert(reg==6 && !word[a-0x74] && !val);config[a-0x74]=val;}
        return pass();
    }
    bool settled(Plan desired) {
        Plan actual={};
        for(int i=0;i<32;i++){
            int k=i/8,j=i%8;
            assert(!config[k]);
            if(word[k]&(1<<(7-j))) actual.v|=1U<<i;
            if(word[k]&(256<<j)) actual.g|=1U<<i;
        }
        assert(actual.same(desired) && !(actual.v&actual.g));
        return pass();
    }
};
int main(){
    int successes=0, failures=0;
    rails::Sample v={5100,20,80,true,true,true};
    for(unsigned mv=0;mv<=6000;mv++) {
        v.vp=mv;
        assert(v.accept(false)==(mv>=4830 && mv<=5170));
        v.vp=5100;v.vic=mv;
        assert(v.accept(true)==(mv>=4830 && mv<=5170));
        assert(v.accept(false)==(mv<=20));
        v.vic=20;
    }
    for(unsigned err : {0U,101U,0xffffffffU}) {v.error=err;assert(!v.accept(false));}
    v.error=80;v.calibrated=false;assert(!v.accept(false));
    v.calibrated=true;v.fresh=false;assert(!v.accept(false));
    v.fresh=true;v.faultFree=false;assert(!v.accept(false));
    Plan pair={1u<<31,1u<<11};
    Spy stuck;stuck.high=true;
    assert(!rails::route(stuck,pair,true) && stuck.inhibit && !stuck.pulses);
    // Inject D5 stuck high during each ADC read: before releasing CLR,
    // before and after the first pulse, before and after renewal.
    for(int n : {1,2,3,4,5}) {
        Spy during;
        during.stuckDuringSample=n;
        if(n>=4){
            assert(rails::route(during,pair,true));
            assert(!rails::renew(during,pair,true) && during.pulses==(n==4?1:2));
        } else assert(!rails::route(during,pair,true) && during.pulses==(n==3?1:0));
        assert(during.inhibit && !during.on);
    }
    // A completed write need not mean the pad returned low or VIC stayed valid.
    for(int n : {1,2}) for(bool surge : {false,true}) {
        Spy after;
        if(surge) after.surgeOnPulse=n;
        else after.stuckOnPulse=n;
        if(n==1) assert(!rails::route(after,pair,true));
        else {
            assert(rails::route(after,pair,true));
            assert(!rails::renew(after,pair,true));
        }
        assert(after.inhibit && !after.on && after.pulses==n);
        after.high=after.badV=false;
        assert(!rails::renew(after,pair,true) && after.pulses==n);
    }
    // A persistent rail register upset can occur after the pre-pulse readback.
    int missed[2]={};
    for(int n : {1,2}) for(int bit=0;bit<128;bit++) {
        Spy b;
        b.flipOnPulse=n;
        b.railBit=bit;
        if(n==2) assert(rails::route(b,pair,true));
        bool accepted=n==1 ? rails::route(b,pair,true) : rails::renew(b,pair,true);
        assert(b.pulses==n);
        if(accepted || !b.inhibit || b.on) ++missed[n-1];
        else assert(!rails::renew(b,pair,true) && b.pulses==n);
    }
    printf("Post-pulse rail upsets missed: initial %d/128, renewal %d/128\n",
           missed[0],missed[1]);
    if(missed[0] || missed[1]) return 1;
    Spy ok;
    assert(rails::route(ok,pair,true));
    int first=ok.calls;
    assert(rails::renew(ok,pair,true) && ok.pulses==2);
    for(int fault=first;fault<ok.calls;fault++){
        Spy b;b.cut=fault;
        assert(rails::route(b,pair,true));
        assert(!rails::renew(b,pair,true) && b.inhibit && !b.on);
        assert(b.pulses==(fault<=ok.pulseCall?1:2));
    }
    for(int fault=0;fault<8;fault++){
        Spy b;
        assert(rails::route(b,pair,true));
        if(fault<4)b.changed=fault;
        b.high=fault==4;b.badV=fault==5;b.late=fault==6;
        assert(!rails::renew(b,pair,fault!=7) && b.inhibit && !b.on && b.pulses==1);
        b.high=b.badV=b.late=false;b.changed=-1;
        assert(!rails::renew(b,pair,true) && b.pulses==1);
    }
    for(int chip=0;chip<2;chip++) for(int reg : {2,6}) for(int bit=0;bit<16;bit++) {
        Spy s;s.stuck=chip;s.stuckReg=reg;s.stuckBit=bit;
        assert(!rails::route(s,{1U<<31,1U<<11},true));
        assert(s.inhibit && !s.on && !s.writes);
    }
    for(unsigned v=0;v<32;v++) for(unsigned g=0;g<32;g++){
        Plan p={1U<<v,1U<<g};
        Spy a;
        assert(rails::route(a,p,true)==(v!=g));
        assert(a.on==(v!=g) && a.inhibit==(v==g));
        if(v==g){assert(!a.writes);continue;}
        ++successes;
        for(int fault=0;fault<a.calls;fault++){
            Spy b;b.cut=fault;
            assert(!rails::route(b,p,true) && b.inhibit && !b.on);
            failures++;
        }
    }
    for(int i=0;i<itemCount;i++){
        Spy s;
        Plan p={1U<<31,64};
        assert(!rails::route(s,p,rails::released(items[i],p)) && !s.writes && s.inhibit);
    }
    for(Plan p : {Plan{0,2},Plan{1,0},Plan{3,4},Plan{4,3}}) {
        Spy s;
        assert(!rails::route(s,p,true) && !s.writes);
    }
    Frame f={1,2,2};
    Model m={"example","REF",14,16,512,0,1};
    assert(rails::preview(m,f).same({16,1U<<27}));
    f.drive|=16;
    assert(!rails::preview(m,f).single());
    printf("Dry run only: %d distinct pairs, 32 collisions, 64 stuck signal bits, %d fault stops, %d locked items\n",
           successes,failures,itemCount);
}
