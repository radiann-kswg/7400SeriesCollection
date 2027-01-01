"""Evaluate ngspice ASCII output. Run ngspice in batch mode with filetype=ascii."""
import sys
from pathlib import Path


def check_restart(cols, span):
    # U2 input levels from SLVS841G. VP is held constant and PG is forced.
    for k in ("v(enpg)", "v(encl)"):
        assert min(span(k, 6.2, 13.8)) > 1.1
        assert max(span(k, 15.2, 17.8)) < .66
        restored = min(span(k, 18.2, 32.8))
        assert restored > 1.1
        print(k, "uncommanded return, minimum V", restored)
    assert max(span("v(encl)", 14.2, 14.8)) < .66
    assert min(span("v(enpg)", 14.2, 14.8)) > 1.1
    assert min(span("v(high)", 11.1, 45)) > 3
    assert max(span("v(enpg)", 33.3, 500)) < .66
    assert min(span("v(encl)", 33.3, 39.8)) > 1.1
    assert max(span("v(encl)", 40.3, 500)) < .66

    # Proposal only. Independent ACK is an edge, never a maintained permission.
    # Clear BOTH memories on loss of PG, CLR or Q. Require a new B edge after ACK.
    # 1.65 V is an ideal decision level, not a GPIO connection or a real threshold.
    def compare(b, q, pg="v(pg5)", clear=None):
        armed = run = False
        ack_prev = beat_prev = True
        for i, t in enumerate(cols["time"]):
            ack = cols["v(ack)"][i] > 1.65
            beat = cols[b][i] > 1.65
            healthy = cols[pg][i] > 1.65 and cols[q][i] > 1.65
            if not healthy or (clear and cols[clear][i] <= 1.65):
                armed = run = False
            elif ack and not ack_prev and not beat:
                armed = True
            elif beat and not beat_prev and armed:
                run = True
            ack_prev, beat_prev = ack, beat
            yield t*1000, run

    # Cover every plateau, allowing 0.2 ms at each modeled transition.
    def expect(events, windows):
        for t, on in events:
            if all(abs(t-x) > .2 for pair in windows for x in pair):
                assert on == any(lo < t < hi for lo, hi in windows), (t, on, windows)

    assert max(b-a for a, b in zip(cols["time"], cols["time"][1:])) < 40e-6
    expect(compare("v(high)", "v(qhigh)"), [(6, 15)])
    expect(compare("v(high)", "v(qclr)", "v(pgok)", "v(clr)"), [(6, 14)])
    # A held ACK must not reopen at 22 ms. New ACK at 25 ms, heartbeat at 27 ms.
    # A lone new heartbeat at 53 ms cannot restart the expired authorization.
    assert min(span("v(qtest)", 53.2, 54.8)) > 3
    expect(compare("v(train)", "v(qtest)"), [(6, 15), (27, 49)])


