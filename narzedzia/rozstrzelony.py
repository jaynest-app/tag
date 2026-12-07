"""Rysunek rozstrzelony JayTag M na stronę główną, liczony z plików STL z ../pliki.

Rzut aksonometryczny z z-buforem; kontury z bufora normalnych i głębokości, osie składania przerywane.
Zapisuje w ../assets/: jaytag-rozstrzelony-<język>.svg (z nazwami części) i jaytag-rozstrzelony-numery.svg
(numery zamiast nazw, na telefon; legenda jest na stronie). Potrzebuje numpy, opencv-python, pillow i reportlab (kod QR).
"""
import base64
import io
import math
import os

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
BAZA=os.path.join(os.path.dirname(os.path.abspath(__file__)),".."); R=os.path.join(BAZA,"pliki","")
E=math.radians(31); CE,SE=math.cos(E),math.sin(E); Q=math.sqrt(2)
PX=8.0; SS=3; S=PX*SS
def stl(f):
    d=open(R+f,"rb").read(); return np.frombuffer(d[84:],dtype=np.dtype([("n","<f4",3),("v","<f4",(3,3)),("a","<u2")]))["v"].astype(float).copy()
def proj(p):
    p=np.asarray(p,float); sx=(p[...,0]-p[...,1])/Q; q=(p[...,0]+p[...,1])/Q
    return sx, p[...,2]*CE+q*SE, p[...,2]*SE-q*CE
def rotz(a,k):
    for _ in range(k%4): a=np.stack([-a[...,1],a[...,0],a[...,2]],-1)
    return a
def box(w,h,t,z0,cx=0,cy=0):
    x0,x1,y0,y1,z1=cx-w/2,cx+w/2,cy-h/2,cy+h/2,z0+t
    v=np.array([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0],[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]])
    f=[(0,2,1),(0,3,2),(4,5,6),(4,6,7),(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7)]
    return v[np.array(f)]
def cyl(cx,cy,z0,r,t,n=96):
    a=np.linspace(0,2*np.pi,n+1); p=np.stack([cx+r*np.cos(a),cy+r*np.sin(a)],1); T=[]
    for i in range(n):
        A,B=p[i],p[i+1]; l=lambda q,z:[q[0],q[1],z]; c=[cx,cy]
        T+= [[l(c,z0+t),l(A,z0+t),l(B,z0+t)],[l(c,z0),l(B,z0),l(A,z0)],[l(A,z0),l(B,z0),l(B,z0+t)],[l(A,z0),l(B,z0+t),l(A,z0+t)]]
    return np.array(T)
# --- części ---
korpus=stl("M/JayTag-M-1-korpus-PLA.stl"); korpus[...,1]-=0.18404
ramka=stl("M/JayTag-M-2-ramka-PLA.stl"); ramka=ramka*np.array([1,-1,-1]); ramka[...,2]+=5.55     # płytą do góry
kontra=stl("M/JayTag-M-4-kontra-PLA.stl"); v=kontra.reshape(-1,3)
szer_g=np.ptp(v[v[:,1]>v[:,1].max()-5][:,0]); szer_d=np.ptp(v[v[:,1]<v[:,1].min()+5][:,0])
if szer_d>szer_g: kontra=rotz(kontra,2)
v=kontra.reshape(-1,3); kontra[...,1]+=29.5-v[:,1].max(); kontra[...,0]-=(v[:,0].max()+v[:,0].min())/2
u=stl("uszy/JayTag-3-uszy-PLA.stl"); cx=u[...,0].mean(1); uszy=[]
for c in (60,80,100):
    t=u[(cx>c-9)&(cx<c+9)].copy(); t[...,0]-=c; v=t.reshape(-1,3)
    uszy.append(t)
