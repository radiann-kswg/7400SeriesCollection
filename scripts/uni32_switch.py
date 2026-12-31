"""UNI32 R5. Mirror only the contact escape. Every switching cell is identical."""
PITCH=5.5
Y=130


def col(n):
    return 60+(n-16.5)*PITCH


def matrix(d):
    def wire(net,*points,w=.25,b=0):
        d.line(net,*points,width=w,back=b)
    def via(net,x,y):
        d.vias.append((net,(x,y)))
    for n in range(1,33):
        cell(d,n)
        i=min(n-1,32-n)
        x=col(i+1)
        y=50.95+2.54*i
        if i<13:
            lane=x if i<11 else [33,38.5][i-11]
            path=[(44,y),(42.73,y+1.27),(lane+.8,y+1.27),(lane,y+2.07)]
        else:
            lane=[46.25,48.75,51][i-13]
            path=[(52.38,y),(lane+.45,y),(lane,y+.45)]
        if lane!=x:
            path.extend([(lane,99-i*.35),(x,99-i*.35+x-lane)])
        if i==7:
            path[2:2]=[(30,70),(28.73,71.27)]
            path[-2]=(lane+.8,71.27)
            path[-1]=(lane,72.07)
        if i in (5,6,7):
            off={5:-1,6:1,7:2}[i]
            path.extend([(x,95),(x+off,96),(x+off,122),(x,123)])
        if i<13:
            path.insert(2,(39.8,y+1.27))
        path.extend([(x,Y-4),(x,Y+4.6)])
        if n>16:
            path=[(120-u,v) for u,v in path]
        path.append((col(n)+2.05,Y+6.65))
        # Narrow only where passing between the 2.54 mm patch pads or vias.
        if i<13:
            wire(f"P{n}",*path[:3],b=2,w=.30)
            path=path[2:]
        wire(f"P{n}",*path[:-2],b=2,w=1.0 if i in (7,8) else 1.1)
        wire(f"P{n}",*path[-3:],b=2,w=.38)
    # Protected rail runs on the back from the right side of the board.
    via("VIC",104,40)
    wire("VIC",(104,40),(149.5,40),(149.5,Y-4),(147,Y-1.5),(col(1)+.9375,Y-1.5),w=1.8,b=1)
    for j in range(4):
        ports(d,j)
    d.tag("P1   TOP LEFT    /    MOS    /    POWER LOCKED",60,100)
    d.tag("5V   ONLY",124,15)
    d.tag("UNI32   R5",128,22,pitch=.24)


