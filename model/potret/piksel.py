"""Potret piksel anime untuk panel ultimate, 112x104, digambar langsung di ukuran aslinya.
python piksel.py <folder> -> potret-*.png + pratinjau"""
import sys,math; import numpy as np; from PIL import Image,ImageDraw
from tinta import cr
W,H=112,104; BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
def hx(s): return tuple(int(s[i:i+2],16) for i in(1,3,5))+(255,)
def ramp(s): return [hx('#'+c) for c in s.split()]
YY,XX=np.mgrid[0:H,0:W].astype(float)
class P:
    def __init__(s): s.a=np.zeros((H,W,4),'u1')
    def isi(s,m,R,t,ink=True,dz=.5):
        """m topeng, R warna gelap->terang (R[0]=garis tepi), t kecerahan 0..1"""
        n=len(R)-1; q=np.clip(np.floor(t*n+np.tile(BAY,(H//4,W//4))*dz),0,n-1).astype(int)+1; q=np.broadcast_to(q,(H,W)); C=np.array(R,'u1'); s.a[m]=C[q[m]]
        if ink:
            g=m.copy(); g[1:]&=m[:-1]; g[:-1]&=m[1:]; g[:,1:]&=m[:,:-1]; g[:,:-1]&=m[:,1:]; e=m&~g; e[H-1]=e[0]=False; e[:,0]=e[:,W-1]=False; s.a[e]=R[0]
    def topeng(s,pts,halus=1):
        im=Image.new('1',(W,H)); q=cr(pts,True) if halus else pts; ImageDraw.Draw(im).polygon([(round(x),round(y)) for x,y in q],fill=1); return np.asarray(im).copy()
    def bentuk(s,pts,R,t=.6,halus=1,ink=True,clip=None,dz=.5):
        m=s.topeng(pts,halus); m=m if clip is None else m&clip; dz=dz if callable(t) else 0; s.isi(m,R,t(XX,YY) if callable(t) else np.full((H,W),t),ink,dz); return m
    def helai(s,a,c,b,w,R,side=-1,ring=(.34,.1),p=.75,base=.5,akar=.75,clip=None):
        """helai rambut meruncing dari a ke b lewat kendali c, dengan pita kilap"""
        U=np.linspace(0,1,60); px=(1-U)**2*a[0]+2*U*(1-U)*c[0]+U*U*b[0]; py=(1-U)**2*a[1]+2*U*(1-U)*c[1]+U*U*b[1]
        d=(XX[...,None]-px)**2+(YY[...,None]-py)**2; k=d.argmin(2); u=U[k]; tx,ty=np.gradient(px)[k],np.gradient(py)[k]; L=np.hypot(tx,ty)+1e-6
        v=((XX-px[k])*-ty+(YY-py[k])*tx)/L; h=w*np.minimum(1,akar+u*2)*(1-u)**p+.45; m=(d.min(2)<=h*h)
        if clip is not None: m=m&clip
        r=v/np.maximum(h,.6)*side; t=base+.3*r-.12*u+.5*np.exp(-((u-ring[0]-.05*np.sin(v*2.1))/ring[1])**2)*(r>-.55); s.isi(m,R,t)
    def peta(s,rows,pal,x,y):
        for j,r in enumerate(rows.split()):
            for i,c in enumerate(r):
                if c!='.' and 0<=x+i<W and 0<=y+j<H: s.a[y+j,x+i]=hx(pal[c])
    def garis(s,pts,c,w=1):
        im=Image.fromarray(s.a); ImageDraw.Draw(im).line([(round(x),round(y)) for x,y in pts],fill=hx(c),width=w); s.a=np.asarray(im).copy()
    def rona(s,cx,cy,rx,ry,c,clip=None):
        m=((XX-cx)/rx)**2+((YY-cy)/ry)**2<=1; k=m&((XX+YY)%2==0); s.a[k&(s.a[...,3]>0)]=hx(c)
SK=ramp('7a3a38 b8685a e29a7c f7c6a2 ffe2c6'); PUTIH=ramp('4a3850 9a86a0 cdbccc efe6ea ffffff'); EMAS=ramp('5a2c14 a8621c e09a2a ffcf4a fff3a8'); BAJA=ramp('28304a 5c6c90 98acc8 d4e2f0 ffffff')
MK=dict(K='#1c1220',k='#6e3a40',W='#c9bcd6',w='#ffffff',p='#180c18'); MK['*']='#ffffff'
def mata(k,far,near,iris,fx,fy,nx,ny): pal={**MK,**{str(i+1):c for i,c in enumerate(iris)}}; k.peta(far,pal,fx,fy); k.peta(near,pal,nx,ny)
GALAK_F='''.KKKK......
KKKKKKKK...
.KKKKKKKKK.
.KW11ppWWKK
.KW*1pp2WK.
..W**pp3w..
..w22pp3w..
..w233342..
...w3443w..
....kkkk...'''
GALAK_N='''..........KKKK.
.....KKKKKKKKKK
..KKKKKKKKKKKK.
KKKWW1pp11WWKK.
.KWW*1pp122WK..
..WW**pp233w...
..ww22pp333w...
..ww2333344w...
...ww34443ww...
.....kkkkk.....'''
def wajah(k,F,R=SK,gelap=()):
    m=k.bentuk(F,R,lambda x,y:.86-.011*np.maximum(0,x-62)-.008*np.maximum(0,y-74),dz=.12)
    for q in gelap: k.bentuk(q,R,.4,clip=m&k.topeng(F),ink=False,dz=.2)
    return m
def ren():
    k=P(); Hr=ramp('160e1e 2c1c38 47304f 74486a c07a88'); Rd=ramp('4c0c1c 98142a d82a34 ff6248 ffb088')
    for a,c,b,w in(((80,34),(98,24),(111,34),4),((80,38),(100,40),(111,54),4)): k.helai(a,c,b,w,Rd,p=.3)
    for a,c,b,w in(((52,22),(54,8),(64,0),7),((62,22),(72,6),(88,0),8),((70,26),(90,12),(106,12),9),((74,34),(94,28),(110,40),9),((76,44),(92,46),(103,64),8),((74,54),(86,62),(90,80),7),((42,24),(36,10),(40,2),7),((36,30),(22,20),(18,8),7),((34,36),(20,34),(10,30),6)): k.helai(a,c,b,w,Hr)
    # badan
    k.bentuk([(48,74),(66,72),(70,92),(46,92)],SK,.35); k.bentuk([(8,106),(8,106),(16,94),(40,86),(48,84),(58,106),(58,106)],PUTIH,lambda x,y:.95-.01*(y-84),dz=.15); k.bentuk([(56,106),(56,106),(66,84),(80,88),(100,96),(106,106),(106,106)],PUTIH,.5)
    k.bentuk([(44,84),(49,82),(60,106),(52,106)],Rd,.6,0); k.bentuk([(56,106),(68,81),(73,84),(64,106)],Rd,.4,0)
    F=[(35,34),(34,50),(35,60),(38,68),(45,77),(52,82),(56,82),(65,77),(73,68),(77,56),(77,34)]
    m=wajah(k,F,gelap=[[(30,30),(30,30),(30,48),(38,50),(46,47),(54,52),(62,48),(70,54),(72,64),(66,76),(56,86),(56,86),(84,86),(84,86),(84,30),(84,30)]])
    k.bentuk([(76,52),(80,48),(83,52),(81,60),(76,64)],SK,.5)
    mata(k,GALAK_F,GALAK_N,('#5c0c14','#b81c24','#f04a2c','#ffb03a'),37,49,55,49)
    k.garis([(37,47),(42,47),(47,50)],'#1c1220',2); k.garis([(55,50),(61,45),(69,44)],'#1c1220',2)
    k.rona(41,64,3.4,2,'#f08a78'); k.rona(67,64,4.4,2,'#e07868'); k.garis([(49,63),(48,65),(49,66)],'#b8685a'); k.garis([(66,61),(71,66)],'#b01c2c'); k.garis([(71,61),(67,66)],'#b01c2c')
    k.peta('''K...........K
KKKKKKKKKKKK.
.KwwwwwwwwK..
.KwKRRRRRwK..
..KRrrrrRK...
...KKKKKK....''',{'K':'#3c1018','w':'#ffffff','R':'#a8283a','r':'#f07a7a'},46,69)
    k.bentuk([(34,37),(44,40),(60,40),(78,36),(78,42),(60,46),(44,46),(34,43)],Rd,lambda x,y:.75-.012*(x-34)); k.peta('GGGGGG GggggG GgKKgG GggggG GGGGGG',{'G':'#8a5418','g':'#ffcf4a','K':'#8a5418'},46,40)
    kep=[(32,42),(30,30),(36,18),(50,11),(64,12),(76,20),(82,34),(80,44),(70,34),(56,28),(42,32)]
    k.bentuk(kep,Hr,lambda x,y:.42+.5*np.exp(-((np.hypot((x-56)*.8,y-44)-22)/2.4)**2)-.006*(x-50))
    for a,c,b,w in(((78,34),(84,50),(78,72),5),((72,28),(80,44),(74,58),5),((34,34),(28,48),(31,66),4),((66,24),(72,40),(67,52),6),((40,26),(32,38),(36,52),5),((60,22),(62,38),(57,50),6),((44,22),(40,36),(43,48),6),((52,20),(48,38),(52,60),5)): k.helai(a,c,b,w,Hr,ring=(.42,.09))
    # pedang
    k.bentuk([(-2,97),(114,75),(114,81),(-2,103)],BAJA,lambda x,y:np.where(y+x*.19>99.6,.3,.95),0,dz=.1); k.garis([(16,96),(20,92)],'#ffffff'); return k
def sayu():
    k=P(); Hr=ramp('1e0c34 3e1c68 6a34a8 a060e0 e4b4ff'); Pk=ramp('5a0c38 b01e60 f04488 ff86b4 ffd0e0'); M=ramp('150c28 2a1a4c 43306e 6a50a0 9a80d0'); S=ramp('8a3e50 c87078 eea890 fdd4bc fff0e2')
    for a,c,b,w in(((26,30),(4,26),(2,60),9),((28,34),(8,44),(12,86),8),((26,28),(8,12),(0,20),7),((84,28),(106,20),(110,56),9),((84,34),(104,44),(100,90),8),((86,28),(100,8),(111,14),7)): k.helai(a,c,b,w,Hr,ring=(.45,.12))
    k.bentuk([(46,74),(66,74),(70,92),(44,92)],M,.3); k.bentuk([(10,106),(10,106),(20,95),(42,88),(70,88),(92,95),(102,106),(102,106)],Hr,.45)
    k.bentuk([(32,92),(40,84),(56,87),(72,84),(80,92),(74,100),(56,103),(38,100)],Pk,lambda x,y:.95-.045*(y-84)); k.garis([(42,90),(56,94),(70,90)],'#b01e60'); k.garis([(46,97),(58,99),(68,96)],'#b01e60')
    F=[(34,34),(33,50),(35,61),(40,70),(48,78),(55,82),(58,82),(66,78),(74,70),(78,60),(79,34)]
    wajah(k,F,S,[[(28,28),(28,28),(28,46),(36,49),(46,45),(56,49),(66,45),(74,50),(76,64),(84,64),(84,64),(84,28),(84,28)]])
    k.rona(39,63,4,2,'#f0808e'); k.rona(71,63,4.6,2,'#f0808e')
    iris=('#3a0c80','#7a28d8','#c060ff','#ffb8ff')
    mata(k,'''...KKKKKK....
.KKKKKKKKKK..
KKKkkkkkkKKK.
.KW111pp11WK.
K.W1*1pp12W..
..W***pp22W..
..w1*2pp23w..
..w122pp33w..
..w2233334w..
...w234443...
...w33443w...
.....kkk.....''','''...KKKKKKKKK....
.KKKKKKKKKKKKK..
KKKkkkkkkkkKKKKK
.KWW111pp111WKK.
..WW1*11pp12WWK.
..Ww***1pp22wW..
..ww1*22pp23ww..
..ww1222pp33ww..
..ww22233334ww..
...ww2344443w...
....w334443ww...
......kkkk......''',iris,34,49,58,49)
    k.garis([(37,46),(41,45),(46,46)],'#4a1c60'); k.garis([(60,44),(66,41),(73,43)],'#4a1c60'); k.garis([(60,45),(66,42)],'#4a1c60')
    MKR=[(33,64),(33,64),(42,65),(51,68),(56,68),(66,66),(79,62),(79,62),(76,71),(67,79),(58,84),(54,84),(46,79),(38,71)]
    k.bentuk(MKR,M,lambda x,y:.78-.013*np.abs(x-46)-.012*(y-64)); k.garis([(51,68),(48,72),(50,75)],'#2a1a4c'); k.garis([(56,73),(64,74),(72,70)],'#2a1a4c'); k.garis([(52,79),(60,79)],'#2a1a4c')
    kep=[(31,46),(28,32),(34,17),(48,9),(64,9),(78,17),(84,32),(82,46),(74,34),(58,27),(42,32)]
    k.bentuk(kep,Hr,lambda x,y:.42+.55*np.exp(-((np.hypot((x-56)*.8,y-44)-24+.8*np.sin(x*1.3))/2.8)**2)-.005*(x-50))
    for a,c,b,w in(((80,32),(86,54),(80,84),4.5),((33,32),(26,54),(31,82),4),((74,26),(82,42),(75,56),5.5),((38,26),(32,40),(36,54),5),((66,20),(74,38),(66,50),6.5),((44,20),(38,36),(44,49),6),((58,18),(62,36),(57,52),6),((51,18),(48,34),(51,47),5)): k.helai(a,c,b,w,Hr,ring=(.5,.1))
    for s,x in((-1,28),(1,84)):
        k.bentuk([(x,27),(x+s*7,15),(x+s*15,16),(x+s*13,27),(x+s*3,31)],Pk,lambda q,y:.9-.04*(y-15)); k.bentuk([(x,30),(x+s*11,31),(x+s*14,40),(x+s*6,42)],Pk,.5); k.bentuk([(x-3,25),(x+3,25),(x+4,32),(x-3,33)],Pk,.8)
    for s in(1,-1):
        q=[(56-s*64,109),(56+s*36,79),(56+s*44,78),(56+s*38,83),(56-s*62,113)]; k.bentuk(q,BAJA,lambda x,y:np.where((y-81)*1.0+s*(x-56-s*36)*.3>.6,.35,.95),0,dz=.1)
    return k
def gao():
    k=P(); B=ramp('0c1c48 163a8c 2264d8 4e9cff b8e2ff'); Hr=ramp('140e1c 2a1c30 44304a 6a4c68 a0809a'); Rd=ramp('4c0c1c 98142a d82a34 ff6248 ffb088'); S=ramp('6a3a44 9c6a7c dba08c f6cbb0 ffe8d6')
    k.bentuk([(98,34),(101,34),(108,106),(103,106)],Rd,.5,0); k.bentuk([(99,2),(105,18),(103,30),(97,30),(93,18)],BAJA,lambda x,y:np.where(x>99,.4,.95),0,dz=.1); k.bentuk([(94,30),(106,30),(105,35),(95,35)],EMAS,.7,0)
    for i in range(4):
        y=36+i*9; w=i*3
        for s in(-1,1): X=lambda q:56+s*q; k.bentuk([(X(24),y),(X(34+w),y+3),(X(38+w),y+12),(X(24),y+13)],B,(.62 if s<0 else .36)+.12*(i%2),0); k.garis([(X(25),y+11),(X(37+w),y+10)],'#ffcf4a')
    for a,c,b,w in(((36,40),(28,64),(34,96),5),((76,40),(84,64),(76,98),5)): k.helai(a,c,b,w,Hr)
    k.bentuk([(46,72),(66,72),(68,90),(44,90)],S,.3); k.bentuk([(8,106),(8,106),(20,93),(44,87),(68,87),(92,93),(104,106),(104,106)],B,.55)
    for y in(95,101): k.garis([(18,y+3),(40,y),(72,y),(94,y+3)],'#ffcf4a')
    k.bentuk([(38,86),(46,81),(56,90),(66,81),(74,86),(60,101),(52,101)],Rd,lambda x,y:.8-.02*(x-40),0)
    F=[(35,36),(34,52),(36,62),(40,70),(47,78),(54,83),(57,83),(65,78),(73,69),(77,58),(78,36)]
    wajah(k,F,S,[[(28,28),(28,28),(28,52),(38,55),(48,52),(56,56),(64,53),(72,58),(70,70),(62,80),(58,86),(58,86),(86,86),(86,28),(86,28)]])
    iris=('#0a3a90','#1c7ae8','#5cc8ff','#d8f8ff')
    mata(k,'''KK.........
KKKKKK.....
.KKKKKKKKK.
.KW12pp1WKK
..W*2pp2WK.
..W*3pp3w..
..w233442..
...w3444...
....kkkk...''','''...........KKK
......KKKKKKK.
..KKKKKKKKKK..
KKKWW12pp11WK.
.KWW**2pp22WK.
..WW*33pp33w..
..ww2333442w..
...ww34444w...
.....kkkkk....''',iris,37,51,56,51)
    k.garis([(36,48),(41,49),(47,52)],'#1c1220',2); k.garis([(56,52),(62,49),(71,46)],'#1c1220',2)
    k.garis([(50,62),(48,66),(50,67)],'#9c6a7c'); k.garis([(48,74),(52,73),(58,74)],'#6a2a34'); k.garis([(51,76),(55,76)],'#dba08c'); k.rona(67,65,4,1.6,'#d88a80'); k.rona(41,65,3,1.4,'#f0a08a')
    for a,c,b,w in(((38,38),(32,50),(36,70),3.4),((75,38),(80,54),(75,76),3.6),((56,38),(60,46),(54,58),2.8),((48,38),(47,44),(50,52),2.4)): k.helai(a,c,b,w,Hr)
    k.garis([(36,64),(43,78),(54,86)],'#98142a',2); k.garis([(77,62),(70,77),(58,86)],'#98142a',2)
    D=[(30,40),(30,30),(36,18),(48,11),(64,11),(76,18),(82,30),(82,40),(56,33)]
    k.bentuk(D,B,lambda x,y:.62-.012*(x-42)-.006*(y-14)+.45*np.exp(-(((x-43)/3.4)**2+((y-20)/6)**2)))
    for q in([(50,12),(46,22),(45,34)],[(63,12),(68,22),(69,34)]): k.garis(q,'#163a8c')
    k.bentuk([(26,43),(26,43),(34,36),(56,32),(78,36),(86,43),(86,43),(84,48),(84,48),(56,40),(28,48),(28,48)],EMAS,lambda x,y:.8-.008*(x-30)-.04*np.maximum(0,y-41))
    k.bentuk([(28,34),(16,26),(13,33),(18,42),(28,43)],B,.75); k.bentuk([(84,34),(96,26),(99,33),(94,42),(84,43)],B,.45)
    k.helai((54,31),(18,26),(18,0),5,EMAS,p=.45,ring=(.45,.16),akar=.8); k.helai((58,31),(94,26),(94,0),5,EMAS,side=1,p=.45,ring=(.45,.16),akar=.8)
    k.bentuk([(50,24),(56,21),(62,24),(61,33),(56,37),(51,33)],EMAS,.75); k.bentuk([(54,26),(58,26),(58,31),(54,31)],B,.9,0); k.peta('ww w.',dict(w='#ffffff'),54,26); return k
def goro():
    k=P(); Hr=ramp('1a0e10 38201c 5c3626 8c5a38 c8966a'); S=ramp('4c2020 8c4630 c47a4c eaa870 ffd2a0'); G=ramp('0a3020 167044 2cb068 7ce8a0 c8ffd8'); A=ramp('1c1a28 3c3a50 66647e 9c9ab4 dcdcea')
    k.bentuk([(2,8),(38,2),(42,28),(6,35)],A,lambda x,y:.95-.032*(y-4+x*.16),0); k.bentuk([(34,1),(41,0),(45,29),(38,31)],EMAS,.7,0); k.bentuk([(0,9),(5,8),(9,35),(3,36)],EMAS,.6,0); k.bentuk([(20,32),(26,31),(34,106),(27,106)],Hr,.75,0)
    for a,c,b in(((50,14),(42,6),(38,0)),((54,13),(50,4),(52,0)),((58,13),(62,4),(66,0)),((62,14),(70,8),(78,3))): k.helai(a,c,b,5,Hr)
    k.bentuk([(-4,106),(-4,106),(4,90),(26,80),(86,80),(108,90),(116,106),(116,106)],S,lambda x,y:.75-.006*np.maximum(0,x-40)-.01*(y-80))
    for x,y,s in((8,88,-1),(22,82,-1),(104,88,1),(90,82,1)): k.helai((x,y+4),(x+s,y-6),(x+s*4,y-17),4.5,BAJA,p=.9)
    k.bentuk([(-3,106),(0,92),(14,85),(28,86),(24,106)],A,.6); k.bentuk([(115,106),(112,92),(98,85),(84,86),(88,106)],A,.42)
    F=[(31,30),(29,46),(30,60),(34,74),(44,86),(56,90),(68,86),(78,74),(82,60),(83,46),(81,30)]
    wajah(k,F,S,[[(70,20),(70,20),(66,40),(74,52),(72,66),(80,76),(94,76),(94,20)]])
    k.bentuk([(81,48),(86,44),(89,49),(87,58),(82,60)],S,.5); k.peta('.gg. g..g g..G .GG.',dict(g='#ffcf4a',G='#a8621c'),85,59)
    iris=('#7a2c08','#d8701a','#ffb42c','#fff0a0')
    mata(k,'''KKKK........
.KKKKKKKK...
..KKKKKKKKK.
..Kww2p2wKKK
..Kw*2pp3wK.
...ww3p4ww..
....wwwww...
....kkkkk...''','''..........KKKK
....KKKKKKKKK.
.KKKKKKKKKKK..
KKKwwWWWWwwK..
.KwwWwwWWwwK..
..wwWWWWWww...
...wwwwwww....
....kkkkk.....''',iris,35,48,58,48)
    k.helai((49,51),(42,43),(32,43),3.6,Hr,p=.35); k.helai((57,51),(66,41),(79,42),4,Hr,p=.35); k.garis([(52,46),(53,50)],'#8c4630'); k.garis([(56,45),(55,49)],'#8c4630'); k.garis([(40,37),(50,35),(62,37)],'#c47a4c'); k.garis([(44,33),(54,31),(64,33)],'#c47a4c')
    k.garis([(63,34),(65,46),(66,56),(69,64)],'#8c1c24',3); k.garis([(63,34),(65,46),(66,56),(69,64)],'#ff9a86')
    k.bentuk([(50,52),(46,60),(47,64),(54,66),(60,64),(60,59),(56,52)],S,lambda x,y:.85-.03*(x-46),ink=False); k.garis([(49,55),(46,61),(48,64)],'#8c4630'); k.garis([(52,65),(56,65)],'#8c4630'); k.garis([(60,60),(59,64)],'#8c4630'); k.rona(38,62,4,2,'#d86a48'); k.rona(73,62,4,2,'#b85238')
    J=[(29,52),(29,52),(34,62),(44,66),(56,67),(70,66),(80,60),(84,50),(84,50),(86,72),(78,88),(56,98),(36,88),(28,72)]
    k.bentuk(J,Hr,lambda x,y:.5+.2*np.sin(x*.9+y*.25)-.006*(x-50))
    for a,c,b,w in(((32,70),(24,82),(22,94),5),((38,78),(34,90),(34,102),6),((48,82),(46,94),(47,103),6),((58,84),(60,94),(60,103),6),((68,80),(74,92),(74,102),6),((78,72),(86,82),(90,94),5)): k.helai(a,c,b,w,Hr,ring=(.35,.13))
    m=k.bentuk([(39,69),(39,69),(56,71),(73,69),(73,69),(71,79),(62,86),(50,86),(41,79)],ramp('1c060c 5c1020 8c1c30 c83c50 f07880'),lambda x,y:.15+.03*np.maximum(0,y-74)*2)
    k.peta('''wwwwwwwwwwwwwwwwwwwwwwwwwwwwwww
wwwwWwwwwWwwwwWwwwwWwwwwWwwwwww
.wwWwwwwWwwwwWwwwwWwwwwWwwwww..
..ww.....................ww....
...w.....................w.....''',dict(w='#fff6e4',W='#c8a890'),41,71)
    k.helai((55,66),(44,65),(32,76),4.5,Hr,p=.5); k.helai((56,66),(68,65),(81,75),4.5,Hr,side=1,p=.5)
    k.bentuk([(29,54),(28,34),(36,19),(50,12),(64,12),(78,19),(86,34),(85,54),(80,42),(74,33),(62,30),(56,34),(50,29),(38,32),(32,42)],Hr,lambda x,y:.42+.5*np.exp(-((np.hypot((x-56)*.8,y-44)-24)/2.6)**2)+.1*np.sin(x*1.1)); k.bentuk([(49,14),(51,9),(62,9),(64,14),(56,16)],G,.7); return k
SEMUA=dict(ren=ren,sayu=sayu,gao=gao,goro=goro)
if __name__=='__main__':
    o=Image.new('RGB',(W*8,H*8)); BG=('#c8602c','#8c7ad8','#3c88c8','#b08444')
    for i,(n,f) in enumerate(SEMUA.items()):
        im=Image.fromarray(f().a); im.save(f'{sys.argv[1]}/potret-{n}.png',optimize=True); b=Image.new('RGB',(W,H),BG[i]); b.paste(im,(0,0),im); o.paste(b.resize((W*4,H*4),0),(W*4*(i%2),H*4*(i//2)))
    o.save(sys.argv[1]+'/pratinjau2.png')
