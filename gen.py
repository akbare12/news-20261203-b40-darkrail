#!/usr/bin/env python3
"""Dark-rail front page: Thursday 3 December 2026, 41 stories, 13 scenes."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W = H = 1024
NAVY=(10,30,56); RAIL=(5,18,36); CREAM=(246,236,214); INK=(20,33,58)
RED=(193,39,45); AMBER=(232,160,32); TEAL=(27,122,110); BLUE=(36,86,166)
PURPLE=(106,64,150); GREY=(90,100,118); PAPER=(250,244,226)
FD="/usr/share/fonts/truetype/dejavu/"
FN="/usr/share/fonts/truetype/noto/"
def font(name,size):
    for p in (FD+name, FN+name):
        if os.path.exists(p): return ImageFont.truetype(p,size)
    return ImageFont.truetype(FD+"DejaVuSans.ttf",size)
SER=lambda s: font("DejaVuSerif-Bold.ttf",s)
SAN=lambda s: font("DejaVuSans.ttf",s)
BOLD=lambda s: font("DejaVuSans-Bold.ttf",s)
COND=lambda s: font("NotoSans-ExtraCondensed.ttf",s)
CONDB=lambda s: font("NotoSans-ExtraCondensedBold.ttf",s)

img=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(img)
def wrap(text,f,width):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=f)<=width: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def block(x,y,text,f,width,fill,lh=None,maxlines=9):
    lh=lh or int(f.size*1.18)
    for ln in wrap(text,f,width)[:maxlines]:
        d.text((x,y),ln,font=f,fill=fill); y+=lh
    return y
def rr(x,y,w,h,fill,r=8,outline=None,ow=1):
    d.rounded_rectangle([x,y,x+w,y+h],radius=r,fill=fill,outline=outline,width=ow)

# ---------- left rail: masthead, key numbers, coverage, date check ----------
d.rectangle([0,0,208,H],fill=RAIL); d.rectangle([208,0,214,H],fill=RED)
block(16,14,"THE WORLD IN ONE PAGE",CONDB(15),180,AMBER,17)
d.text((16,40),"THURSDAY",font=SER(27),fill=CREAM)
d.text((14,66),"3",font=SER(118),fill=CREAM)
d.text((96,104),"DEC",font=SER(40),fill=AMBER)
d.text((96,148),"2026",font=SER(40),fill=CREAM)
block(16,198,"41 STORIES · 13 SCENES · 28 ALSO",CONDB(15),182,CREAM,18)
d.line([16,240,192,240],fill=AMBER,width=3)
d.text((16,248),"KEY NUMBERS",font=CONDB(14),fill=AMBER)
stats=[("5,366","Nepal flood deaths declared"),("-14%","Bitcoin in one day"),
("25 + 4","Kyiv deaths, Wed + Thu"),("20,000+","Gaza tents flooded"),
("850","India seats passed 177-65"),("20:14","UTC Europa Clipper flyby")]
y=268
for num,lab in stats:
    d.text((16,y),num,font=SER(20),fill=CREAM)
    block(114,y+4,lab,COND(14),80,(190,205,225),14,2); y+=38
d.line([16,y+2,192,y+2],fill=AMBER,width=2); y+=12
d.text((16,y),"COVERAGE OF 41",font=CONDB(14),fill=AMBER); y+=22
cov=[("Asia-Pacific",10),("Europe",9),("Americas",9),("Middle East",7),("Global/Space",5),("Africa",1)]
for name,n in cov:
    d.text((16,y),name,font=COND(13),fill=CREAM)
    d.rectangle([112,y+3,112+n*6,y+11],fill=TEAL if n>5 else AMBER)
    d.text((178,y),str(n),font=CONDB(13),fill=CREAM); y+=19
y+=8
rr(12,y,184,H-y-12,(120,18,24),8)
d.text((22,y+8),"DATE CHECK",font=CONDB(17),fill=(255,220,120))
block(22,y+30,"Deliberately left out - not 3 Dec news:",COND(13),166,CREAM,15,2)
items=["Mauritania migrant boat, 30 Nov (toll 1-2 Dec)","Copernicus Nov heat +2.05C, 2 Dec",
"Spotify Wrapped / Bad Bunny, 2 Dec","Warren Buffett dies aged 96, 1 Dec",
"Michael Caine dies aged 93, 1 Dec","Kim Jong Un arrived Beijing, 1 Dec",
"FAO food-price report, 2 Dec"]
yy=y+62
for it in items:
    yy=block(22,yy,"- "+it,COND(13),166,(255,235,220),15,3)+3

# ---------- ticker ----------
RX=226; RW=784
rr(RX,12,RW,36,AMBER,6)
d.text((RX+12,20),"KYIV MALL HIT  ·  BITCOIN -14%  ·  NEPAL TOLL 5,366  ·  GAZA TENTS FLOODED  ·  EUROPA 20:14 UTC",
       font=CONDB(17),fill=(30,20,5))

# ---------- scenes ----------
def scene(kind,x,y,w,h,c1,c2):
    d.rectangle([x,y,x+w,y+h],fill=c1)
    cx,cy=x+w//2,y+h//2
    if kind=="wave":
        d.polygon([(cx-34,y+h-14),(cx-8,y+8),(cx+16,y+h-14)],fill=(70,95,130))
        d.polygon([(cx-16,y+h-14),(cx+10,y+16),(cx+34,y+h-14)],fill=(95,125,165))
        for i in range(3):
            yy=y+h-10+i*4
            for j in range(6): d.arc([x+10+j*(w-20)//6,yy-4,x+10+(j+1)*(w-20)//6,yy+4],0,180,fill=(140,205,240),width=2)
    elif kind=="chart":
        pts=[(x+10,y+10),(x+w*0.35,y+16),(x+w*0.55,y+h*0.45),(x+w*0.75,y+h*0.6),(x+w-12,y+h-8)]
        d.line(pts,fill=c2,width=5); d.polygon([(x+w-12,y+h-8),(x+w-26,y+h-10),(x+w-14,y+h-22)],fill=c2)
        d.ellipse([cx-13,cy-13,cx+13,cy+13],outline=AMBER,width=3); d.text((cx-6,cy-11),"B",font=BOLD(17),fill=AMBER)
    elif kind=="blast":
        for i,bh in enumerate([0.55,0.8,0.65,0.9]):
            bx=x+12+i*(w-24)//4; d.rectangle([bx,y+h-bh*h,bx+(w-36)//4,y+h],fill=(35,45,70))
        d.polygon([(cx,y+8),(cx+6,cy-4),(cx+18,cy-8),(cx+9,cy+3),(cx+14,y+h-14),(cx,cy+8),(cx-14,y+h-14),(cx-9,cy+3),(cx-18,cy-8),(cx-6,cy-4)],fill=AMBER)
        d.ellipse([cx-5,cy-5,cx+5,cy+5],fill=RED)
    elif kind=="tent":
        for i in range(3):
            tx=x+14+i*(w-28)//3; d.polygon([(tx,y+h-6),(tx+(w-40)//6,y+12),(tx+(w-28)//3-6,y+h-6)],fill=c2)
        for i in range(9): d.line([x+8+i*(w-16)//8,y+4,x+2+i*(w-16)//8,y+16],fill=(170,210,255),width=2)
    elif kind=="shield":
        d.polygon([(cx,y+6),(cx+24,y+14),(cx+24,cy),(cx,y+h-6),(cx-24,cy),(cx-24,y+14)],fill=c2)
        d.line([cx-11,cy,cx-3,cy+10,cx+13,cy-10],fill=CREAM,width=4)
    elif kind=="orbit":
        d.ellipse([cx-30,cy-16,cx+30,cy+16],outline=c2,width=3)
        d.ellipse([cx-13,cy-13,cx+13,cy+13],fill=BLUE)
        d.ellipse([x+w-34,y+6,x+w-16,y+24],fill=AMBER)
        for sx,sy in [(x+14,y+10),(x+30,y+h-12),(x+w-50,y+h-10)]: d.ellipse([sx,sy,sx+4,sy+4],fill=CREAM)
    elif kind=="ship":
        d.polygon([(x+14,cy+8),(x+w-14,cy+8),(x+w-30,y+h-8),(x+30,y+h-8)],fill=c2)
        d.rectangle([cx-22,cy-14,cx+22,cy+8],fill=CREAM)
        d.ellipse([x+w-40,y+h-22,x+w-22,y+h-4],outline=RED,width=3)
        for i in range(6):
            a=i*1.047; d.line([x+w-31,y+h-13,x+w-31+11*__import__('math').cos(a),y+h-13+11*__import__('math').sin(a)],fill=RED,width=2)
    elif kind=="sun":
        d.ellipse([cx-17,cy-17,cx+17,cy+17],fill=AMBER)
        for i in range(8):
            import math; a=i*math.pi/4
            d.line([cx+21*math.cos(a),cy+21*math.sin(a),cx+29*math.cos(a),cy+29*math.sin(a)],fill=c2,width=3)
        d.arc([x+10,y+h-22,x+w-10,y+h+16],0,180,fill=(120,200,255),width=3)
    elif kind=="columns":
        d.polygon([(x+12,y+14),(cx,y+5),(x+w-12,y+14)],fill=c2)
        for i in range(5):
            bx=x+18+i*(w-36)//4; d.rectangle([bx-4,y+18,bx+4,y+h-12],fill=CREAM)
        d.rectangle([x+10,y+h-10,x+w-10,y+h-5],fill=c2)
    elif kind=="lock":
        d.rounded_rectangle([cx-20,cy-2,cx+20,y+h-7],radius=5,fill=c2)
        d.arc([cx-14,y+7,cx+14,cy+12],180,360,fill=CREAM,width=5)
        d.ellipse([cx-4,cy+8,cx+4,cy+16],fill=NAVY)
    elif kind=="train":
        d.rounded_rectangle([x+16,cy-14,x+w-16,cy+12],radius=8,fill=c2)
        for i in range(4): d.rectangle([x+26+i*(w-52)//3,cy-8,x+40+i*(w-52)//3,cy+2],fill=CREAM)
        d.line([x+8,y+h-7,x+w-8,y+h-7],fill=CREAM,width=3)
    elif kind=="scales":
        d.line([cx,y+8,cx,y+h-10],fill=CREAM,width=4); d.line([x+18,y+14,x+w-18,y+14],fill=CREAM,width=4)
        for px in (x+22,x+w-22):
            d.line([px,y+14,px-13,cy+8],fill=c2,width=2); d.line([px,y+14,px+13,cy+8],fill=c2,width=2)
            d.arc([px-15,cy-2,px+15,cy+20],0,180,fill=c2,width=3)
    else:
        d.ellipse([cx-18,cy-18,cx+18,cy+18],outline=c2,width=4)

# ---------- cards: lead order 2,5,1 then scrambled grid ----------
# num,kicker,badge,scene,head,deck,source,why,accent
leads=[
(2,"NEPAL · DISASTER","OFFICIAL","wave","3,915 missing declared dead",
 "Aug glacial flood: 5,366 dead, 1,370 missing, 33,000 hit; rebuild $4.77bn.",
 "Reuters · AP","WHY IT MATTERS: a months-old disaster gets its formal toll - and a vast rebuild bill.",TEAL),
(5,"MARKETS · CRYPTO","CONFIRMED","chart","Bitcoin plunges 14% in a day",
 "Crypto below $2 trillion after NSA warning: AI+quantum may break today's encryption.",
 "Reuters · BBC","WHY IT MATTERS: a security warning, not earnings, wiped out a seventh of Bitcoin.",PURPLE),
(1,"UKRAINE · WAR","CONFIRMED","blast","Russian missile hits Kyiv mall roof; 4 dead",
 "Obolon mall Thu; Wed: 25 dead, German embassy + National Opera hit, 90+ wounded.",
 "BBC · Reuters","WHY IT MATTERS: the capital was struck hard two days running.",RED)]
grid=[
(9,"GAZA · AID","REPORTED","tent","Winter storm floods 20,000+ tents",
 "4,902 families, 67 sites; 5 children drowned Khan Younis; 1.4m in tents.","UN OCHA · CARE",BLUE),
(11,"EUROPE · DEFENCE","OFFICIAL","shield","Denmark joins French nuclear umbrella",
 "Frederiksen + Macron signed Paris; no French weapons in Denmark, Paris controls.","Reuters · Elysee",BLUE),
(7,"SPACE · SCIENCE","TODAY","orbit","Europa Clipper Earth swing-by 20:14 UTC",
 "~3,200 km over Atlantic west of Africa, stealing speed toward Jupiter.","NASA JPL · BBC Sky at Night",PURPLE),
(3,"IRAN · ENERGY","CLAIM","ship","CLAIM: tanker hit mine in Hormuz",
 "IRGC claims mines; US denies ship hit, main lane clear. Oil briefly -2.6% to $84.72.","Reuters",RED),
(13,"SAUDI · SYRIA","REPORTED","ship","Syrian navy chief dies at Saudi base",
 "Training accident, joint probe; sources blame Houthi strike, 4 hurt Riyadh.","AP · Reuters",GREY),
(8,"GLOBAL · CLIMATE","OFFICIAL","sun","Strongest El Nino since 1950",
 "WMO: lasts until March; heat + flood risk worldwide.","Reuters · UN",RED),
(10,"INDIA · POLITICS","CONFIRMED","columns","850-seat delimitation passes 177-65",
 "Package carries 33% women's quota for 2029 election.","Hindu BusinessLine · ANI",TEAL),
(12,"BRITAIN · CYBER","OFFICIAL","lock","UK bans ransomware payments",
 "Hospitals, schools, public bodies may not pay hackers; big firms report attacks in 72h.","Reuters · BBC",BLUE),
(4,"CHINA · N KOREA","REPORTED","train","Kim Jong Un heads home by armoured train",
 "Rare China state visit ends after tea with Xi in Tianjin.","Yonhap · Reuters",GREY),
(6,"S KOREA · COURTS","CONFIRMED","scales","Kim Keon Hee 5-year sentence upheld",
 "Thursday Supreme Court ruling; total sentence 9 years.","Reuters · AP",PURPLE)]

def badge(x,y,text,color):
    w=int(d.textlength(text,font=CONDB(11)))+12
    rr(x,y,w,16,color,4); d.text((x+6,y+2),text,font=CONDB(11),fill=CREAM); return w
def lead_card(x,y,w,h,c):
    num,kick,bdg,kind,head,deck,src,why,acc=c
    rr(x,y,w,h,PAPER,9); scene(kind,x+8,y+8,w-16,44,(24,42,72),acc)
    d.ellipse([x+12,y+56,x+38,y+82],fill=acc); d.text((x+19 if num<10 else x+15,y+60),str(num),font=BOLD(14),fill=CREAM)
    d.text((x+44,y+60),kick,font=CONDB(14),fill=acc); badge(x+w-86,y+58,bdg,acc)
    yy=block(x+12,y+84,head,SER(18),w-24,INK,20,2)
    yy=block(x+12,yy+1,deck,COND(15),w-24,(45,55,75),15,3)
    d.text((x+12,y+h-50),src,font=CONDB(13),fill=GREY)
    rr(x+10,y+h-36,w-20,28,(235,222,190),6)
    block(x+16,y+h-33,why,COND(14),w-32,(90,60,20),14,2)
for i,c in enumerate(leads): lead_card(RX+i*264,56,256,222,c)

def grid_card(x,y,w,h,c):
    num,kick,bdg,kind,head,deck,src,acc=c
    rr(x,y,w,h,PAPER,8); scene(kind,x+6,y+6,w-12,32,(24,42,72),acc)
    bw=int(d.textlength(bdg,font=CONDB(11)))+12; badge(x+w-bw-8,y+20,bdg,acc)
    d.ellipse([x+8,y+42,x+30,y+64],fill=acc); d.text((x+14 if num<10 else x+11,y+46),str(num),font=BOLD(12),fill=CREAM)
    d.text((x+34,y+46),kick,font=CONDB(13),fill=acc)
    yy=block(x+9,y+68,head,SER(14),w-18,INK,16,3)
    block(x+9,yy+1,deck,COND(15),w-18,(45,55,75),15,5)
    d.text((x+9,y+h-18),src,font=CONDB(12),fill=GREY)
for i,c in enumerate(grid):
    grid_card(RX+(i%5)*159,286+(i//5)*202,151,194,c)

# ---------- also list ----------
also=["14 El Salvador forces vs gangs · France 24","15 Pope condemns W Bank church arson · AP",
"16 Nvidia Huang Senate AI-chip hearing · AP","17 Gaza force: Morocco, Kosovo, Albania · Reuters",
"18 Vatican report blames Church abuse · Reuters","19 Yamal out to 2027, hamstring · Reuters",
"20 Nobel Peace chair removed, 1st in 125y · BBC","21 Sudan 19m acutely hungry, UN warns · UN",
"22 Japan rejects China sea claim · SCMP","23 Eisenkot talks snag on two rabbis · AP",
"24 Brent settles $95.53 · Markets","25 Sri Lanka flood toll 355 · Wires",
"26 Chess Gukesh-Sindarov 4.5-2.5 · Wires","27 Fort Hood execution lane cleared · AP",
"28 Mackay M5.3 Queensland 02:21 UTC · 9 News","29 Haaland 100th goal; Arsenal 1-1, lead 4 · Reuters",
"30 Doncic 45pt triple-double, Lakers 129-123 · FLM","31 Hyland 0.6s buzzer, Wolves +24 comeback · FLM",
"32 Snooker Trump 6-2, Wu Yize 6-5 Ding · Sportradar","33 Knight Riders chase 155, win 4 wkts · Sportradar",
"34 Dow +322, 7th straight rise · Reuters","35 Gold +1.6% to $3,662/oz · Reuters",
"36 Sensex -263 before RBI call · Hindu BL","37 Safran buys Theon control EUR3.9bn · Reuters",
"38 Hershey buys BUILT $2.8bn · Reuters","39 Tech Mahindra Gemini, 50,000 staff · PRN",
"40 Brain protein ageing + APOE · Mayo/Neuron","41 Colorado snow 5-10in I-25 · NWS"]
AY=694
rr(RX,AY,492,278,(16,38,66),9,outline=(70,95,135))
d.text((RX+12,AY+8),"ALSO TODAY 14-41",font=CONDB(17),fill=AMBER)
d.text((RX+330,AY+10),"one line each, sourced",font=COND(13),fill=(170,190,215))
for i,t in enumerate(also):
    cx=RX+10+(i//14)*246; cy=AY+36+(i%14)*17
    d.text((cx,cy),t,font=COND(13),fill=CREAM)

# ---------- dotted world map with pins ----------
MX=RX+500; MW=284
rr(MX,AY,MW,278,(16,38,66),9,outline=(70,95,135))
d.text((MX+12,AY+8),"WHERE IT HAPPENED",font=CONDB(16),fill=AMBER)
cont=[ [(-168,66),(-140,70),(-125,72),(-110,68),(-95,70),(-85,66),(-80,73),(-70,62),(-65,50),(-70,44),(-74,39),(-76,35),(-81,31),(-81,26),(-84,30),(-90,21),(-97,16),(-94,17),(-87,13),(-83,9),(-79,9),(-83,15),(-90,20),(-97,26),(-106,32),(-114,34),(-122,37),(-124,46),(-132,56),(-152,60),(-165,60)],
[(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-15),(-40,-22),(-48,-26),(-57,-34),(-65,-41),(-68,-50),(-71,-54),(-74,-50),(-73,-37),(-70,-20),(-70,-18),(-75,-15),(-80,-5),(-80,1)],
[(-10,36),(-9,43),(-2,49),(0,51),(5,53),(8,55),(8,57),(18,56),(21,60),(25,66),(30,70),(45,68),(60,69),(40,64),(30,60),(28,59),(24,58),(20,54),(14,54),(10,57),(5,58),(5,60),(10,63),(18,69),(12,65),(-5,58),(-8,52),(-5,48),(-2,44),(-9,37),(0,38),(3,42),(7,44),(10,44),(12,42),(18,40),(15,38),(16,38),(19,42),(23,36),(26,38),(23,40),(19,45),(14,45),(8,44),(3,43),(-2,37)],
[(-17,15),(-10,31),(0,36),(10,37),(20,32),(32,31),(35,28),(38,22),(43,12),(51,12),(48,5),(42,-2),(40,-10),(36,-20),(33,-26),(28,-33),(20,-35),(17,-32),(12,-18),(13,-10),(9,-1),(9,4),(-8,4),(-13,8),(-17,15)],
[(30,70),(60,69),(90,75),(120,73),(150,70),(178,66),(162,60),(156,51),(142,50),(140,40),(129,33),(122,31),(120,25),(108,12),(104,6),(100,8),(98,16),(92,16),(89,22),(80,13),(77,8),(72,20),(66,25),(57,27),(52,26),(48,30),(44,29),(39,21),(35,28),(36,36),(30,36),(27,37),(30,41),(28,45),(30,50),(28,59),(30,64)],
[(113,-22),(114,-28),(115,-34),(124,-33),(130,-32),(136,-35),(140,-38),(145,-38),(150,-37),(153,-27),(153,-22),(146,-19),(142,-11),(142,-14),(136,-15),(132,-11),(126,-14),(122,-17),(118,-20)]]
def proj(lon,lat):
    return (MX+14+(lon+180)/360*(MW-28), AY+38+(78-lat)/140*196)
def inside(px,py,poly):
    c=False; j=len(poly)-1
    for i in range(len(poly)):
        xi,yi=poly[i]; xj,yj=poly[j]
        if ((yi>py)!=(yj>py)) and (px<(xj-xi)*(py-yi)/(yj-yi)+xi): c=not c
        j=i
    return c
for gy in range(AY+40,AY+232,7):
    for gx in range(MX+14,MX+MW-12,7):
        lon=(gx-MX-14)/(MW-28)*360-180; lat=78-(gy-AY-38)/196*140
        if any(inside(lon,lat,p) for p in cont):
            d.ellipse([gx,gy,gx+3,gy+3],fill=(110,150,195))
pins={1:(36,47),2:(86,30),3:(60,25),4:(119,41),5:(-38,24),6:(133,33),7:(-27,10),
8:(-152,-4),9:(28,27),10:(76,18),11:(14,60),12:(-8,56),13:(45,19)}
for n,(lon,lat) in pins.items():
    px,py=proj(lon,lat)
    d.ellipse([px-8,py-8,px+8,py+8],fill=RED,outline=CREAM,width=1)
    d.text((px-(3 if n<10 else 6),py-6),str(n),font=BOLD(10),fill=CREAM)
block(MX+12,AY+238,"Pins = cards 1-13. 5 = global markets, 7 = Atlantic flyby, 8 = Pacific El Nino.",
      COND(12),MW-24,(170,190,215),14,2)

# ---------- timeline strip ----------
TY=980
rr(RX,TY,RW,32,(16,38,66),6,outline=(70,95,135))
d.text((RX+12,TY+7),"TIMELINE UTC   02:21 Mackay M5.3   ----   THURSDAY: Kyiv · Nepal · Hormuz claim · Kim home   ----   20:14 Europa Clipper",
       font=CONDB(15),fill=CREAM)
d.text((16,H-24),"Sources on every card. Claim labelled.",font=COND(12),fill=(150,170,200))

img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png"),optimize=True)
print("saved entry.png",img.size)
