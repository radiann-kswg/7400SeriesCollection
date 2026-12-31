"""UNI32 R5 ECO. Coordinates in mm relative to the original controller connector."""
import json
import re
import pcbnew as pcb
import generate_specimen_tile as tile

SHIFT=30
HEIGHT=233
# Local symbols use numeric aliases of GCT pads, defined in drawing order.
CUSTOM={
    "watch":("SN74LVC1G123DCUR","DCU0008A","A B nCLR GND Q Cext RC VCC","C352969"),
    "window":("TPS3700DDCR","DDC0006A","OUTA GND INA INB VDD OUTB","C33002"),
    "port":("USB4125-GF-A","USB4125_6P","A5_CC1 A9_VBUS A12_GND B5_CC2 B9_VBUS B12_GND SH","C3151650"),
    "ef":("TPS259474LRPWR","RPW0010A","EN_UVLO OVLO PG PGTH IN OUT DVDT GND ILM ITIMER","C2864845"),
    "light":("WS2812B-2020-V6","LED_SMD:LED_WS2812B-2020_PLCC4_2.0x2.0mm","DO GND DI VDD","C52917434"),
    "level":("SN74AHCT1G125DBVR","Package_TO_SOT_SMD:SOT-23-5","nOE A GND Y VCC","C7484"),
}
PRECISION={"37k4":("RT0603BRD0737K4L","C326727"),
           "130k":("RT0603BRD07130KL","C861109"),"120k":("RT0603BRD07120KL","C705720"),"10k":("TD03G1002BT","C667034")}
R={"47":("470J","C23182"),"150":("1500","C22808"),"330":("3300","C23138"),"5k1":("5101","C23186"),"33k":("3302","C4216"),
   "120k":("1203","C25808"),"3k32":("3321","C22995"),"100k":("1003","C25803")}


def register(lib):
    for kind,(device,foot,_,_) in CUSTOM.items():
        lib[kind]=("BenchPower:"+device,foot if ":" in foot else "BenchSMT:"+foot)
    lib["rail_io"]=("BenchPower:TCA9539PWR",lib["io"][1])
    lib["nmos"]=lib["power_n"]=("Transistor_FET:Q_NMOS_GSD","Package_TO_SOT_SMD:SOT-23")


