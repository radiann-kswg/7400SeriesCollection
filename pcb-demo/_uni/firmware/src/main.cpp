#include <Arduino.h>
#include <Adafruit_GFX.h>
#include <Adafruit_ST7789.h>
#include <Wire.h>
#include <cJSON.h>
#include "engine.h"
#include "font.h"

extern const uint8_t startFrames[] asm("_binary_frames_bin_start");
extern const uint8_t endFrames[] asm("_binary_frames_bin_end");
Adafruit_ST7789 lcd(TFT_CS,TFT_DC,TFT_RST);
GFXcanvas16 view(240,135);
constexpr uint16_t bg=0x0863, ink=0xe73d, mint=0x674f, blue=0x65bf, amber=0xfdea, dim=0x8cf3, red=0xfaea;
constexpr int armPin=5, faultPin=9;
int selected=0;
uint32_t step=0;
bool detail=false;
bool remote=false;
bool custom=false;
Frame customFrame;
Model customModel={"USER","USER",0,0,0,0,1};

void label(int x,int y,const char *s,uint16_t color,bool part=false,int zoom=1) {
    const uint8_t *p=(const uint8_t*)s;
    while(*p && x+8*zoom<=240) {
        int u=*p++;
        if((u==208 || u==209) && (*p&192)==128) u=((u&31)<<6)|(*p++&63);
        int j=(u>=32 && u<127)?u-32:part && u>=1040 && u<=1103 ? 95+u-1040:
            part && u==1025 ? 159 : part && u==1105 ? 160 : '?' - 32;
        const uint8_t *g=part?idFont[j]:uiFont[j];
        if(zoom==1) view.drawBitmap(x,y,g,8,12,color);
        else for(int row=0;row<12;row++) for(int col=0;col<8;col++)
            if(g[row]&(128>>col)) view.fillRect(x+col*zoom,y+row*zoom,zoom,zoom,color);
        x+=8*zoom;
    }
}

void paint(const char *result=nullptr, uint32_t measured=0) {
    const Item &it=items[selected];
    const Model &m=custom?customModel:models[it.profile];
    Frame f=customFrame;
    bool valid=custom || getFrame(m,step,startFrames,endFrames-startFrames,f);
    bool seen=result && (!strcmp(result,"SAMPLE") || !strcmp(result,"IMPORT"));
    char text[36];
    view.fillScreen(bg);
    snprintf(text,sizeof(text),"UNI32 / %s   %d-%d",it.source,selected+1,itemCount);
    label(4,2,text,dim);
    label(174,2,result?result:detail && valid?"REF":"HOLD",result?red:amber);
    view.drawFastHLine(4,16,232,0x3269);
    label(4,20,it.name,ink,true,2);
    if(detail && valid) {
        snprintf(text,sizeof(text),"%s  %lu/%lu",m.kind,(unsigned long)step+1,(unsigned long)m.count);
        label(4,46,text,dim);
        for(int j=0;j<m.pins;j++) {
            uint32_t b=1UL<<j;
            bool active=(f.drive|f.sense)&b, hi=seen?(measured&contact(j+1,m.pins)):(f.high&b);
            char code[2]={char((m.v&b)?'+':(m.g&b)?'-':!active?'.':hi?'1':'0'),0};
            int row=(j>=m.pins/2);
            int x=4+14*(row?m.pins-1-j:j), y=63+row*20;
            uint16_t c=(m.v|m.g)&b?amber:!active?dim:hi?mint:blue;
            if(seen && active && hi!=bool(f.high&b)) c=red;
            view.drawRect(x,y,13,17,c);
            label(x+3,y+2,code,c);
            if(f.drive&b) view.drawFastHLine(x+2,y+14,9,c);
        }
        snprintf(text,sizeof(text),"1>%d  %d>%d   _IN  .SKIP",m.pins/2,m.pins,m.pins/2+1);
        label(4,103,text,dim);
    } else {
        label(4,50,it.nonDip?"NOT DIP":*it.logic?"LOGIC":"NO LINK",dim);
        label(86,50,it.logic,ink,true);
        label(4,69,"REFERENCE",dim);
        label(86,69,m.name,it.profile?mint:amber,true);
        label(4,95,detail?"NO VECTOR / POWER OFF":"POWER OFF   /   D0 VIEW",amber);
    }
    label(4,120,detail?"D1/D2 STEP     D0 BACK":"D1/D2 SELECT   HOLD D0 GROUP",ink);
    lcd.drawRGBBitmap(0,0,view.getBuffer(),240,135);
}