MAG=[(-23.5,23.5),(23.5,23.5),(0,-20.5)]
Z=dict(ramka=120,okno=93,wkladka=65,korpus=28,tasma=4,moc=-32,mag2=-58,kontra=-82)
PARTS=[]; add=lambda n,t,c,**k:PARTS.append(dict(n=n,t=t,c=c,**k))
BIALY=(252,253,254)
add("korpus",korpus+[0,0,Z["korpus"]],BIALY)
add("ramka",ramka+[0,0,Z["ramka"]],(205,158,98))
add("wkladka",box(60,60,0.25,Z["wkladka"]),(255,255,255))
add("tasma",box(42,19,0.6,Z["tasma"],0,1),(242,196,84))
for m in MAG: add("magnes",cyl(*m,Z["moc"],4,2),(126,136,148))
for m in MAG: add("magnes2",cyl(*m,Z["mag2"],4,2),(126,136,148))
add("kontra",kontra+[0,0,Z["kontra"]],(198,216,232))
# uszy: język w stronę korpusu; w pliku sprawdzamy, który koniec jest językiem (cieńszy)
def ucho(t,bok,odl):
    v=t.reshape(-1,3); ym,yM=v[:,1].min(),v[:,1].max()
    hi=np.ptp(v[v[:,1]>yM-3][:,2]); lo=np.ptp(v[v[:,1]<ym+3][:,2])
    t=t.copy()
    if hi>lo: t=rotz(t,2); v=t.reshape(-1,3); ym,yM=v[:,1].min(),v[:,1].max()   # język ku +y
    v=t.reshape(-1,3); t[...,1]-=v[:,1].max()-6.5                                # nasada języka na y=0
    t[...,1]-=32.5+odl                                                           # dolna krawędź korpusu (−y)
    return rotz(t,bok)
add("ucho1",ucho(uszy[0],0,20)+[0,0,Z["korpus"]],BIALY)   # −y
add("ucho2",ucho(uszy[1],3,20)+[0,0,Z["korpus"]],BIALY)   # −x
add("ucho3",ucho(uszy[2],1,20)+[0,0,Z["korpus"]],BIALY)   # +x
add("okno",box(60,60,1,Z["okno"]),(150,200,232),alpha=0.30)
allp=np.concatenate([p["t"].reshape(-1,3) for p in PARTS]); sx,sy,_=proj(allp)
M=4; X0,X1,Y0,Y1=sx.min()-M,sx.max()+M,sy.min()-M,sy.max()+M
W,H=int((X1-X0)*S),int((Y1-Y0)*S); W-=W%SS; H-=H%SS
def scr(p):
    a,b,c=proj(p); return (a-X0)*S,(Y1-b)*S,c
zb=np.full((H,W),-1e9,np.float32); idb=np.zeros((H,W),np.int16); nb=np.zeros((H,W,3),np.float32)
def raster(t,pid,zb,idb,nb):
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); l=np.linalg.norm(n,axis=1); ok=l>1e-7; t,n=t[ok],n[ok]/l[ok][:,None]
    vis=n@np.array([-CE/Q,-CE/Q,SE])>1e-4; t,n=t[vis],n[vis]
    x,y,d=scr(t); xa=np.maximum(np.floor(x.min(1)).astype(int),0); xb=np.minimum(np.ceil(x.max(1)).astype(int),W-1); ya=np.maximum(np.floor(y.min(1)).astype(int),0); yb=np.minimum(np.ceil(y.max(1)).astype(int),H-1)
    for i in range(len(t)):
        x0,x1,x2=x[i]; y0,y1,y2=y[i]; D=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(D)<1e-9: continue
        gx=np.arange(xa[i],xb[i]+1)+.5; gy=(np.arange(ya[i],yb[i]+1)+.5)[:,None]
        b1=((gx-x0)*(y2-y0)-(x2-x0)*(gy-y0))/D; b2=((x1-x0)*(gy-y0)-(gx-x0)*(y1-y0))/D
        m=(b1>=-1e-6)&(b2>=-1e-6)&(b1+b2<=1+1e-6)
        if not m.any(): continue
        z=d[i,0]+b1*(d[i,1]-d[i,0])+b2*(d[i,2]-d[i,0]); sl=np.s_[ya[i]:yb[i]+1,xa[i]:xb[i]+1]
        m&=z>zb[sl]; zb[sl][m]=z[m]; idb[sl][m]=pid; nb[sl][m]=n[i]
for k,p in enumerate(PARTS,1):
    if "alpha" not in p: raster(p["t"],k,zb,idb,nb)