def libraries(root,local,embedded,lib):
    # Pad numbers remain one-to-one with the original USB footprint except the common shell.
    src=tile.KICAD_FP/"Connector_USB.pretty/USB_C_Receptacle_GCT_USB4125-xx-x_6P_TopMnt_Horizontal.kicad_mod"
    fp=src.read_text(encoding="utf-8").replace(src.stem,"USB4125_6P")
    for i,name in enumerate("A5 A9 A12 B5 B9 B12 SH".split(),1):
        assert fp.count('(pad "'+name+'"')==(4 if i==7 else 1)
        fp=fp.replace('(pad "'+name+'"',f'(pad "{i}"')
    (local/"USB4125_6P.kicad_mod").write_text(fp,encoding="utf-8",newline="\n")
    # The stock LED pin-1 tick crosses its pad mask at 0.15 mm clearance.
    name="LED_WS2812B-2020_PLCC4_2.0x2.0mm"
    led=(tile.KICAD_FP/("LED_SMD.pretty/"+name+".kicad_mod")).read_text(encoding="utf8")
    led=re.sub(r'\(fp_line\s.*?\n\t\)',lambda m:"" if "F.SilkS" in m[0] else m[0],led,flags=re.S)
    led=led.rstrip()[:-1]+'(fp_circle (center -1.85 -0.55) (end -1.7 -0.55) (stroke (width 0.16) (type solid)) (fill yes) (layer "F.SilkS")))\\n'.replace('\\n','\n')
    led="\n".join(line.rstrip() for line in led.splitlines())+"\n"
    (local/(name+".kicad_mod")).write_text(led,encoding="utf8",newline="\n")
    lib["light"]=(lib["light"][0],"BenchSMT:"+name)
    # TI SLVSFC9C RPW0010A, board layout and stencil, pp.73-74.
    pads=[]
    for side in (-1,1):
        for j,y in enumerate((-.7,-.225,.225,.7)):
            k=j+1 if side<0 else 10-j
            pads.append((k,side*.9,y,.6,.3 if j in (0,3) else .25))
            if j in (0,3):
                pads.append((k,side*.725,(-1 if j==0 else 1)*.875,.25,.65))
    pads.extend([(5,-.25,0,.3,2.4),(6,.25,0,.3,2.4)])
    rows=['(footprint "RPW0010A" (version 20260206) (generator "uni32") (layer "F.Cu") (attr smd)',
          '(fp_rect (start -1.5 -1.5) (end 1.5 1.5) (stroke (width 0.05) (type solid)) (fill no) (layer "F.CrtYd"))',
          '(fp_circle (center -1.55 -1.2) (end -1.39 -1.2) (stroke (width 0.16) (type solid)) (fill yes) (layer "F.SilkS"))']
    for n,x,y,w,h in pads:
        rows.append(f'(pad "{n}" smd roundrect (at {x} {y}) (size {w} {h}) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.12))')
    (local/"RPW0010A.kicad_mod").write_text("\n".join(rows)+")\n",encoding="utf-8",newline="\n")
    # TI DCU0008A (SCES586E p.27) and DDC0006A land pattern 4214841/E.
    for name,n,x,pitch,w,h in [("DCU0008A",4,1.55,.5,.85,.3),("DDC0006A",3,1.35,.95,1.1,.6)]:
        rows=[f'(footprint "{name}" (version 20260206) (generator "uni32") (layer "F.Cu") (attr smd)',
              '(fp_rect (start -2.25 -1.8) (end 2.25 1.8) (stroke (width 0.05) (type default)) (fill none) (layer "F.CrtYd"))',
              '(fp_circle (center -1.75 -1.58) (end -1.6 -1.58) (stroke (width 0.16) (type solid)) (fill yes) (layer "F.SilkS"))']
        for j in range(n):
            for pad,px in [(j+1,-x),(2*n-j,x)]:
                y=pitch*(j-(n-1)/2)
                rows.append(f'(pad "{pad}" smd roundrect (at {px} {y}) (size {w} {h}) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.1))')
        (local/(name+".kicad_mod")).write_text("\n".join(rows)+")\n",encoding="utf8",newline="\n")
    sym=root/"BenchPower.kicad_sym"
    body=sym.read_text(encoding="utf-8").rstrip()[:-1]
    for kind,(dev,_,names,_) in CUSTOM.items():
        ports=names.split()
        lines=[f'(symbol "{dev}" (pin_names (offset 0.762)) (in_bom yes) (on_board yes)']
        for i,(k,v) in enumerate((("Reference","U"),("Value",dev),("Footprint",lib[kind][1]),("Datasheet",""))):
            lines.append(f'(property "{k}" "{v}" (at 0 {10-i*20} 0) (effects (font (size 1.27 1.27)) (hide yes)))')
        lines += [f'(symbol "{dev}_0_1" (rectangle (start -10.16 7.62) (end 10.16 -7.62) (stroke (width 0.254) (type default)) (fill (type background))))',
                  f'(symbol "{dev}_1_1"']
        for j,name in enumerate(ports):
            a=j<(len(ports)+1)//2
            y=(2-(j if a else len(ports)-1-j))*2.54
            typ="passive"
            if kind=="watch" and j==4: typ="output"
            if kind=="watch" and j<3: typ="input"
            if kind=="window" and j in (0,5): typ="open_collector"
            if kind=="light": typ=("output","passive","input","passive")[j]
            if kind=="level": typ=("input","input","passive","output","passive")[j]
            if kind=="ef" and j==2: typ="open_collector"
            lines.append(f'(pin {typ} line (at {-12.7 if a else 12.7} {y} {0 if a else 180}) (length 2.54) (name "{name}" (effects (font (size 1.27 1.27)))) (number "{j+1}" (effects (font (size 1.27 1.27)))))')
        text="\n".join(lines)+"))\n"
        body+=text
        embedded["BenchPower:"+dev]=text.replace('(symbol "'+dev+'"','(symbol "BenchPower:'+dev+'"',1)
    import kicad_sch_gen as sg
    exp=sg.extract_sym_for_embed("Interface_Expansion","TCA9535PWR")
    od=exp.replace('TCA9535PWR','PCA9535CPW').replace('Interface_Expansion:', 'BenchPower:')
    od=od.replace('http://www.ti.com/lit/ds/symlink/tca9535.pdf','https://www.nxp.com/docs/en/data-sheet/PCA9535_PCA9535C.pdf')
    od=od.replace('ti parallel port','nxp open-drain port')
    od=od.replace('16-bit I/O expander','16-bit open-drain I/O expander')
    embedded["BenchPower:PCA9535CPW"]=od
    body+=od.replace('BenchPower:PCA9535CPW','PCA9535CPW')+"\n"
    assert exp.count('(name "A2"')==1
    exp=exp.replace('TCA9535','TCA9539').replace('tca9535','tca9539').replace('(name "A2"','(name "~{RESET}"')
    exp=exp.replace('Interface_Expansion:', 'BenchPower:')
    embedded["BenchPower:TCA9539PWR"]=exp
    body+=exp.replace('BenchPower:TCA9539PWR','TCA9539PWR')+"\n"
    sym.write_text(body+")\n",encoding="utf-8",newline="\n")


