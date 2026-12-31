#pragma once
#include <initializer_list>
#include "engine.h"

// Socket contacts, not DIP numbers. No catalog entry is an enable credential.
namespace rails {
struct Plan {
    uint32_t v,g;
    bool single() const {
        return v && g && !(v&g) && !(v&(v-1)) && !(g&(g-1));
    }
    bool same(Plan other) const { return v==other.v && g==other.g; }
    // TCA9539 P00..07 -> local pins 8..1, P10..17 -> local pins 1..8.
    uint16_t word(unsigned bank) const {
        if(bank>=4 || (v&g)) return 0;
        return ((ports(v)>>(bank*8))&255) | (((g>>(bank*8))&255)<<8);
    }
};
inline Plan preview(const Model &m,const Frame &f) {
    if(m.pins<2 || m.pins>32 || (m.pins&1) || !m.v || !m.g ||
       (m.v&m.g) || (f.drive&f.sense) || ((f.drive|f.sense)&(m.v|m.g)) ||
       (f.high&~(f.drive|f.sense)) ||
       (m.pins<32 && ((m.v|m.g|f.drive|f.sense)>>m.pins))) return {};
    return {contacts(m.v,m.pins),contacts(m.g,m.pins)};
}

// Pure transaction model. Only dry-run clients exist in this release.
// writeVerify writes register pair (low, high), then reads back BOTH bytes.
// reset(true) asserts hardware RESET. An ACK alone cannot authorize a route.
template<class Bus> bool route(Bus &bus,Plan p,bool released) {
    bus.arm(false);
    bus.reset(true);
    if(!released || !p.single() || !bus.interlocks(p) || !bus.discharged()) return false;
    // The rail RESET line cannot reset U3/U4. Verify inputs first, then
    // clear output latches so a later output selection can only sink.
    // A missing ACK, stale direction bit or nonzero latch rejects the plan.
    for(int a=0x20;a<=0x21;a++) {
        if(!bus.signalWriteVerify(a,6,0xffff) || !bus.signalWriteVerify(a,2,0)) return false;
    }
    auto quiet=[&](){return bus.signalsQuiet(0x20) && bus.signalsQuiet(0x21);};
    if(!quiet() || !bus.discharged()) return false;
    auto fail=[&](){bus.arm(false);bus.reset(true);return false;};
    bus.reset(false);
    if(!bus.ready()) return fail();
    for(int k=0;k<4;k++) {
        if(!bus.writeVerify(0x74+k,2,0) || !bus.writeVerify(0x74+k,6,0)) return fail();
    }
    Plan ground={0,p.g};
    for(Plan stage : {ground,p}) {
        if(!bus.interlocks(p) || !quiet() || !bus.discharged()) return fail();
        for(int k=0;k<4;k++)
            if(!bus.writeVerify(0x74+k,2,stage.word(k))) return fail();
        if(!bus.settled(stage)) return fail();
    }
    if(!bus.interlocks(p) || !quiet() || !bus.discharged()) return fail();
    bus.arm(true);
    if(!bus.voltageOK() || !quiet() || !bus.interlocks(p)) return fail();
    return true;
}

// The embedded build holds both GPIOs low. No field upgrade, link, serial
// command, approximate match, or edit to the CSV can grant release.
inline bool released(const Item &,Plan) { return false; }
}
