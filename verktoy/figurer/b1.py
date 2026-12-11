from xml.sax.saxutils import escape as x
TC="Roboto Condensed, Arial Narrow, Arial, sans-serif"; RB="Roboto, Arial, sans-serif"; OS="Open Sans, Segoe UI, Arial, sans-serif"
D5="#274247";D1="#f0f8f9";D2="#c3dcdc";G4="#00824d";G1="#ecfeed";GR="#5e787a";LN="#cdd3d4";UB="#b9c5c6";UF="#f3f5f5"
o=[]
def t(xx,y,s,size=17,font=OS,w="normal",fill=D5,anchor="start"):
    o.append(f'<text x="{xx}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{x(s)}</text>')
def r(xx,y,w,h,fill,stroke,sw=1,dash=None,rx=2):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<rect x="{xx}" y="{y}" width="{w}" height="{h}" rx="{rx}" ry="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def l(x1,y1,x2,y2,stroke=D5,sw=2,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def mark(cx,cy,n):
    o.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="{D5}" stroke="none" stroke-width="1"/>'); t(cx,cy+6,str(n),16,RB,"bold","#ffffff","middle")
o.append('<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">')
r(0,0,1920,1080,"#ffffff","none",0,rx=0)
t(60,92,"Fra mål til indikator",46,TC,"bold")
t(60,136,"17 mål, 169 delmål og 234 globale indikatorer – og Norge legger til egne",24,OS,"normal",GR)
l(60,160,1860,160,D2,1)
r(1764,62,96,30,D5,D5,1,rx=15); t(1812,82,"Oversikt",15,OS,"600","#ffffff","middle")
# separators
for y in (350,530,715): l(60,y,1400,y,LN,1)
# Norge zone
r(440,735,960,240,D1,D2,1)
t(1384,758,"NORGE",15,OS,"600",GR,"end")
# left labels
rows=[(1,215,"Mål","17","i Agenda 2030 (2015)"),(2,395,"Delmål","169","konkrete mål under målene"),
      (3,575,"Globale indikatorer","234","unike, revidert i 2025"),(4,760,"SSBs indikatorsett","253","26 rene globale · 77 kombinerte")]
for n,y,name,num,sub in rows:
    mark(80,y+12,n); t(108,y+20,name,24,RB,"bold"); t(108,y+76,num,52,TC,"bold"); t(108,y+106,sub,17,OS,"normal",GR)
t(108,760+130,"150 rene nasjonale",17,OS,"normal",GR); t(108,760+164,"+ 236 forslag som ikke",17,OS,"normal",GR); t(108,760+188,"er laget",17,OS,"normal",GR)
# connectors (structure)
l(680,300,680,395); l(740,485,740,575); l(1160,485,1160,575); l(500,485,500,772)
l(1160,665,1160,790)
o.append(f'<polygon points="1160,790 1153,777 1167,777" fill="{D5}"/>')
t(1172,735,"norsk versjon",16,OS,"600",D5)
# boxes
r(470,220,420,80,"#ffffff",D5); t(492,256,"Mål 1",20,RB,"bold"); t(492,284,"Utrydde fattigdom",20)
t(910,268,"… og 16 andre mål",17,OS,"normal",GR)
r(470,395,900,90,"#ffffff",D5); t(492,428,"Delmål 1.2",20,RB,"bold")
t(492,458,"Innen 2030 minst halvere andelen som lever i fattigdom, slik den er definert nasjonalt",18)
t(1380,445,"",1)
r(560,575,360,90,G1,G4); t(580,606,"1.2.1",19,RB,"bold"); t(580,632,"Andel under den nasjonale",17); t(580,654,"fattigdomsgrensen",17)
r(960,575,400,90,G1,D5,2); t(980,606,"1.2.2",19,RB,"bold"); t(980,632,"Andel som lever i fattigdom",17); t(980,654,"etter nasjonale definisjoner",17)
r(470,772,400,92,G1,G4); t(490,802,"1.2.a  Nasjonal indikator",19,RB,"bold"); t(490,828,"Innvandrere i husholdninger med",17); t(490,850,"vedvarende lavinntekt",17)
r(960,790,400,92,G1,D5,2); t(980,820,"1.2.2  Nasjonal variant",19,RB,"bold"); t(980,846,"Personer i husholdninger med",17); t(980,868,"vedvarende lavinntekt",17)
r(470,885,400,70,UF,UB,1,"6 4"); t(490,914,"Forslag, ikke laget",19,RB,"bold",GR); t(490,940,"236 i alt, fordelt på delmålene",17,OS,"normal",GR)
# panel
r(1440,180,420,806,D1,"none",0,rx=2); r(1440,180,420,5,G4,"none",0,rx=0)
pts=[("Mål",["Politiske løfter i Agenda 2030,","vedtatt av FN i 2015. Ikke","målinger i seg selv."]),
     ("Delmål",["169 konkrete mål. Nummereres","med målet foran: 1.2."]),
     ("Globale indikatorer",["234 unike indikatorer, vedtatt","i 2017 og revidert i 2025.","Felles for alle land."]),
     ("SSBs indikatorsett",["253 indikatorer, telt én gang.","En global indikator med norsk","variant er kombinert. Egne","norske indikatorer får bokstav:","1.2.a. 236 forslag er ikke laget."])]
y=232
for i,(h,lines) in enumerate(pts,1):
    mark(1475,y-7,i); t(1502,y,h,20,RB,"bold")
    for j,ln in enumerate(lines): t(1502,y+32+j*25,ln,17)
    y+=32+len(lines)*25+44
# legend
lx=60; ly=1046
r(lx,ly-15,22,18,"#ffffff",D5); t(lx+32,ly,"Mål og delmål",16,OS,"normal",D5)
r(lx+200,ly-15,22,18,G1,G4); t(lx+232,ly,"Indikator",16)
r(lx+360,ly-15,22,18,G1,D5,2); t(lx+392,ly,"Eksempelet som følges",16)
r(lx+620,ly-15,22,18,UF,UB,1,"4 3"); t(lx+652,ly,"Forslag, ikke laget",16)
r(lx+840,ly-15,22,18,D1,D2); t(lx+872,ly,"Norge",16)
t(1860,ly,"Utkast 11.12.2026 · Kilder: FN, Meld. St. 40, SSB",15,OS,"normal",GR,"end")
o.append('</svg>')
open(__import__('pathlib').Path(__file__).resolve().parents[2]/'docs'/'figurer'/'B1.svg','w').write("\n".join(o))