def summarize(raw):
    header, values=Path(raw).read_text(encoding="ascii").split("Values:",1)
    keys=[line.split()[1] for line in header.split("Variables:")[-1].splitlines() if line.strip()]
    cols={k:[] for k in keys}
    words=iter(values.split())
    for i,index in enumerate(words):
        assert int(index)==i
        for k in keys:
            cols[k].append(float(next(words)))
    def span(name,a,b):
        return [v for time,v in zip(cols["time"],cols[name]) if a<=time*1000<=b]
    assert int(header.split("No. Points:")[1].split()[0])==len(cols["time"])
    assert all(y>=x for x,y in zip(cols["time"],cols["time"][1:]))
    print("points",len(cols["time"]))
    if "v(h32)" in cols:
        assert abs(cols['time'][-1]-.150)<1e-7
        # The forcing currents only make sense while the diode is reverse biased.
        for source, node, end in [("h32", "hot", .128), ("h8", "part", .032),
                                  ("h25", "cool", .0032)]:
            cathode,rail=cols[f"v({source})"],cols[f"v({node})"]
            assert all(k>a for k,a in zip(cathode,rail))
            assert abs(rail[-1]-end)<.0001
            print(node, "V at 150 ms", rail[-1])
        for node,r in [("shorted",1000), ("smaller",680)]:
            rail=cols[f"v({node})"]
            assert abs(rail[-1]-5.25*r/(20000+r))<.0001
            assert min(span(f"v({node})",50,150))>.100
            print(node, "V at 150 ms",rail[-1])
        # V/G switches off, H-P open. Compare differential DUT voltage,
        # not the positive terminal relative to the board ground.
        for node in ("early", "late", "held", "weak", "cut"):
            assert max(map(abs, span(f"v({node})", 0, 1.99))) < .001
            print(node, "local V at 70/140 ms", *(span(f"v({node})", t-.1, t)[-1]
                                                  for t in (70, 140)))
        assert 5.09 < cols["v(vmon)"][0] < 5.11
        assert .005 < min(span("v(vmon)", 69.9, 70)) < .006
        assert max(map(abs, span("v(vmon)", 65, 150))) < .020
        for node in ("early", "cut"):
            assert max(map(abs, cols[f"v({node})"])) < .001
        assert min(span("v(late)", 65, 79)) > 2
        assert max(map(abs, span("v(late)", 100, 150))) < .001
        assert all(2.06 < v < 2.08 for v in span("v(held)", 65, 150))
        assert min(span("v(weak)", 65, 150)) > 1
        assert max(span("v(weak)", 65, 150)) < 1.5
        return
    if "v(adc)" in cols:
        # Forced 100 us plateaus. Even continuous ideal reads miss both violations.
        assert min(span("v(rail)", 1.01, 1.09)) < 4.25
        assert max(span("v(rail)", 7.01, 7.09)) > 5.35
        lo, hi = 2*min(cols["v(adc)"]), 2*max(cols["v(adc)"])
        print("rail-referred ADC min/max V", lo, hi)
        assert 4.83 < lo < 5.1 < hi < 5.17
        assert abs(lo-4.937) < .002 and abs(hi-5.154) < .002
        # Unclamped series C: an early CLR release still sees high, then undershoot.
        assert min(span("v(ac)", 1.001, 1.003)) > 2
        assert max(span("v(ac)", 1.020, 1.190)) < .8
        print("unclamped B minimum V", min(cols["v(ac)"]))
        assert min(span("v(ac)", 1.2, 1.201)) < -3
        return
    if "v(en1)" in cols:
        for k in ("v(en1)","v(en2)"):
            assert max(span(k,0,1.18))<.66
            assert min(span(k,1.5,2.45))>1.1
            assert max(span(k,2.7,3.5))<.66
            print(k,"high min",min(span(k,1.5,2.45)),"blocked max",max(span(k,2.7,3.5)))
        for k,t,expected in (("old",150,3.641),("new",150,0.),
                             ("one",500,3.3/21),("allpins",500,3.3/1.625)):
            v=span("v("+k+")",t-.04,t)[-1]
            print(k,t,v)
            assert abs(v-expected)<.005
        print("parasitic VIC",cols["v(leak)"][-1])
        assert cols["v(leak)"][-1]>1.1
        for k in ("v(qhigh)","v(qlow)","v(qclr)"):
            assert max(span(k,0,.95))<.1
            assert min(span(k,1.1,13.9))>3
            print(k,"last H ms",max(t*1000 for t,v in zip(cols["time"],cols[k]) if v>3))
        for k in ("v(qhigh)","v(qlow)","v(enable)"):
            assert min(span(k,1.1,32.9))>1.1
            assert max(span(k,33.2,500))<.66
        assert max(span("v(qclr)",14.1,17.9))<.1
        assert min(span("v(qclr)",18.1,39.9))>3  # hazardous re-trigger on reset release
        assert max(span("v(qclr)",40.2,500))<.1
        for t,expected in ((50,.043),(150,.0032),(500,.0032)):
            v=span("v(residual)",t-.05,t)[-1]
            print("32 reverse paths, mV at",t,"ms",v*1000)
            assert abs(v-expected)<.0006
        assert max(span("v(new)",149.9,150))<.00001
        check_restart(cols, span)
        return
    for title,a,b in [("ramp",0,.8),("edge",.99,1.2),("reverse",8.99,9.2)]:
        print(title,max(span("v(sg)",a,b)),min(span("i(vv)",a,b)))
    print("reverse injection peak A",max(span("i(vv)",8.99,9.2)))
    print("overlap",max(cols["v(both)"]))
    assert max(cols["v(both)"])==0
    assert max(span("v(sg)",0,1.5))<.49
    assert max(span("v(sg)",8.99,9.2))<.49
    assert min(span("v(pin)",2.95,3.05))>4.75
    assert min(span("v(gg)",4.98,5.02))>2.5
    assert max(span("v(sg)",6.35,6.45))<.49
    assert max(span("v(gg)",6.35,6.45))<.65
    for name,t in [("v(pin)",3),("v(gg)",5),("v(sg)",6.4),("v(gg)",6.4),("i(vv)",9.15)]:
        print(name,t,span(name,t-.001,t+.001)[0])


if __name__=="__main__":
    summarize(sys.argv[1])
