// Fake transport only, including the success path. Never opens a device.
#include "firmware/src/rails.h"
#include <assert.h>
#include <stdio.h>
using rails::Plan;
struct Spy {
    int cut=-1, calls=0, writes=0;
    bool inhibit=true, on=false;
    uint16_t word[4]={}, config[4]={};
    bool pass(){return calls++!=cut;}
    void arm(bool value) {on=value;}
    void reset(bool active) {
        inhibit=active;
        if(active) for(int k=0;k<4;k++){word[k]=65535;config[k]=65535;}
    }
    bool interlocks(Plan){return pass();}
    bool discharged(){assert(!on);return pass();}
    bool voltageOK(){assert(on);return pass();}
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
    printf("Dry run only: %d distinct pairs, 32 collisions, %d fault stops, %d locked items\n",
           successes,failures,itemCount);
}
