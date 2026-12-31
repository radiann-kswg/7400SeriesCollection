// Standalone host test. Run in pcb-demo/_uni with a C++11 compiler.
#include "firmware/src/engine.h"
#include <stdio.h>
#include <assert.h>
static uint8_t buf[1024*1024];
int main() {
    FILE* deck=fopen("firmware/frames.bin","rb");
    assert(deck);
    size_t size=fread(buf,1,sizeof(buf),deck);
    fclose(deck);
    unsigned long total=0;
    for(int n=2;n<=32;n+=2) {
        uint32_t seen=0;
        for(int p=1;p<=n;p++) {
            uint32_t v=contact(p,n);
            assert(v && !(v&seen));
            assert(ports(ports(v))==v);
            seen|=v;
        }
        assert(contact(1,n)==1 && contact(n,n)==0x80000000U);
    }
    assert(ports(0x80000181)==0x01008081);
    for(int j=1;j<modelCount;j++) {
        const Model &m=models[j];
        Frame f;
        assert(!getFrame(m,m.count,buf,size,f));
        for(uint32_t i=0;i<m.count;i++) {
            assert(getFrame(m,i,buf,size,f));
            if(!strcmp(m.kind,"EQ")) {
                uint32_t v=0;
                for(int k=0;k<8;k++) {
                    int kbit=1+2*k+(k>=4);
                    bool different=(((f.high>>kbit)^(f.high>>(kbit+1)))&1);
                    if(different) v=1;
                }
                assert((v|(f.high&1))==((f.high>>18)&1));
                assert((f.high&1)==(i>>16));
            }
            total++;
        }
    }
    int editable=0;
    for(int j=1;j<modelCount;j++) {
        const Model &m=models[j];
        Frame f,a;
        assert(getFrame(m,0,buf,size,f));
        if(!keyBanks(m,f)) {
            uint32_t i=0;
            assert(!switchTrial(m,buf,size,0,i) && i==0);
            continue;
        }
        ++editable;
        // Including the third page (G and 16 P/Q bits of the comparator).
        uint32_t covered=0;
        for(unsigned slot=0;slot<=24;slot++) {
            uint32_t bit=switchPin(f.drive,slot);
            assert(!(covered&bit));
            covered|=bit;
            const uint32_t ends[]={0,m.count-1};
            for(uint32_t start:ends) {
                uint32_t i=start;
                assert(switchTrial(m,buf,size,slot,i)==bool(bit));
                assert(getFrame(m,start,buf,size,a));
                Frame b;
                assert(getFrame(m,i,buf,size,b));
                assert(a.drive==b.drive && ((a.high^b.high)&a.drive)==bit);
                if(bit) assert(switchTrial(m,buf,size,slot,i));
                assert(i==start);
            }
        }
        assert(covered==f.drive);
    }
    assert(editable==57);
    int armed=0;
    for(const Item &it:items) {
        assert(it.profile<modelCount);
        const Model &m=models[it.profile];
        Frame f;
        if(!getFrame(m,0,buf,size,f)) continue;
        if(labFrame(it,m,f)) {
            armed++;
            f.drive|=m.v;
            assert(!labFrame(it,m,f));
        }
        if(strcmp(it.source,"REF")) assert(!labFrame(it,m,f));
    }
    assert(armed==2);
    printf("%s %d entries, %lu reference cases, only 2 exact review profiles\n",edition,itemCount,total);
}