# --- tekstura wkładki ---
from reportlab.graphics.barcode.qr import QrCodeWidget
qw=QrCodeWidget("https://jaynest-app.github.io/tag/",barLevel="M"); qw.qr.make(); mod=np.array([[bool(c) for c in r] for r in qw.qr.modules])
TS=40; tex=Image.new("RGB",(60*TS,60*TS),"white"); dr=ImageDraw.Draw(tex); nq=len(mod); qs=44.0; mm=qs/nq; ox,oy=8,4.5
for r in range(nq):
    for c in range(nq):
        if mod[r,c]: dr.rectangle([(ox+c*mm)*TS,(oy+r*mm)*TS,(ox+(c+1)*mm)*TS-1,(oy+(r+1)*mm)*TS-1],fill=(20,24,28))

for plik in ("/usr/share/fonts/opentype/inter/Inter-Bold.otf","/System/Library/Fonts/Helvetica.ttc","DejaVuSans-Bold.ttf"):
    try: fo=ImageFont.truetype(plik,int(6.2*TS)); break
    except OSError: pass
else: fo=ImageFont.load_default(int(6.2*TS))
dr.text((30*TS,54.2*TS),"JayTag",font=fo,fill=(20,24,28),anchor="mm")
tx=np.array(tex)
# --- cieniowanie ---
L=np.array([-0.30,-0.62,0.95]); L/=np.linalg.norm(L)
col=np.full((H,W,3),255,np.float32)
def cien(n): return np.clip(0.66+0.40*np.maximum(n@L,0),0,1)
pal=np.array([(255,255,255)]+[p["c"] for p in PARTS],np.float32); mk=idb>0
col[mk]=pal[idb[mk]]*cien(nb[mk])[:,None]
ki=[k for k,p in enumerate(PARTS,1) if p["n"]=="wkladka"][0]; yy,xx=np.where((idb==ki)&(nb[...,2]>.9))
a=xx/S+X0; b=Y1-yy/S; z=Z["wkladka"]+.25; q=(b-z*CE)/SE; px=(q+a)/Q; py=(q-a)/Q
col[yy,xx]=tx[np.clip(((30-py)*TS).astype(int),0,60*TS-1),np.clip(((px+30)*TS).astype(int),0,60*TS-1)].astype(np.float32)*0.995
def kontury(zb,idb,nb):
    e=np.zeros((H,W),bool)
    for dy,dx in((0,1),(1,0)):
        s1=np.s_[:H-dy,:W-dx]; s2=np.s_[dy:,dx:]
        r=(idb[s1]!=idb[s2])|(((nb[s1]*nb[s2]).sum(-1)<math.cos(math.radians(24)))&(idb[s1]>0)&(idb[s2]>0))
        e[s1]|=r
    zz=np.where(idb>0,zb,0); lap=np.abs(cv2.Laplacian(zz.astype(np.float32),cv2.CV_32F)); e|=(lap>0.55)&(idb>0)
    return e
INK=np.array([15,54,71],np.float32)
ed=cv2.dilate(kontury(zb,idb,nb).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(4,4)))>0
col[ed]=INK
alpha=np.where(mk|ed,255,0).astype(np.float32)
# --- osie (przerywane), widoczne tylko tam, gdzie nic ich nie zasłania ---
OSIE=[]
k=31.0
for sxx,syy in((k,-k),(-k,k)): OSIE.append(((sxx,syy,Z["korpus"]+5),(sxx,syy,Z["ramka"]+1)))
for m in MAG: OSIE+= [((*m,Z["moc"]+2),(*m,Z["korpus"])),((*m,Z["kontra"]+1),(*m,Z["mag2"]))]   # bez linii między magnesami
zu=Z["korpus"]+1.9
OSIE+= [((0,-32.5,zu),(0,-46,zu)),((-32.5,0,zu),(-46,0,zu)),((32.5,0,zu),(46,0,zu))]
osbuf=np.zeros((H,W),np.uint8)
def os_(p,q):
    p,q=np.array(p,float),np.array(q,float); n=int(np.linalg.norm(q-p)*S*1.2); t=np.linspace(0,1,n); P=p+(q-p)*t[:,None]; x,y,d=scr(P)
    s=t*np.linalg.norm(q-p); xi,yi=x.astype(int).clip(0,W-1),y.astype(int).clip(0,H-1)
    vis=((s%3.0)<1.9)&(d>zb[yi,xi]-0.02); osbuf[yi[vis],xi[vis]]=255