// The normal build never enables DUT power. The lab path requires both an
// independently reviewed build and a specific physical part, not an alias.
#ifdef UNI32_REVIEW_BUILD
bool writePair(uint8_t addr,uint8_t reg,uint16_t v) {
    Wire.beginTransmission(addr);
    Wire.write(reg); Wire.write(uint8_t(v)); Wire.write(uint8_t(v>>8));
    return Wire.endTransmission()==0;
}
bool readPair(uint8_t addr,uint8_t reg,uint16_t &v) {
    Wire.beginTransmission(addr);
    Wire.write(reg);
    if(Wire.endTransmission(false)!=0 || Wire.requestFrom(addr,uint8_t(2))!=2) return false;
    uint8_t lo=Wire.read();
    v=lo|(uint16_t(Wire.read())<<8);
    return true;
}
bool cycle(const Model &m,const Frame &f,uint32_t &sample) {
    uint32_t sink=ports(contacts(f.drive&~f.high,m.pins));
    for(int j=0;j<2;j++) {
        uint8_t addr=0x20+j;
        uint16_t dirs=~(sink>>(16*j)),v;
        if(!writePair(addr,6,0xffff) || !writePair(addr,2,0) || !writePair(addr,4,0) ||
           !readPair(addr,2,v) || v || !readPair(addr,4,v) || v ||
           !writePair(addr,6,dirs) || !readPair(addr,6,v) || v!=dirs) return false;
    }
    if(!digitalRead(faultPin)) return false;
    digitalWrite(armPin,HIGH);
    delay(12);
    uint16_t a,b;
    if(!digitalRead(faultPin) || !readPair(0x20,0,a) || !readPair(0x21,0,b) || !digitalRead(faultPin))
        return false;
    sample=ports(a|(uint32_t(b)<<16));
    return (sample&contacts(m.v|m.g,m.pins))==contacts(m.v,m.pins);
}
void lab() {
    digitalWrite(armPin,LOW);
    const Item &it=items[selected];
    const Model &m=models[it.profile];
    Frame f;
    if(remote || custom || !detail || !getFrame(m,step,startFrames,endFrames-startFrames,f) || !labFrame(it,m,f)) {
        paint("LOCKED"); return;
    }
    uint32_t actual=0;
    bool ok=cycle(m,f,actual);
    digitalWrite(armPin,LOW);
    bool left=writePair(0x20,6,0xffff);
    bool right=writePair(0x21,6,0xffff);
    if(!ok || !left || !right) { paint("FAULT"); return; }
    uint32_t diff=(actual^contacts(f.high,m.pins)) & contacts(f.drive|f.sense,m.pins);
    Serial.printf("%s,%lu,actual=%08lx,diff=%08lx\n",it.name,(unsigned long)step+1,
                  (unsigned long)actual,(unsigned long)diff);
    paint("SAMPLE",actual);
}
#endif

void setup() {
    pinMode(armPin,OUTPUT); digitalWrite(armPin,LOW);
    pinMode(faultPin,INPUT);
    pinMode(0,INPUT_PULLUP); pinMode(1,INPUT_PULLDOWN); pinMode(2,INPUT_PULLDOWN);
    pinMode(TFT_I2C_POWER,OUTPUT); digitalWrite(TFT_I2C_POWER,HIGH);
    pinMode(TFT_BACKLITE,OUTPUT); digitalWrite(TFT_BACKLITE,HIGH);
    Serial.begin(115200);
#ifdef UNI32_REVIEW_BUILD
    Wire.begin(SDA,SCL,100000);
    Wire.setTimeOut(10);
#endif
    lcd.init(135,240);
    lcd.setRotation(3);
    for(int i=0;i<itemCount;i++) if(!strcmp(items[i].source,edition)) { selected=i; break; }
    paint();
}

void key(int b,bool held) {
    const Item &now=items[selected];
    if(b==1) {
        custom=false;
        if(!detail) remote=false;
        if(held && !detail) {
            do { selected=(selected+1)%itemCount; } while(!strcmp(items[selected].source,now.source));
        } else detail=!detail;
        step=0;
    } else if(b==2 || b==4) {
        int delta=(b==2?-1:1)*(held?25:1);
        if(custom) return;
        if(!detail) { selected=(selected+itemCount+delta)%itemCount; remote=false; }
        else if(now.profile) {
            int count=models[now.profile].count;
            step=(int(step)+count+delta%count)%count;
        }
    }
#ifdef UNI32_REVIEW_BUILD
    else if(b==6 && held) { lab(); return; }
#endif
    paint();
}

bool selectName(const char *name) {
    remote=true; detail=false; custom=false;
    for(int i=0;name && i<itemCount;i++) if(!strcmp(name,items[i].name)) {
        selected=i; step=0; detail=true; paint(); return true;
    }
    paint("UNKNOWN"); return false;
}