def cell(d,n):
    # Shared-source P pair, a separate ground sink and cross discharge of both gates.
    def net(s):
        return s if s in ("GND","VIC") else f"{s}{n}"
    def add(k,part,value,signals,y,ang=0):
        ref=k+str(1000+20*n+add.row)
        d.matrix[ref]=(n-1,add.row)
        add.row+=1
        d.put(ref,part,value," ".join(map(net,signals.split())),col(n),Y+y,ang)
    add.row=0
    def wire(s,*pts,b=0,w=.25):
        d.line(net(s),*((col(n)+x,Y+y) for x,y in pts),width=w,back=b)
    def via(s,x,y):
        d.vias.append((net(s),(col(n)+x,Y+y)))
    a=.9375
    add("Q","pmos","AO3401A","PG PS VIC",0)
    add("Q","pmos","AO3401A","PG PS P",5.6)
    add("Q","power_n","AO3400A","GG GND P",10)
    add("Q","power_n","AO3400A","VG GND PG",14,180)
    add("Q","power_n","AO3400A","VR GND GG",18)
    add("Q","power_n","AO3400A","GR GND VG",22,180)
    add("R","r","4k7 1%","PG PS",2.8)
    add("C","cap","100n","VG GND",25)
    add("C","cap","100n","GND GG",27)
    add("R","r","4k7 1%","VG VR",29)
    add("R","r","4k7 1%","GR GG",31)
    add("R","r","10k 1%","VR GND",33)
    add("R","r","10k 1%","GND GR",35)
    via("VIC",a,-1.5)
    wire("VIC",(a,-1.5),(a,0),w=.55)
    wire("PG",(-a,-.95),(-2.2,-.95),(-2.2,14),(-a,14))
    wire("PG",(-2.2,2.8),(-.825,2.8))
    wire("PG",(-2.2,4.65),(-a,4.65))
    wire("PS",(-a,.95),(-.1,.95),(.825,1.875),(.825,2.8),(.825,4),w=.48)
    via("PS",.825,4)
    via("PS",-a,7.7)
    wire("PS",(.825,4),(.825,5.9375),(-a,7.7),w=.55,b=1)
    wire("PS",(-a,7.7),(-a,6.55),w=.48)
    via("P",2.05,6.65)
    via("P",a,11.20)
    wire("P",(2.05,6.65),(2.05,10.0875),(a,11.20),w=.5,b=1)
    wire("P",(a,5.6),(a,6.65),(2.05,6.65),w=.5)
    wire("P",(a,10),(a,11.20),w=.5)
    for x,y,sy in [(-a,12.1,10.95),(-a,20.1,18.95),(a,19.9,21.05)]:
        via("GND",x,y)
        wire("GND",(x,y),(x,sy),w=.42)
    wire("GND",(a,13.05),(0,13.05),(-a,12.1))
    wire("GG",(-a,9.05),(-.3,9.05),(.25,8.5),(2.2,8.5),(2.2,31),(.825,31))
    wire("GG",(2.2,18),(a,18))
    wire("GG",(2.2,27),(.825,27))
    wire("VG",(a,14.95),(0,14.95),(-.65,15.6),(-2.2,15.6),(-2.2,29),(-.825,29))
    for y in (22,25):
        wire("VG",(-2.2,y),(-a if y==22 else -.825,y))
    for sign,y in [(1,25),(-1,27),(1,33),(-1,35)]:
        via("GND",0,y+1)
        wire("GND",(.825*sign,y),(.825*sign,y+.5),(.325*sign,y+1),(0,y+1))
    for s,sign,y,x,y2,exit_y in [("VR",-1,17.05,.825,29,33),("GR",1,22.95,-.825,31,35)]:
        xx=sign*1.95
        via(s,0,y)
        wire(s,(0,y),(a*sign,y))
        via(s,0,y2+1)
        wire(s,(x,y2),(x,y2+.4),(.225*(-sign),y2+1),(0,y2+1))
        wire(s,(0,y),(xx,y+1.95),(xx,37),b=1)
        wire(s,(0,y2+1),(xx,y2+1),b=1)
        via(s,xx,37)
        wire(s,(.825*sign,exit_y),(xx,exit_y),(xx,37))
    d.tag(str(n),col(n),Y-2.58)