def configure(path):
    # Use 0.20 mm at U5/U12 and its closely spaced pin escapes. Default 0.25 mm.
    cfg=json.loads(path.read_text(encoding="utf-8"))
    cfg["board"]["design_settings"]["rules"]["min_clearance"]=.2
    path.write_text(json.dumps(cfg,indent=2)+"\n",encoding="utf-8",newline="\n")
    with path.with_suffix(".kicad_dru").open("a",encoding="utf-8",newline="\n") as f:
        f.write("""(rule "TI RPW0010A and DCU0008A pitch"
    (condition "A.memberOfFootprint('U12') || B.memberOfFootprint('U12') || A.memberOfFootprint('U5') || B.memberOfFootprint('U5') || (A.NetName == '/GND' && B.NetName == '/LIM5') || (B.NetName == '/GND' && A.NetName == '/LIM5') || (A.NetName == '/UV' && B.NetName == '/OV') || (B.NetName == '/UV' && A.NetName == '/OV') || (A.NetName == '/PG_OK' && (B.NetName == '/OV' || B.NetName == '/PGTH')) || (B.NetName == '/PG_OK' && (A.NetName == '/OV' || A.NetName == '/PGTH'))")
    (constraint clearance (min 0.20mm)))
""")


def extra(d):
    put,tag=d.put,d.tag
    def wire(net,*pts,w=.3,b=False):
        d.line(net,*pts,width=w,back=b)
    def via(net,x,y):
        d.vias.append((net,(x,y)))
    for ref in ("J1","F1","Q1"):
        d.parts.pop(ref)
        d.fields.pop(ref,None)
    d.lines=[v for v in d.lines if v[0] not in ("VIN","VF") and v[1][0] not in [(71.9375,9.9),(85.7,8)]]
    d.lines=[v for v in d.lines if v[0]!="VP"]
    d.labels=[v for v in d.labels if v[0] not in ("-   +","DUT","5V","R2   HOLD","5V MAX NOMINAL   EXT CC OVP","NO LED POWER")]
    tag("R5   HOLD",67,35)
    tag("5V1   NO PD",80,104)
    tag("D6 LOGIC ONLY",95,35)
    # USB receptacle, viewed from component side. Top edge is -30.
    put("J1","port","USB4125-GF-A","CC1 VIN GND CC2 VIN GND GND",55,-26.6,180)
    put("F1","fuse","750mA","VIN VF",65,-25.5)
    wire("VIN",(53.48,-23.52),(53.48,-25.5),(63.6,-25.5),w=.6)
    wire("VIN",(56.52,-23.52),(56.52,-25.5),w=.8)
    for i,sign in enumerate((1,-1)):
        put("R"+str(40+i),"r","5k1 1%",f"CC{i+1} GND",55+sign*1.75,-19.825,-90)
        wire(f"CC{i+1}",(55+sign*.5,-23.52),(55+sign*.5,-22.9),(55+sign*1.75,-20.65))
    tag("DUT",45,-25)
    tag("USB C  5V",52,-16)
    # Adjustable hardware cutoff and active reverse-current blocking.
    put("U5","ef","TPS259474L","UV OV PG_OK PGTH VF VP DV5 GND LIM5 TIMER5",70,-9)
    put("C10","cap","100n","VF GND",72.525,-13)
    put("C11","cap","100n","VP GND",72.525,-5)
    wire("VF",(66.4,-25.5),(69.75,-22.15),(69.75,-11),w=.75)
    wire("VF",(69.75,-11),(69.75,-9),w=.25)
    wire("VF",(69.75,-13),(71.75,-13),w=.5)
    wire("VP",(70.25,-9),(70.25,-7),w=.25)
    wire("VP",(70.25,-7),(70.25,5),(73.25,8),(85.7,8),w=.7)
    wire("VP",(70.25,-5),(71.75,-5),w=.45)
    put("R42","r","3k32 1%","LIM5 GND",74,-9.225)
    wire("LIM5",(70.9,-9.225),(73.175,-9.225),w=.25)
    wire("GND",(70.9,-8.775),(72,-8.775),(72.6,-8.175),w=.25)
    via("GND",72.6,-8.175)
    # 10k/10k under-voltage enable, 37.4k/(10k+150) over-voltage monitor.
    for i,(v,y,n) in enumerate([("10k",-14,"UV"),("37k4",-6,"OV")]):
        tol=" 0.1%" if i else " 1%"
        put(f"R{43+2*i}","r",v+tol,"VF "+n,61,y-1.825,-90)
        put(f"R{44+2*i}","r","10k"+tol,n+(" GND" if i==0 else " OD"),61,y+1.825,-90)
        wire(n,(61,y-1),(61,y+1))
    wire("VF",(69.75,-18),(61,-18),(61,-16.65),w=.4)
    wire("VF",(61,-16.65),(59,-16.65),(59,-8.65),(61,-8.65))
    put("R47","r","150 1%","OD GND",61,-.825,-90)
    wire("OD",(61,-3.35),(61,-1.65))
    wire("UV",(69.1,-9.7),(67,-9.7),(62.7,-14),(61,-14),w=.25)
    wire("OV",(69.1,-9.225),(66.225,-9.225),(63,-6),(61,-6),w=.25)
    # 474L PG is open drain. Pull it up to VP, never to Feather 3V3.
    # PGTH monitors VP, 30k / 10k. Q6 body diode points from KEY to DRIVE.
    put("R48","r","20k 1%","VP PTOP",68.925,-3,180)
    put("R49","r","10k 0.1%","PTOP PGTH",65.925,-3,180)
    put("R50","r","10k 0.1%","PGTH GND",63.45,-4.40,90)
    wire("VP",(70.25,-3),(69.75,-3))
    wire("PTOP",(68.1,-3),(66.75,-3))
    wire("PGTH",(69.1,-8.3),(68.35,-8.3),(68.35,-7.3),(65.1,-4.05),(65.1,-3),(63.45,-3),(63.45,-3.575),w=.25)
    wire("PG_OK",(69.1,-8.775),(67.5,-8.775),(66.45,-7.725),w=.25)
    via("PG_OK",66.45,-7.725)
    put("R61","r","10k 1%","VP PG_OK",68,.2,180)
    wire("VP",(70.25,.2),(68.825,.2))
    wire("PG_OK",(67.175,.2),(66.45,.2))
    # Keep PG below 5 V even at the top of the intended VP range.
    put("R62","r","33k 1%","PG_OK GND",64.4,.2,180)
    wire("PG_OK",(66.45,.2),(65.225,.2))
    via("PG_OK",66.45,.2)
    wire("PG_OK",(66.45,-7.725),(66.45,.2),(66.45,8.9125),(76.9375,19.4),b=2)
    via("PG_OK",76.9375,19.4)
    wire("PG_OK",(76.9375,19.4),(76.9375,17.9))
    put("Q6","power_n","AO3400A","PG_OK REQ DRIVE",76,16.95,180)
    wire("DRIVE",(72.325,17),(75.0125,17),(75.0625,16.95))
    wire("REQ",(76.9375,16),(80,16))
    tag("OVLO   RCB",82,-12)
    # ILIM branch. Open = 220k. Closed = 220k || (120k + 10k).
    put("R92","r","120k 1%","ILIM LIMH",90.825,1)
    put("R93","r","10k 1%","LIMH LIMS",95,1)
    put("J18","link","HI ONLY","LIMS GND",95.825,-5,90)
    via("ILIM",89.7,8.95)
    via("ILIM",90,3.4)
    wire("ILIM",(89.7,8.95),(89.7,3.7),(90,3.4),b=True)
    wire("ILIM",(90,3.4),(90,1))
    wire("LIMH",(91.65,1),(94.175,1))
    wire("LIMS",(95.825,1),(95.825,-5))
    tag("HIGH  I",97,-9)
    tag("OPEN  LOW",106,-5)
    tag("OFF TO SET",100,-14)
    supervisor(d,wire,via)
    sensors(d,wire,via)
    lamps(d,wire,via)
    from uni32_switch import matrix
    matrix(d)
    # Shift the whole layout into positive board coordinates.
    d.parts={r:(k,v,ns,(x+32,y+SHIFT,ang),p) for r,(k,v,ns,(x,y,ang),p) in d.parts.items()}
    d.lines=[(net,[(x+32,y+SHIFT) for x,y in pts],w,b) for net,pts,w,b in d.lines]
    d.labels=[(l,x+32,y+SHIFT,f,p) for l,x,y,f,p in d.labels]
    d.vias=[(n,(x+32,y+SHIFT)) for n,(x,y) in d.vias]
    d.tooling=[(4,4),(180,4),(180,229)]

