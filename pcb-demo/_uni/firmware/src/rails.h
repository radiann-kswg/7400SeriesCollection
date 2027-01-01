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

// Units are mV referred to the measured rail. Treat all invalid data as unsafe.
// error includes the calibrated ADC, divider, switch and dynamic uncertainty.
struct Sample {
    uint32_t vp,vic,error;
    bool calibrated,fresh,faultFree;
    bool inside(uint32_t mv) const {
        return error>0 && error<=100 && mv>=4750+error && mv<=5250-error;
    }
    bool accept(bool active) const {
        if(!fresh || !faultFree || !calibrated || !inside(vp)) return false;
        return active ? inside(vic) : vic<=100-error;
    }
};

// Bracket blocking voltage reads with D5 checks. The deadline check must
// use a local clock and must not block between the pad read and the pulse.
// The timing check covers the whole pulse transaction, including readback.
// This cannot latch a transient that disappears between samples.
template<class Bus> bool pulseVerified(Bus &bus,Plan p,bool active) {
    if(!bus.beatIsLow() || !bus.measure().accept(active) || !bus.beatIsLow()) return false;
    if(active && !bus.beforeDeadline()) return false;
    return bus.singlePulse() && bus.beatIsLow() && bus.measure().accept(true) &&
           bus.signalsQuiet(0x20) && bus.signalsQuiet(0x21) &&
           bus.verifyAll(p) && bus.interlocks(p) &&
           bus.beatIsLow() && bus.beforeDeadline();
}

// Pure transaction model. Only dry-run clients exist in this release.
// writeVerify writes register pair (low, high), then reads back BOTH bytes.
// reset(true) asserts hardware RESET. An ACK alone cannot authorize a route.
template<class Bus> bool route(Bus &bus,Plan p,bool released) {
    bus.reset(true);
    bus.beatLow();
    if(!released || !p.single() || !bus.interlocks(p) || !bus.discharged()) return false;
    // The rail RESET line cannot reset U3/U4. Verify inputs first, then
    // clear output latches so a later output selection can only sink.
    // A missing ACK, stale direction bit or nonzero latch rejects the plan.
    for(int a=0x20;a<=0x21;a++) {
        if(!bus.signalWriteVerify(a,6,0xffff) || !bus.signalWriteVerify(a,2,0)) return false;
    }
    auto quiet=[&](){return bus.signalsQuiet(0x20) && bus.signalsQuiet(0x21);};
    if(!quiet() || !bus.discharged()) return false;
    auto fail=[&](){bus.reset(true);bus.beatLow();return false;};
    // CLR rising with B high is itself a trigger. Read the pad last, after the ADC.
    if(!bus.beatIsLow() || !bus.measure().accept(false) || !bus.beatIsLow()) return fail();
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
    if(!bus.verifyAll(p) || !pulseVerified(bus,p,false)) return fail();
    return true;
}

// Only an already active, still healthy transaction may be renewed.
// No retry after a missed deadline, fault or reset. No periodic peripheral.
template<class Bus> bool renew(Bus &bus,Plan p,bool released) {
    if(released && p.single() && bus.interlocks(p) &&
       bus.signalsQuiet(0x20) && bus.signalsQuiet(0x21) && bus.verifyAll(p) &&
       pulseVerified(bus,p,true)) return true;
    bus.reset(true);
    bus.beatLow();
    return false;
}

// The embedded build holds both GPIOs low. No field upgrade, link, serial
// command, approximate match, or edit to the CSV can grant release.
inline bool released(const Item &,Plan) { return false; }
}
