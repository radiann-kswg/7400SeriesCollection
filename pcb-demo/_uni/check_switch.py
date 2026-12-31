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