def supervisor(d,wire,via):
    # TPS3700 DDC. Both open drains inhibit U5 via its existing divider.
    put=d.put
    put("U13","window","TPS3700DDCR","UV GND VIN_LO VIN_HI VF UV",85,-21)
    wire("UV",(83.65,-21.95),(86.35,-21.95))
    wire("UV",(83.65,-21.95),(81.5,-21.95))
    via("UV",81.5,-21.95)
    via("UV",62.7,-14)
    wire("UV",(81.5,-21.95),(70.65,-21.95),(62.7,-14),b=2)
    wire("GND",(83.65,-21),(82,-21))
    via("GND",82,-21)
    wire("VF",(69.75,-22.15),(69.75,-23),(73.35,-26.6),(94,-26.6),w=.4)
    wire("VF",(89,-26.6),(89,-21),(86.35,-21),w=.4)
    put("C20","cap","100n","VF GND",89.775,-21)
    for i,(x,port,pad,tail) in enumerate([(78,"VIN_LO",83.65,"1k"),(94,"VIN_HI",86.35,"47")]):
        j=70+3*i
        put(f"R{j}","r",("120k" if i==0 else "130k")+" 0.1%","VF "+port,x,-24.4,-90)
        wire("VF",(x,-26.6),(x,-25.225))
        put(f"R{j+1}","r","10k 0.1%",port+f" TAP{i}",x,-18.225,-90)
        wire(port,(x,-23.575),(x,-19.05))
        wire(port,(x,-20.05),(pad,-20.05))
        put(f"R{j+2}","r",tail+" 1%",f"TAP{i} GND",x,-14.8,-90)
        wire(f"TAP{i}",(x,-17.4),(x,-15.625))
    d.tag("5.6V   TRIP",85,-24.3)

    # SN74LVC1G123. B is a software heartbeat, never free-running PWM.
    # D13 low asynchronously clears Q and holds TCA9539s in reset.
    put("U12","watch","SN74LVC1G123DCUR","GND BEAT D13 GND ARM CT RT V33",58,10)
    wire("GND",(56.45,9.25),(55.45,9.25),(55,8.8),w=.25)
    via("GND",55,8.8)
    wire("GND",(56.45,10.75),(56.45,13.1),w=.25)
    via("GND",56.45,13.1)
    wire("D13",(56.45,10.25),(54,10.25),(53.55,10.7),w=.25)
    via("D13",53.55,10.7)
    via("D13",34,10.7)
    wire("D13",(24.13,25.32),(24.13,14),(27.43,10.7),(34,10.7),w=.25)
    wire("D13",(34,10.7),(53.55,10.7),w=.25,b=2)
    put("R64","r","10k 1%","BEAT GND",50,8.925,90)
    wire("BEAT",(39.37,25.32),(39.37,17),(46.62,9.75),(56.45,9.75),w=.25)
    wire("ARM",(59.55,10.75),(59.95,10.75),(66.2,17),(70.675,17),w=.25)
    put("C18","cap","100n","V33 GND",58.775,6.1,180)
    wire("V33",(59.55,9.25),(59.55,6.1),w=.25)
    via("V33",59.55,7.65)
    wire("V33",(59.55,7.65),(59.55,12),w=.3,b=1)
    put("R65","r","220k 1%","V33 RT",62,6.2,-90)
    put("C19","cap","100n","RT CT",62,10.2,-90)
    wire("V33",(59.55,6.1),(59.55,5.375),(62,5.375))
    wire("RT",(62,7.025),(62,9.425))
    wire("RT",(59.55,9.75),(61.675,9.75),(62,9.425),w=.25)
    wire("CT",(59.55,10.25),(61.275,10.25),(62,10.975),w=.25)
    d.tag("D5 PULSE",57,14.7)