for p,q in OSIE: os_(p,q)
osm=cv2.dilate(osbuf,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(4,4)))>0
osm&=~ed; col[osm]=(86,120,140); alpha[osm]=255
# --- okienko przezroczyste ---
z2=np.full((H,W),-1e9,np.float32); i2=np.zeros((H,W),np.int16); n2=np.zeros((H,W,3),np.float32)
for kk,p in enumerate(PARTS,1):
    if "alpha" in p: raster(p["t"],kk,z2,i2,n2); A=p["alpha"]; C=np.array(p["c"],np.float32)
on=(i2>0)&(z2>zb); a0=alpha/255
mix=A+ (1-A)*0
col[on]=np.where((a0[on]>0)[:,None],col[on]*(1-A)+C*A,C*0+(225,239,249)); alpha[on]=np.maximum(alpha[on],235)
ge=cv2.dilate((kontury(z2,i2,n2)&(z2>=zb-5)).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)))>0
ge&=(zb<z2+3)|(idb==0); col[ge]=(60,120,165); alpha[ge]=255
# odblask na okienku
for s0,s1 in((-14,-7),(-4,-1.5)):
    yy,xx=np.where(on&(n2[...,2]>.9)); a=xx/S+X0; b=Y1-yy/S; q=(b-(Z["okno"]+1)*CE)/SE; px=(q+a)/Q; py=(q-a)/Q
    m=(px>s0)&(px<s1); col[yy[m],xx[m]]=col[yy[m],xx[m]]*.6+255*.4
