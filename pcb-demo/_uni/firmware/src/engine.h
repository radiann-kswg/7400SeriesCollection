#pragma once
#include <stdint.h>
#include <string.h>

struct Frame { uint32_t drive, sense, high; };
struct Model {
    const char *name, *kind;
    uint8_t pins;
    uint32_t v, g, start, count;
};
struct Item {
    const char *name, *source, *logic;
    uint8_t profile, nonDip;
};
#include "catalog.h"

constexpr int itemCount = sizeof(items)/sizeof(items[0]);
constexpr int modelCount = sizeof(models)/sizeof(models[0]);

inline uint32_t contact(int pin, int pins) {
    return 1UL << (pin <= pins/2 ? pin-1 : 31-(pins-pin));
}
inline uint32_t contacts(uint32_t mask, int pins) {
    uint32_t out=0;
    for(int j=1;j<=pins;j++)
        if(mask & (1UL<<(j-1))) out |= contact(j,pins);
    return out;
}
// P1..8 goes to P07..00; P9..16 to P17..10. Repeat at 0x21.
inline uint32_t ports(uint32_t a) {
    a=((a&0x55555555)<<1)|((a>>1)&0x55555555);
    a=((a&0x33333333)<<2)|((a>>2)&0x33333333);
    return ((a&0x0f0f0f0f)<<4)|((a>>4)&0x0f0f0f0f);
}

inline Frame compare521(uint32_t i) {
    // Order in the reference deck: G, P, Q. SDAS224B pp. 2,4.
    uint32_t p=(i>>8)&255,q=i&255;
    uint32_t levels=(i>>16) | (uint32_t(i>=65536 || p!=q)<<18);
    for(int j=0;j<8;j++) {
        int shift=1+2*j+(j>=4);
        levels|=(((p>>j)&1)|(((q>>j)&1)<<1))<<shift;
    }
    return {0x3fdff,0x40000,levels};
}

inline bool getFrame(const Model &m,uint32_t i,const uint8_t *data,size_t bytes,Frame &f) {
    if(!m.pins || m.pins>32 || (m.pins&1) || i>=m.count || (m.v&m.g)) return false;
    if(!strcmp(m.kind,"EQ")) f=compare521(i);
    else {
        if((uint64_t(m.start)+i+1)*12>bytes) return false;
        memcpy(&f,data+(m.start+i)*12,12);
    }
    uint32_t used=f.drive|f.sense;
    return !(used&(m.v|m.g)) && !(f.drive&f.sense) && !(f.high&~used)
        && (m.pins==32 || !((used|m.v|m.g)>>m.pins));
}

inline bool labFrame(const Item &item,const Model &m,const Frame &f) {
    if(strcmp(item.source,"REF") || item.nonDip) return false;
    if(!strcmp(item.name,"SN74ALS521N"))
        return m.pins==20 && m.v==0x80000 && m.g==0x200 &&
               f.drive==0x3fdff && f.sense==0x40000;
    if(!strcmp(item.name,"SN74LS00N"))
        return m.pins==14 && m.v==0x2000 && m.g==0x40 &&
               f.drive==0x1b1b && f.sense==0x4a4;
    return false;
}

// S1..S8 address drive pins in ascending DIP order. Never expose supply,
// output or unspecified pins as switches. Only complete static decks qualify.
inline uint32_t switchPin(uint32_t inputs,unsigned slot) {
    while(inputs && slot) { inputs&=inputs-1; --slot; }
    return inputs & (0U-inputs);
}
inline unsigned keyBanks(const Model &m,const Frame &f) {
    if(!m.pins || !f.drive || (strcmp(m.kind,"REF") && strcmp(m.kind,"TRI") && strcmp(m.kind,"EQ"))) return 0;
    if(m.v!=(1UL<<(m.pins-1)) || m.g!=(1UL<<(m.pins/2-1))) return 0;
    unsigned n=0;
    for(uint32_t w=f.drive;w;w&=w-1) ++n;
    if(n>17 || (1UL<<n)!=m.count) return 0;
    return (n+7)/8;
}
// Return the selected trial number. On any error leave the old row intact.
inline bool switchTrial(const Model &m,const uint8_t *data,size_t size,
                         unsigned slot,uint32_t &index) {
    Frame f;
    if(!getFrame(m,index,data,size,f) || slot>=8*keyBanks(m,f)) return false;
    uint32_t bit=switchPin(f.drive,slot);
    if(!bit) return false;
    uint32_t wanted=(f.high&f.drive)^bit;
    if(!strcmp(m.kind,"EQ")) {
        uint32_t k=(wanted&1)<<16;
        for(unsigned j=0;j<8;j++) {
            unsigned pos=1+2*j+(j>=4);
            k|=((wanted>>pos)&1)<<(8+j);
            k|=((wanted>>(pos+1))&1)<<j;
        }
        if(k>=m.count || (compare521(k).high&f.drive)!=wanted) return false;
        index=k;
        return true;
    }
    Frame test;
    for(uint32_t k=0;k<m.count;k++) {
        if(!getFrame(m,k,data,size,test) || test.drive!=f.drive) return false;
        if((test.high&test.drive)==wanted) { index=k; return true; }
    }
    return false;
}