def sensors(d,wire,via):
    # Off-state isolation of the two ADC dividers. P-FET source to measured rail.
    for i,(net,pin,adc) in enumerate([("VP","A4",26.67),("VIC","A5",29.21)]):
        h=i*22
        gate,raw=f"AG{i}",f"AS{i}"
        d.put(f"Q{2+2*i}","pmos","AO3401A",f"{gate} {net} {raw}",19+h,-13)
        d.put(f"Q{3+2*i}","nmos","2N7002",f"V33 GND {gate}",10+h,-13.95)
        d.put(f"R{51+3*i}","r","10k 1%",f"{gate} {net}",14+h,-13.125,-90)
        wire(gate,(10.9375+h,-13.95),(18.0625+h,-13.95))
        wire(net,(14+h,-12.3),(14+h,-11),(18.0625+h,-11),(18.0625+h,-12.05))
        via(net,14+h,-11)
        wire("V33",(9.0625+h,-14.9),(9.0625+h,-18))
        d.put(f"R{52+3*i}","r","10k 0.1%",f"{raw} {pin}",23+h,-13)
        d.put(f"R{53+3*i}","r","10k 0.1%",pin+" GND",27+h,-13)
        wire(raw,(19.9375+h,-13),(22.175+h,-13))
        wire(pin,(23.825+h,-13),(26.175+h,-13))
        d.put(f"C{12+i}","cap","100n",pin+" GND",25.775+h,-9)
        wire(pin,(25+h,-13),(25+h,-7),(23+h,-5),(adc,-5),(adc,5))
    wire("V33",(9.0625,-18),(31.0625,-18))
    wire("V33",(9.0625,-18),(5,-18),(5,-1),(8.89,2.89),(8.89,5))
    # Separate sense traces to avoid using the controller rail as a voltage reference.
    via("VP",70.25,-2)
    wire("VP",(70.25,-2),(65,-2),(50,-17),(20,-17),(14,-11),b=True)
    via("VIC",101.525,2)
    wire("VIC",(101.525,10),(101.525,2))
    wire("VIC",(101.525,2),(62,2),(49,-11),(36,-11),b=True)
    d.tag("ADC   PROTECTED INPUT   DUT",26,-23)
    d.tag("NO BATTERY",10,-26)