# --- do 1x ---
pre=np.dstack([col*(alpha/255)[...,None],alpha]); sm=cv2.resize(pre,(W//SS,H//SS),interpolation=cv2.INTER_AREA); al=sm[...,3:4]; rgb=np.where(al>0,sm[...,:3]/np.maximum(al/255,1e-6),255)
img=np.dstack([rgb.clip(0,255),al]).astype(np.uint8)
bufor=io.BytesIO(); Image.fromarray(img,"RGBA").save(bufor,"PNG",optimize=True); PNG=base64.b64encode(bufor.getvalue()).decode()
IW,IH=W//SS,H//SS

# --- podpisy ---
def pt(x,y,z):
    sx,up,_=proj((x,y,z)); return (sx-X0)*PX,(Y1-up)*PX
# klucz, strona (P prawa, L lewa), punkt na części; kolejność = numer w wersji na telefon
CZ=[("ramka","P",pt(31.5,-31.5,Z["ramka"]+5.5)),("okienko","P",pt(29,-29,Z["okno"]+1)),("wkladka","P",pt(28.5,-28.5,Z["wkladka"]+.2)),
    ("wstazka","P",pt(58,0,Z["korpus"]+3)),("korpus","P",pt(32.5,-30.5,Z["korpus"]+2.5)),("gwozdzik","L",pt(-61,1.5,Z["korpus"]+2)),
    ("wkret","P",pt(1.5,-61,Z["korpus"]+2)),("tasma","L",pt(-17.5,-3.5,Z["tasma"]+.6)),("magnesy","L",pt(-27,24,Z["moc"]+1)),
    ("magnesy2","L",pt(-27,24,Z["mag2"]+1)),("kontra","L",pt(-27.5,25,Z["kontra"]+2))]
NAZWY={
 "pl":dict(ramka=("Ramka","w dowolnym kolorze"),okienko=("Okienko","przezroczysty akryl 1 mm"),wkladka=("Wkładka z kodem QR",""),wstazka=("Ucho na wstążkę",""),korpus=("Korpus","gniazda na każde mocowanie"),gwozdzik=("Ucho na gwoździk",""),wkret=("Ucho na wkręt",""),tasma=("Taśma dwustronna",""),magnesy=("Magnesy 8 × 2 mm","trzymają na metalu"),magnesy2=("Magnesy kontry",""),kontra=("Kontra","trzyma przez materiał")),
 "en":dict(ramka=("Frame","snaps on, any colour"),okienko=("Window","clear 1 mm acrylic"),wkladka=("Insert with a QR code",""),wstazka=("Ribbon ear",""),korpus=("Body","sockets for every mount"),gwozdzik=("Nail ear",""),wkret=("Screw ear",""),tasma=("Double-sided tape",""),magnesy=("Magnets 8 × 2 mm","hold on metal"),magnesy2=("Backing plate magnets",""),kontra=("Backing plate","holds through fabric")),
 "de":dict(ramka=("Rahmen","rastet ein, jede Farbe"),okienko=("Fenster","klares Acryl, 1 mm"),wkladka=("Einleger mit QR-Code",""),wstazka=("Lasche für Band",""),korpus=("Grundkörper","für jede Befestigung"),gwozdzik=("Lasche für Nagel",""),wkret=("Lasche für Schraube",""),tasma=("Doppelklebeband",""),magnesy=("Magnete 8 × 2 mm","halten auf Metall"),magnesy2=("Gegenplatten-Magnete",""),kontra=("Gegenplatte","hält durch Stoff")),
 "ja":dict(ramka=("フレーム","はめ込み式、色は自由"),okienko=("窓","透明アクリル 1 mm"),wkladka=("QR コードのインサート",""),wstazka=("リボン用タブ",""),korpus=("本体","すべての取り付け方に対応"),gwozdzik=("釘用タブ",""),wkret=("ネジ用タブ",""),tasma=("両面テープ",""),magnesy=("磁石 8 × 2 mm","金属に付く"),magnesy2=("裏当ての磁石",""),kontra=("裏当て","布越しに固定"))}
T,G="#0f3647","#4f6877"; F='font-family="Inter, -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Hiragino Sans, Noto Sans JP, sans-serif"'
def poczatek(w,h,lm,tm,tytul):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>{tytul}</title><rect width="{w}" height="{h}" fill="#fff"/>',
            f'<image x="{lm}" y="{tm}" width="{IW}" height="{IH}" xlink:href="data:image/png;base64,{PNG}"/>']
def zapisz(nazwa,o): io.open(os.path.join(BAZA,"assets",nazwa),"w",encoding="utf-8").write("\n".join(o+["</svg>"])+"\n")
for jezyk,N in NAZWY.items():
    LM=RM=440; TM=30; w,h=IW+LM+RM,IH+2*TM; o=poczatek(w,h,LM,TM,"JayTag")
    for k,st,(x,y) in CZ:
        x+=LM; y+=TM; t,d=N[k]; xe=w-RM+24 if st=="P" else LM-24; xt=xe+12 if st=="P" else xe-12; an="start" if st=="P" else "end"
        o.append(f'<path d="M{x:.1f} {y:.1f}H{xe}" stroke="{T}" stroke-width="1.8" fill="none"/><circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{T}"/>')
        o.append(f'<text x="{xt}" y="{y+11:.1f}" {F} font-size="33" font-weight="700" fill="{T}" text-anchor="{an}">{t}</text>')
        if d: o.append(f'<text x="{xt}" y="{y+46:.1f}" {F} font-size="25" fill="{G}" text-anchor="{an}">{d}</text>')
    zapisz(f"jaytag-rozstrzelony-{jezyk}.svg",o)
LM=RM=90; TM=20; w,h=IW+LM+RM,IH+2*TM; o=poczatek(w,h,LM,TM,"JayTag")
for i,(k,st,(x,y)) in enumerate(CZ,1):
    x+=LM; y+=TM; xc=w-38 if st=="P" else 38
    o.append(f'<path d="M{x:.1f} {y:.1f}H{xc}" stroke="{T}" stroke-width="2.5" fill="none"/><circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{T}"/><circle cx="{xc}" cy="{y:.1f}" r="31" fill="{T}"/>')
    o.append(f'<text x="{xc}" y="{y+12:.1f}" {F} font-size="34" font-weight="700" fill="#fff" text-anchor="middle">{i}</text>')
zapisz("jaytag-rozstrzelony-numery.svg",o)
print("ok",IW,IH)