def ports(d,j):
    # One device per eight positions. Low byte: V requests, bit 7 first.
    # High byte: G requests, bit 0 first. All power-up directions are inputs.
    start=1+8*j
    x0=col(start)+3.5*PITCH
    y0=183
    def wire(s,*pts,b=0,w=.25):
        d.line(s,*((x0+x,y0+y) for x,y in pts),width=w,back=b)
    def via(s,x,y):
        d.vias.append((s,(x0+x,y0+y)))
    bits=["V33" if j&(1<<i) else "GND" for i in range(3)]
    labels=[f"IRQ{j+2}",bits[1],"D13",*[f"VR{start+i}" for i in reversed(range(8))],
            "GND",*[f"GR{start+i}" for i in range(8)],bits[0],"SCL","SDA","V33"]
    d.put(f"U{8+j}","rail_io","TCA9539PWR"," ".join(labels),x0,y0,-90)
    d.put(f"C{21+j}","cap","100n","V33 GND",x0+7.825,y0+2.8625)
    d.tag(f"0x7{4+j}",x0+12,y0)
    for i in range(8):
        # Stagger fan-out elbows so descending lines never cross.
        x=col(start+i)-x0
        vx=x-1.95
        u=-2.925+.65*i
        v=-3.575+.65*i
        sign=1 if i<4 else -1
        y=-13+1.5*(3-i if i<4 else i-4)
        wire(f"VR{start+i}",(vx,-16),(vx,y-.5),(vx+.5*sign,y),(u-.5*sign,y),(u,y+.5),(u,-2.8625))
        gx=x+1.95
        dx=.45*(7-i)
        via(f"GR{start+i}",v-dx,7.55)
        path=[(v,2.8625),(v,3.7+.32*i)]
        if dx:
            path.append((v-dx,3.7+.32*i+dx))
        wire(f"GR{start+i}",*path,(v-dx,7.55))
        # Keep the last two approaches clear of the address straps.
        sign=1 if i<3 else -1
        yy=-13+1.4*(2-i if i<3 else i-3)
        e=v-dx
        wire(f"GR{start+i}",(gx,-16),(gx,yy-.6),(gx+.6*sign,yy),
             (e-.6*sign,yy),(e,yy+.6),(e,7.55),b=2)
    wire("GND",(-3.575,-2.8625),(-7.85,-2.8625))
    via("GND",-7.85,-2.8625)
    for idx,(x,y,xx,yy) in enumerate([(1.625,2.8625,1.86,5.25),(2.275,-2.8625,2.64,-4.6),(2.925,-2.8625,3.9,-4.6)]):
        net=[bits[0],"D13",bits[1]][idx]
        wire(net,(x,y),(x,y+(.95 if idx==0 else -.95)),(xx,yy))
        via(net,xx,yy)
        if net=="D13":
            wire(net,(xx,yy),(xx,-7),b=1)
        if net=="V33":
            wire(net,(xx,yy),(7,yy),(7,4.3),b=1)
    wire("V33",(3.575,2.8625),(7,2.8625),(7,4.3),(7,13.5),w=.35,b=0)
    if j:
        via("V33",7,4.3)
    via("V33",7,13.5)
    via("GND",8.65,4.3)
    wire("GND",(8.65,2.8625),(8.65,4.3))
    for net,x,y in [("SCL",2.275,9.5),("SDA",2.925,11.5)]:
        wire(net,(x,2.8625),(x,3.9),(x+(.825 if y==9.5 else 1.175),5),(x+(.825 if y==9.5 else 1.175),y))
        via(net,x+(.825 if y==9.5 else 1.175),y)
    if not j:
        for name,left,px,py,ty,dx in [("V33",-30.6,8.89,5,13.5,7),("SCL",-28.35,41.91,25.32,9.5,3.1),("SDA",-29.35,44.45,25.32,11.5,4.1)]:
            h=5 if name=="V33" else 23 if name=="SCL" else 21
            path=[(px,py)]
            if h==5:
                path.append((px,8))
                h=8
            else:
                path.append((px,h))
            path.extend([(left,h),(left,y0+ty)])
            if name=="V33":
                d.vias.append((name,path[-1]))
            d.line(name,*path,width=.4 if name=="V33" else .25,back=2)
            d.line(name,path[-1],(x0+132+dx,y0+ty),width=.4 if name=="V33" else .25,back=1 if name=="V33" else 2)

        # GPIO13 low resets all four rail expanders regardless of I2C state.
        d.line("D13",(24.13,25.32),(24.13,28),(-26.6,28),(-26.6,110),back=2)
        d.vias.append(("D13",(-26.6,110)))
        d.line("D13",(-26.6,110),(-28.5,111.9),(-28.5,176),(x0+132+2.64,176),back=1)
        d.put("R63","r","10k 1%","D13 GND",25.78,29)
        d.line("D13",(24.13,25.32),(24.13,28.175),(24.955,29))