def lamps(d,wire,via):
    # LEDs are powered from Feather USB only. U6 latches off on overload.
    put=d.put
    put("U6","limiter","TPS2553DBVR-1","USB GND USB FLT6 USB VLED",9,97)
    put("C14","cap","100n","USB GND",7.7,92.775,90)
    put("C15","cap","100n","VLED GND",14.775,96.05)
    # Reuse the 0805 10u part at the beginning of the LED distribution.
    put("C17",*d.parts["C9"][:2],"VLED GND",15,99.45)
    put("U7","level","74AHCT1G125","GND LDIN GND DATA VLED",9,104)
    put("C16","cap","100n","VLED GND",14.775,103.05)
    put("R58","r","1k 1%","RGB LDIN",4.8,104)
    put("R59","r","10k 1%","LDIN GND",5.625,106.825,-90)
    put("R60","r","330 1%","DATA LED0",11.8,107.825,-90)
    # Feed and data run along the left edge on B.Cu.
    wire("USB",(21.59,25.32),(21.59,27.5),(19.09,30),(7,30),(4.5,32.5),(4.5,94),(6.55,96.05),(10.3,96.05),(10.3,97),b=True,w=.45)
    via("USB",6.55,96.05)
    via("USB",12,97)
    wire("USB",(10.3,97),(12,97),b=True,w=.45)
    wire("USB",(6.55,96.05),(7.7,96.05),(7.7,93.55),w=.45)
    wire("USB",(6.55,96.05),(5.6,97),(5.6,97.95),(7.7,97.95),w=.4)
    wire("USB",(12,97),(10.3,97),(9,97),(9,97.95))
    wire("USB",(7.7,97.95),(9,97.95))
    wire("RGB",(36.83,25.32),(36.83,22),(34.83,20),(4,20),(2.5,21.5),(2.5,104),b=True)
    via("RGB",2.5,104)
    wire("RGB",(2.5,104),(3.975,104))
    wire("LDIN",(5.625,106),(5.625,104),(7.8625,104))
    wire("DATA",(10.1375,104.95),(11.8,104.95),(11.8,107))
    wire("VLED",(10.3,96.05),(14,96.05),(14,103.05),(10.1375,103.05),w=.5)
    wire("VLED",(14,103.05),(14,108),(7,115),(7,119.5),w=.5,b=True)
    via("VLED",14,101)
    wire("VLED",(14,101),(14,103.05),b=True,w=.5)
    via("VLED",7,119.5)
    # Physical order follows a top-view DIP: 1 to 16, then 32 to 17.
    for i in range(32):
        upper=i<16
        x,y=11+6.5*(i if upper else 31-i),113 if upper else 125
        sign=1 if upper else -1
        put(f"D{i+1}","light","WS2812B-2020-V6",f"LED{i+1} GND LED{i} VLED",x,y,180 if upper else 0)
        put(f"C{101+i}","cap","100n","VLED GND",x-.14*sign,y+2.55*sign,0 if upper else 180)
        din=(x-sign*.915,y-sign*.55)
        if i==0:
            wire("LED0",(11.8,108.65),(11.8,110),(10.085,111.715),din)
        elif i==16:
            wire("LED16",out,(113,113.55),(114.5,115.05),(114.5,124),(112.95,125.55),din)
        else:
            wire(f"LED{i}",out,(x-4*sign,y+.55*sign),(x-2.9*sign,y-.55*sign),din)
        out=(x+sign*.915,y+sign*.55)
        wire("VLED",(x-.915*sign,y+.55*sign),(x-.915*sign,119.5),w=.35)
        d.tag(str(i+1),x,y-2.55*sign)
    wire("VLED",(7,119.5),(109.415,119.5),w=.7)
    d.tag("PIN",4,111)
    d.tag("REF",4,126)
