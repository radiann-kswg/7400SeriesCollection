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