// Read-only serial protocol. A number means one external observation in DIP order.
// No remote operation changes the physical mapping, ARM pin or port directions.
void packet(const char *data) {
    cJSON *j=cJSON_ParseWithOpts(data,nullptr,1);
    auto field=[&](const char *n){return cJSON_GetObjectItemCaseSensitive(j,n);};
    auto jsonText=[&](const char *n){return cJSON_GetStringValue(field(n));};
    auto number=[&](const char *n,uint32_t &value) {
        auto p=field(n);
        if(!cJSON_IsNumber(p) || p->valuedouble<0 || p->valuedouble>4294967295.0 ||
           p->valuedouble!=uint32_t(p->valuedouble)) return false;
        value=uint32_t(p->valuedouble); return true;
    };
    const char *cmd=jsonText("cmd");
    remote=true;
    Serial.write(2);
    bool reply=false;
    if(cmd && !strcmp(cmd,"set")) {
        if(selectName(jsonText("ic"))) {
            Serial.printf(R"({"ok":true,"ic":"%s","mode":"REF","power":false})",items[selected].name);
            reply=true;
        }
    } else if(cmd && detail && !strcmp(cmd,"vector")) {
        // A custom DIGITAL reference for any catalogue entry. No supply role or output permission.
        uint32_t n;
        Frame f;
        if(number("pins",n) && n>=2 && n<=32 && !(n&1) &&
           number("drive",f.drive) && number("sense",f.sense) && number("high",f.high) &&
           f.sense && !(f.drive&f.sense) && !(f.high&~(f.drive|f.sense)) &&
           (n==32 || !((f.drive|f.sense)>>n))) {
            step=0; customModel.pins=n; customFrame=f; custom=true; paint();
            Serial.print(R"({"ok":true,"mode":"USER","power":false})"); reply=true;
        }
    } else if(cmd && detail && (!strcmp(cmd,"run") || !strcmp(cmd,"check"))) {
        const Model &m=custom?customModel:models[items[selected].profile];
        Frame f=customFrame;
        uint32_t idx=step+1,actual=0;
        bool check=!strcmp(cmd,"check");
        if((!field("case") || number("case",idx)) && idx && idx<=m.count &&
           (!check || (number("actual",actual) && (m.pins==32 || !(actual>>m.pins)))) &&
           (custom || getFrame(m,idx-1,startFrames,endFrames-startFrames,f))) {
            step=idx-1;
            if(check) paint("IMPORT",contacts(actual,m.pins)); else paint();
            Serial.printf(R"({"ic":"%s","mode":"%s","power":false,"case":%lu,"drive":%lu,"sense":%lu,"high":%lu,)",
                          items[selected].name,custom?"USER":"REF",(unsigned long)idx,
                          (unsigned long)f.drive,(unsigned long)f.sense,(unsigned long)f.high);
            if(check) Serial.printf(R"("diff":%lu,"sample":"imported"})",
                                    (unsigned long)((actual^f.high)&(f.drive|f.sense)));
            else Serial.print(R"("ok":false,"detail":"REFERENCE ONLY"})");
            reply=true;
        }
    }
    if(!reply) {
        detail=false; custom=false; paint("LOCKED");
        Serial.print(R"({"ok":false,"detail":"LOCKED","power":false})");
    }
    Serial.write(3);
    cJSON_Delete(j);
}

void loop() {
    static uint32_t changed=0,repeat=0;
    static int raw=0,down=0;
    static bool held=false;
    int b=!digitalRead(0) | (digitalRead(1)<<1) | (digitalRead(2)<<2);
    uint32_t now=millis();
    if(b!=raw) { raw=b; changed=now; }
    if(now-changed>=30 && down!=raw) {
        if(!raw && down && !held) key(down,false);
        down=raw; repeat=now; held=false;
    }
    if(down && raw==down && now-repeat>=(held?180:750) && (!held || down==2 || down==4)) {
        key(down,true); held=true; repeat=now;
    }
    static String query;
    static bool framed=false,bad=false;
    for(int i=0;i<32 && Serial.available();i++) {
        char c=Serial.read();
        if(c==2) { framed=true; query=""; bad=false; }
        else if(framed && c==3) {
            packet(bad?"":query.c_str());
            framed=false; query=""; bad=false;
        } else if(!framed && c=='\n') {
            if(query.length() || bad) selectName(bad?"":query.c_str());
            query=""; bad=false;
        } else if(!c || query.length()>=192) bad=true;
        else if(c!='\r') query+=c;
    }
    delay(5);
}
