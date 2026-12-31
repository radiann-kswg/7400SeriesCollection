"""Evaluate ngspice ASCII output. Run ngspice in batch mode with filetype=ascii."""
import sys
from pathlib import Path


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
