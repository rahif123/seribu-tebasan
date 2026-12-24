"""Perlengkapan bersama (helm, zirah, senjata, jubah) dan semua karakter tahap 2."""
from tubuh import *
Z=V(0,0,1); H=only(HD); BLK='#191a24'; GOLD='#d8a840'; STEEL='#cfd6e2'
nw=lambda q:{CH:1-sst(1.6,1.72,q[1]),HD:sst(1.6,1.72,q[1])}
def tint(c,k): return '#%02x%02x%02x'%tuple(min(255,round(v*255*k)) for v in hx(c))
def SEW(s): return (J[3],J[4],J[5]) if s<0 else (J[6],J[7],J[8])
def LEG(s): return (J[9],J[10]) if s<0 else (J[11],J[14])
def torso(m,col,n=14,b=1,belly=0,sub=0):
    ys=[(.90,.150,.112,0),(1.0,.158,.118,0),(1.12,.138,.102,.004),(1.25,.156,.112,.008),(1.38,.182,.124,.010),(1.48,.188,.116,.002),(1.55,.150,.092,-.006),(1.595,.080,.068,-.004),(1.625,.060,.060,0)]
    return m.loft([V(0,y,z+belly*.5*math.exp(-((y-1.13)/.13)**2)) for y,_,_,z in ys],[(a*b+belly*.5*math.exp(-((y-1.13)/.13)**2),c*b+belly*math.exp(-((y-1.13)/.13)**2)*.7) for y,a,c,_ in ys],col,spine,n=n,pw=2.3,sub=sub)
def neck(m,col,n=8,k=1): m.loft([V(0,1.55,-.005),V(0,1.65,0),V(0,1.75,.005)],[.062*k,.054*k,.055*k],col,nw,n=n,cap=0,closed=False)
def slits(m,tr,col='#f7f3ea',gl=0,pup='#120d14'):
    for s in(-1,1):
        c=.062*s; Y=HC[1]-.01; m.decal(tr,[(c-.036*s,Y-.008),(c+.030*s,Y+.018),(c+.038*s,Y+.004),(c,Y-.018)],.005,col,H); m.parts[-1]['gl']=gl
        if pup: m.decal(tr,ell(c-.002*s,Y-.001,.010,.012,6),.007,pup,H)
def menpo(m,col,teeth=None,n=8,cloth=0):
    def f(u,v):
        a=(u-.5)*(2.9 if cloth else 2.5); y=lerp(-.035 if cloth else -.045,-.178,v); k=1-.36*v**1.4; return HC+V(sin(a)*.166*k,y,cos(a)*(.172-.012*v)+.012*sin(v*PI)+.006*v)
    m.sheet(f,n,3,col,H,solid=.014,ang=60); t=m.surf([len(m.parts)-1])
    if teeth: m.decal(t,[(-.05,HC[1]-.088),(.05,HC[1]-.088),(.042,HC[1]-.122),(-.042,HC[1]-.122)],.004,'#2a0a0c',H); [m.decal(t,[(x-.009,HC[1]-.090),(x+.009,HC[1]-.090),(x,HC[1]-.112)],.007,teeth,H) for x in(-.036,-.018,0,.018,.036)]
    return t
def jingasa(m,c,trim,n=14,k=1,h=1,straw=0):
    y0=HC[1]+.055; m.loft([V(0,y0-.028,0),V(0,y0,0),V(0,y0+.055*h,0),V(0,y0+.12*h,0),V(0,y0+.175*h,0),V(0,y0+.205*h,0)],[.335*k,.345*k,.245*k,.135*k,.05*k,.012],lambda q:trim if q[1]<y0-.006 else c,H,n=n,mod=lambda t,u:1+(.02 if straw else .012)*cos(u*n/2),ang=28)
    m.loft([V(0,y0+.185*h,0),V(0,y0+.235*h,0)],[.028,.014],trim,H,n=6)
def kabuto(m,c,trim,n=14,rows=3,crest=None,cc='#f0b838',k=1,gl=0):
    m.ball(HC+V(0,.02,-.008),(.190*k,.205*k,.198*k),c,H,nu=n,nv=8,fn=lambda q:V(q[0],max(q[1],.12),q[2])*(1+.02*abs(cos(math.atan2(q[0],q[2])*n/4))),ang=50)
    m.loft([HC+V(0,.21*k,-.01),HC+V(0,.245*k,-.01)],[.034,.018],trim,H,n=8)
    m.sheet(lambda u,v:HC+V(sin((u-.5)*2.4)*(.196+.05*v)*k,.055-.022*v+.018*cos((u-.5)*2.4),cos((u-.5)*2.4)*(.200+.075*v)*k),8,1,trim,H,solid=.014)
    for r in range(rows):
        def f(u,v,r=r):
            a=1.05+u*(2*PI-2.1); q=(.196+.036*(r+v))*k; return HC+V(sin(a)*q,.06-.052*(r+v)*k,cos(a)*q-.008)
        m.sheet(f,10,1,c if r%2==0 else tint(c,.75),H,solid=.013)
        m.sheet(lambda u,v,f=f:f(u,.82+.2*v)+V(0,-.001,0),10,1,trim,H,solid=.019)
    B=HC+V(0,.09,.195*k)
    if crest=='sabit':
        for s in(-1,1): m.lock([B,B+V(.16*s,.0,.03),B+V(.27*s,.13,.02),B+V(.22*s,.36,-.01)],.040,.014,cc,H,Z,seg=8,n=6,gl=gl)
        m.loft([B+V(0,-.01,.01),B+V(0,.02,.03)],[.035,.028],cc,H,n=8,side=V(1,0,0))
    if crest=='tanduk':
        for s in(-1,1): m.lock([HC+V(.13*s,.12,.10),HC+V(.30*s,.13,.13),HC+V(.33*s,.30,.12),HC+V(.25*s,.46,.08)],.046,.040,cc,H,Z,seg=8,n=7,gl=gl)
    if crest=='kipas':
        for i in range(5): a=(i-2)*.42; m.lock([B,B+V(sin(a)*.13,cos(a)*.13,.02),B+V(sin(a)*.25,cos(a)*.25,-.01)],.026,.010,cc,H,V(cos(a),-sin(a),0),seg=4,n=5)
def cuirass(m,c,lace,b=1,n=14,rows=4,emb=GOLD):
    for i in range(rows):
        y=1.12+i*.098; a=[.170,.186,.206,.206][i]*b; d=[.134,.146,.156,.148][i]*b; m.loft([V(0,y,.004),V(0,y+.012,.004),V(0,y+.10,.004)],[(a*1.05,d*1.06),(a*1.05,d*1.06),(a*.985,d*.97)],lambda q,y=y:lace if q[1]<y+.012 else c,spine,n=n,pw=2.5,ang=30)
    t=m.surf([len(m.parts)-1])
    if emb: m.decal(t,ell(0,1.46,.040,.040,12),.004,emb,only(CH))
    for s in(-1,1): m.loft([V(.105*s*b,1.50,.118*b),V(.12*s*b,1.585,.03),V(.105*s*b,1.51,-.12*b)],[(.026,.012)]*3,BLK,only(CH),n=5)
def belt(m,c,knot,b=1,n=14): m.loft([V(0,1.035,0),V(0,1.115,.002)],[(.180*b,.142*b),(.168*b,.132*b)],c,spine,n=n,pw=2.3); m.box(V(0,1.075,.147*b),(.075,.05,.035),knot,only(PEL),bev=.3)
def tasset(m,c,lace,n=7,rows=2,b=1,k=1):
    for i in range(n):
        a=i/n*2*PI+PI/n; B=THR if sin(a)<0 else THL; o=V(sin(a),0,cos(a)); t=V(cos(a),0,-sin(a)); bw=lambda q,B=B,a=a:{PEL:1-sst(1.0,.78,q[1])*.62,(B if cos(a)>-.6 else TAIL):sst(1.0,.78,q[1])*.62}
        for r in range(rows): m.sheet(lambda u,v,o=o,t=t,r=r:V(o[0]*(.175+.030*(r+v))*b,1.05-.135*k*r-.145*k*v,o[2]*(.140+.034*(r+v))*b)+t*(u-.5)*(.125+.03*(r+v))*b*7/n,2,1,lambda q,r=r:lace if q[1]<(1.05-.135*k*r-.125*k) else c,bw,solid=.014)
def arms(m,sl,brace,hand,b=1,lace=None,n=8,bare=None,puff=1,glove=1):
    for s in(-1,1):
        S,E,W=SEW(s); d=nrm(E-S); f=nrm(W-E); A=arm(s,1)
        m.loft([S-d*.04-V(.03*s,0,0),S+d*.05,S+d*.14,S+d*.26,E,E+f*.07],[.076*b*puff,.082*b*puff,.080*b*puff,.070*b*puff,.066*b*puff,.058*b],bare or sl,A,n=n,side=Z)
        m.loft([E+f*.03,E+f*.12,E+f*.22,W],[.056*b,.062*b,.050*b,.037*b],brace,A,n=n,side=Z)
        if lace: m.loft([E+f*.24,E+f*.275],[.054*b,.052*b],lace,A,n=n,side=Z); m.loft([E+f*.08,E+f*.11],[.066*b,.067*b],lace,A,n=n,side=Z)
        if n>8: fist(m,s,hand,k=1.0*b**.6)
        else: m.box(W+f*.022,(.074*b,.092*b,.09*b),hand,only(HR if s<0 else HL),ax=(nrm(np.cross(Z,f)),f,Z),bev=.3)
def legs(m,c,guard,sock,sole,b=1,n=9,baggy=1,strap=None):
    for s in(-1,1):
        K,A=LEG(s); x=A[0]; L=leg(s,1)
        m.loft([V(.066*s,1.0,0),V(.095*s,.86,0),V(K[0],.60,K[2]*.8),V(K[0],.46,K[2]*.8),V(x,.36,.01)],[(.092*b,.105*b),(.108*b,.115*b),(.100*b*baggy,.104*b*baggy),(.088*b*baggy,.090*b*baggy),(.058*b,.060*b)],c,L,n=n)
        m.loft([V(x,.42,.012),V(x,.26,.0),V(x,.09,0)],[(.062*b,.064*b),(.062*b,.066*b),(.046*b,.05*b)],sock,L,n=n)
        if guard: m.sheet(lambda u,v:V(x+sin((u-.5)*2)*.072*b,.43-.29*v,cos((u-.5)*2)*(.084-.012*v)*b+.004),4,2,guard,L,solid=.014)
        foot(m,s,sock,sole,n=max(6,n-2),strap=strap)
def spear(m,c,z0,z1,pole,tip=STEEL,gl=0,glaive=0,ring=GOLD):
    h=only(HR); m.loft([c+Z*z0,c+Z*(z1-.30)],[.018,.018],pole,h,n=6); m.loft([c+Z*(z1-.34),c+Z*(z1-.27)],[.030,.026],ring,h,n=6)
    if glaive: m.loft([c+Z*(z1-.28)+V(0,.0,0),c+Z*(z1-.12)+V(0,.01,0),c+Z*(z1+.05)+V(0,.05,0),c+Z*(z1+.17)+V(0,.12,0)],[(.010,.035),(.010,.052),(.008,.045),(.001,.004)],tip,h,n=4,ang=20,gl=gl)
    else: m.loft([c+Z*(z1-.28),c+Z*(z1-.20),c+Z*z1],[(.014,.016),(.012,.045),(.001,.002)],tip,h,n=4,ang=20,gl=gl)
def club(m,c,z0,z1,r,col,stud,gl=0,n=9):
    h=only(HR); m.loft([c+Z*z0,c+Z*.12],[.026,.028],'#3a2415',h,n=7); m.loft([c+Z*.12,c+Z*.2,c+Z*(z1*.7),c+Z*(z1-.04),c+Z*z1],[r*.45,r*.55,r*.95,r,r*.7],col,h,n=n,ang=35)
    for i in range(4):
        for j in range(5):
            a=j/5*2*PI+i*.6; q=r*(.62+.1*i); o=V(sin(a),cos(a),0); p=c+Z*(z1*(.38+.17*i)); m.loft([p+o*q*.9,p+o*(q+r*.42)],[r*.20,.002],stud,h,n=5,side=Z,gl=gl)
def sword(m,Hb,c,L,col=STEEL,w=.03,gl=0,curve=.10,wrap='#1a1622',gold=GOLD,z1=.085,z0=-.2,teeth=0):
    h=only(Hb); katana(m,Hb,c,z0=z0,z1=z1,wrap=wrap,gold=gold); n=8; pts=[c+V(0,curve*(i/n)**2,z1+(L-z1)*i/n) for i in range(n+1)]
    m.loft(pts,[(max(.001,.25*w*(1 if i<n else .02)),w*(1+.35*i/n if i<n-1 else .95 if i<n else .03)) for i in range(n+1)],col,h,n=4,side=V(1,0,0),ang=20,gl=gl)
    if teeth:
        for i in range(1,7): p=pts[i]; m.loft([p+V(0,w*.8,0),p+V(0,w*2.0,-.05)],[(.012,.04),(.001,.002)],teeth,h,n=4,side=V(1,0,0))
def coat(m,col,hem,trim,ln=.58,w=1,op=.62,nu=20,nv=12,torn=0,body=None,wave=.05):
    prof=[(1.605,.098,.085,op),(1.56,.165,.118,op),(1.47,.214,.145,op-.02),(1.34,.206,.152,op-.02),(1.18,.186,.150,op),(1.04,.200,.165,op+.04)]
    for i in range(1,5): t=i/4; prof.append((lerp(1.04,ln,t),lerp(.200,.300,t),lerp(.165,.285,t),op+.04+.2*t))
    prof=[(y,a*w,b*w,g) for y,a,b,g in prof]
    def f(u,v):
        t=v*(len(prof)-1); i=min(len(prof)-2,int(t)); k=t-i; y,a,b,g=[lerp(prof[i][j],prof[i+1][j],k) for j in range(4)]; an=lerp(g,2*PI-g,u)
        fl=1+wave*sin(an*7)*sst(1.0,.6,y); 
        if torn and v>.99: y+=torn*(.5+.5*sin(an*11))*(.4+.6*abs(sin(an*3.1)))
        return V(sin(an)*a*fl,y,cos(an)*b*fl-.004)
    def hw(q):
        t=1-sst(.80,1.04,q[1]); w=spine(q); lf=sst(-.02,.10,q[2])*t; sd=THR if q[0]<0 else THL; return {PEL:w[PEL]*(1-t),CH:w[CH]*(1-t),TAIL:t-lf*.75,sd:lf*.75}
    m.sheet(f,nu,nv,lambda q:hem if q[1]<ln+.075 else col,hw,solid=.016,ang=60); idx=len(m.parts)-1
    if trim:
        for s in(-1,1): m.loft([V(.05*s,1.635,-.052)]+[V(sin(g)*a*s,y,cos(g)*b+.004) for y,a,b,g in prof],[(.022,.013)]*(len(prof)+1),trim,hw,n=6,side=V(1,0,0))
    return idx
def sleeves(m,c,edge,b=1,wide=1,n=12):
    for s in(-1,1):
        S,E,W=SEW(s); d=nrm(E-S); f=nrm(W-E); A=arm(s,1)
        m.loft([S-d*.05-V(.035*s,0,0),S+d*.02,S+d*.12,S+d*.24,E,E+f*.09,E+f*.17],[(q*b,q*b) for q in(.084,.091,.088,.094*wide**.4,.108*wide**.7,.126*wide,.136*wide)],lambda q,W=W:edge if np.linalg.norm(q-W)<.245 else c,A,n=n,side=Z,mod=lambda t,u:1+.035*sin(u*6)*t)
def emblem(m,idx,col,r=.062,y=1.38):
    p=m.parts[idx]; m.decal(BVHTree.FromPolygons([Vector((x,q,-z)) for x,q,z in p['P']],p['F']),ell(0,y,r,r,18),.004,col,spine); p=m.parts[-1]; p['P'][:,2]*=-1; p['F']=[q[::-1] for q in p['F']]
def scalp(m,c,k=1.09,n=20):
    m.ball(HC,HR3,c,H,nu=n,nv=12 if n>14 else 8,fn=lambda q:V(q[0]*k,q[1]*(k+.01)+.01,q[2]*k-.012) if q[1]>-.05-.75*max(0,-q[2]) and not(q[2]>.45 and q[1]<.42) else V(q[0]*.80,q[1]*.8,min(q[2],.45)*.80))
def mane(m,c,c2,n=9,L=.35,w=.05,up=.05,back=.22,wt=H,rows=2,spread=2.6):
    """Surai menjuntai dari kepala ke punggung."""
    for r in range(rows):
        for i in range(n):
            a=(i/(n-1)-.5)*spread; o=V(sin(a),0,-cos(a)); l=L*(1-.12*r)*(1-.12*(i%2)); m.lock([HC+o*.13+V(0,.15-.05*r,0),HC+o*(back+.03*r)+V(0,.12+up,0),HC+o*(back+.04)+V(0,-.10,0),HC+o*(back+.07)+V(0,.1-l*1.4,0)],w,.022,c if (i+r)%2 else c2,wt,V(cos(a),0,sin(a)),seg=5)
def rope(m,pts,r,c,wt,n=6,**k): m.loft(pts,[r]*len(pts),c,wt,n=n,**k)

# ======================= karakter pemain =======================
def sayu():
    m=Model('ganda'); SK='#f7d3b4'; HA='#2a1838'; H2='#4b2a63'; VI='#6d3fa3'; DV='#3a2160'; PK='#ff4f9a'; WH='#efe6f5'; DK='#1d1530'; b=.86
    tr=head(m,SK,24,16); eyes(m,tr,'#a33fe0',HA,mean=.6,w=.036,h=.037); menpo(m,DV,n=12,cloth=1); t=m.surf([len(m.parts)-1]); m.decal(t,[(-.012,HC[1]-.075),(.012,HC[1]-.075),(0,HC[1]-.125)],.004,PK,H); neck(m,DV,10,.9)
    scalp(m,HA)
    for i,(x,l,tw) in enumerate([(-.125,.19,-.03),(-.085,.13,-.02),(-.045,.125,.0),(-.005,.135,.01),(.04,.12,.015),(.085,.13,.02),(.125,.19,.03)]):
        a=x/.158; zf=.165*math.sqrt(max(.05,1-a*a*.9)); m.lock([HC+V(x*.4,.18,zf*.5),HC+V(x*1.0,.17,zf*1.35),HC+V(x*1.12,.05,zf*1.22),HC+V(x*1.05+tw,.175-l*1.15,zf*1.08)],.036,.016,HA if i%3 else H2,H,V(1,0,0),seg=5)
    for s in(-1,1):
        m.lock([HC+V(.12*s,.12,.07),HC+V(.20*s,.05,.09),HC+V(.175*s,-.12,.08),HC+V(.15*s,-.24,.07)],.026,.014,H2,H,Z,seg=6)
        T=HC+V(.155*s,.115,-.07); PW=lambda q,T=T:{HD:1-sst(0,.14,np.linalg.norm(q-T)),PONY:sst(0,.14,np.linalg.norm(q-T))}
        m.ball(T,(.045,.045,.045),PK,H,nu=8,nv=6); 
        for o in(-1,1): m.lock([T,T+V(.05*s,.07*o+.03,.05*o),T+V(.10*s,.09*o,.09*o)],.035,.012,PK,H,V(0,1,0),seg=4)
        for i in range(6):
            a=i/6*2*PI; q=V(cos(a)*.035,sin(a)*.03,sin(a)*.035); m.lock([T+q*.5,T+V(.14*s,.08,-.05)+q*1.3,T+V(.23*s,-.16,-.09)+q*1.6,T+V(.20*s,-.42,-.10)+q,T+V(.17*s+q[0],-.66+.05*(i%3),-.12)],.040,.028,HA if i%2 else H2,PW,Z,seg=8)
    torso(m,DK,20,b); 
    m.loft([V(0,1.17,.004),V(0,1.28,.012),V(0,1.40,.014),V(0,1.50,.004),V(0,1.57,-.004)],[(.140,.104),(.152,.122),(.172,.134),(.176,.116),(.105,.085)],VI,spine,n=20,pw=2.3)
    tb=m.surf([len(m.parts)-1])
    for s in(-1,1):
        P=[]
        for x,y in((-.03,1.20),(.01,1.30),(.045,1.42),(.075,1.53)): h=tb.ray_cast(Vector((s*x,y,1)),Vector((0,0,-1)))[0]; P.append(V(s*x,y,(h.z if h else .1)+.006))
        m.loft(P+[V(.07*s,1.60,-.04)],[(.018,.008)]*5,PK if s>0 else WH,spine,n=6,side=V(1,.3,0))
    m.loft([V(0,1.03,0),V(0,1.07,0),V(0,1.16,.002),V(0,1.18,.002)],[(.138,.105),(.150,.116),(.142,.110),(.128,.096)],PK,spine,n=18,pw=2.3); rope(m,[V(sin(a)*.153,1.11,cos(a)*.119) for a in np.linspace(0,2*PI,19)],.010,GOLD,spine)
    for s in(-1,1): # simpul besar di punggung
        m.lock([V(0,1.12,-.12),V(.12*s,1.24,-.17),V(.24*s,1.14,-.17),V(.05*s,1.10,-.13)],.055,.02,PK,spine,V(0,1,0),seg=6); m.lock([V(.01*s,1.10,-.13),V(.05*s,.98,-.20),V(.09*s,.62,-.24)],.04,.009,PK,lambda q:{PEL:1-sst(1.08,.9,q[1]),TAIL:sst(1.08,.9,q[1])},V(1,0,0),seg=6)
    for i in range(9): # rok lempeng pendek di atas celana
        a=i/9*2*PI+PI/9; B=THR if sin(a)<0 else THL; o=V(sin(a),0,cos(a)); t=V(cos(a),0,-sin(a)); m.sheet(lambda u,v:V(o[0]*(.142+.075*v),1.05-.24*v,o[2]*(.112+.080*v))+t*(u-.5)*(.108+.055*v),2,3,lambda q:PK if q[1]<.845 else VI,lambda q,B=B,a=a:{PEL:1-sst(1.02,.80,q[1])*.65,(B if cos(a)>-.5 else TAIL):sst(1.02,.80,q[1])*.65},solid=.012)
    arms(m,DK,DV,SK,b,lace=PK,n=11,puff=.86); legs(m,DK,VI,DV,'#241a33',.84,n=12,baggy=.86,strap=PK)
    for s in(-1,1):
        plates(m,s,[VI,DV],PK,rows=2,w=.085,h=.062,k=.9); K,A=LEG(s); m.ball(V(K[0],K[1]+.0,K[2]+.075),(.05,.055,.03),PK,leg(s),nu=8,nv=6); katana(m,HR if s<0 else HL,J[5] if s<0 else J[8],z0=-.17,z1=.08,wrap=PK)
    m.bake(); return m

def gao():
    m=Model('gao'); SK='#eec09a'; BL='#2157b8'; DB='#16397c'; NV='#141c38'; WH='#e9e7e2'; RD='#c8202a'
    tr=head(m,SK,22,15); eyes(m,tr,'#2b6fe0','#2a1c18',mean=1.1); mouth(m,tr,w=.03); neck(m,NV,10)
    for s in(-1,1): m.lock([HC+V(.13*s,.06,.09),HC+V(.175*s,-.02,.09),HC+V(.165*s,-.13,.08),HC+V(.14*s,-.20,.09)],.026,.014,'#2a1c18',H,Z,seg=5)
    kabuto(m,BL,GOLD,18,4,'sabit',k=1.03); 
    for s in(-1,1): m.loft([HC+V(.165*s,.03,.03),HC+V(.15*s,-.10,.07),HC+V(0,-.195,.11)],[.009]*3,RD,H,n=5); m.sheet(lambda u,v:HC+V((.20+.05*u)*s,.055+.055*v,.10-.07*u),2,2,BL,H,solid=.014)
    torso(m,NV,16,1.02); cuirass(m,BL,WH,1.04,18); belt(m,RD,GOLD,1.02,18); tasset(m,BL,WH,9,3,1.04,.92)
    i=coat(m,WH,BL,BL,.50,1.12,1.05,24,12); emblem(m,i,BL,.075)
    arms(m,NV,DB,SK,1.05,lace=GOLD,n=11); legs(m,NV,BL,WH,'#4b3320',1.05,n=12,strap=RD)
    for s in(-1,1): plates(m,s,[BL,DB],GOLD,rows=5,w=.145,h=.072,k=1.12)
    m.bake(); return m

def goro():
    m=Model('palu'); SK='#d79a6c'; HA='#1e1612'; H2='#3a2a20'; OR='#b5521c'; DO='#6e2c10'; FU='#6b5138'; F2='#8a6c4c'; IR='#474a58'; GR='#3da562'; b=1.30
    tr=head(m,SK,22,15); eyes(m,tr,'#c07a28',HA,mean=1.2,w=.031,h=.026); neck(m,SK,10,1.45); scalp(m,HA,1.06)
    T=HC+V(0,.20,-.05); m.loft([T+V(0,-.03,0),T+V(0,.03,-.01)],[.04,.036],GR,H,n=8)
    for i in range(6): a=i/6*2*PI; m.lock([T,T+V(sin(a)*.05,.12,cos(a)*.05-.02),T+V(sin(a)*.12,.13,cos(a)*.12-.05)],.04,.026,HA if i%2 else H2,H,V(cos(a),0,-sin(a)),seg=5)
    for i in range(11): # janggut
        a=(i/10-.5)*2.7; k=1-abs(i-5)/6.5; o=V(sin(a),0,cos(a)); m.lock([HC+V(o[0]*.135,-.045-.05*k,o[2]*.140+.015),HC+V(o[0]*.165,-.12-.03*k,o[2]*.175+.02),HC+V(o[0]*.12,-.19-.10*k,o[2]*.155+.03)],.036,.024,HA if i%2 else H2,H,V(cos(a),0,-sin(a)),seg=5)
    for s in(-1,1): m.lock([HC+V(.012*s,-.080,.172),HC+V(.055*s,-.078,.180),HC+V(.10*s,-.125,.150)],.018,.014,HA,H,V(0,1,0),seg=4)
    m.decal(tr,[(.03,HC[1]+.10),(.045,HC[1]+.10),(.085,HC[1]-.05),(.075,HC[1]-.055)],.008,'#a8553c',H)
    torso(m,SK,20,1.16,belly=.035); m.loft([V(0,1.02,.01),V(0,1.06,.012),V(0,1.17,.02),V(0,1.20,.018)],[(.195,.165),(.212,.182),(.208,.180),(.188,.160)],DO,spine,n=18,pw=2.3)
    m.box(V(0,1.11,.200),(.13,.11,.04),GOLD,spine,bev=.3); rope(m,[V(sin(a)*.217,1.08,cos(a)*.186+.012) for a in np.linspace(0,2*PI,19)],.020,GR,spine)
    m.sheet(lambda u,v:V(lerp(.17,-.19,v)+(u-.5)*.09,lerp(1.56,1.16,v)+(u-.5)*.09,.168+.028*sin(v*PI)),1,8,DO,spine,solid=.02) # tali dada
    for i in range(15): # kerah bulu
        a=i/15*2*PI; o=V(sin(a),0,cos(a)); m.lock([V(o[0]*.09,1.61,o[2]*.08-.01),V(o[0]*.20,1.66,o[2]*.165-.01),V(o[0]*.285,1.52-.03*(i%2),o[2]*.215)],.062,.035,FU if i%2 else F2,lambda q:{CH:1},V(cos(a),0,-sin(a)),seg=5)
    tasset(m,OR,GOLD,7,2,1.28,1.1); arms(m,SK,DO,SK,b,lace=GOLD,n=11,bare=SK,puff=1.05); legs(m,'#3a2418',IR,FU,'#2a1a10',1.25,n=11,baggy=1.12)
    for s in(-1,1):
        U=UAR if s<0 else UAL; S,E,W=SEW(s); d=nrm(E-S); w=lambda q,U=U:{U:.7,CH:.3}; c=S+V(.015*s,.035,0); m.ball(c,(.150,.125,.150),IR,w,nu=14,nv=8,fn=lambda q:V(q[0],max(q[1],-.15),q[2])); m.loft([c+V(0,-.03,0),c+V(0,.0,0)],[(.160,.160)]*2,GOLD,w,n=16)
        for x,z in((0,0),(.07*s,.07),(.07*s,-.07)): p=c+V(x,.10-.35*abs(z),z); o=nrm(V(.35*s+x*3,1,z*4)); m.loft([p,p+o*.06,p+o*.17],[.040,.030,.002],'#cfc3a6',w,n=7,side=Z)
        K,A=LEG(s); m.ball(V(K[0],K[1],K[2]+.10),(.075,.08,.045),IR,leg(s),nu=10,nv=6); m.loft([V(K[0],K[1],K[2]+.12),V(K[0],K[1]+.02,K[2]+.20)],[.026,.002],'#cfc3a6',leg(s),n=6,side=V(1,0,0))
    m.bake(); return m

# ======================= musuh =======================
def base(name,sk,mask,nu=12,nv=9,gl=None):
    m=Model(name); tr=head(m,sk,nu,nv,ears=0); slits(m,tr,gl or '#f7f3ea',1 if gl else 0,None if gl else '#120d14')
    if mask: menpo(m,mask[0],mask[1] if len(mask)>1 else None)
    return m
def e_tombak():
    A='#8a5a34'; C='#5a4470'; L='#e0a83a'; m=base('tombak','#d9a67c',('#3b2a22',)); neck(m,C); jingasa(m,'#d99a2b','#8c2a1e'); torso(m,C,10); cuirass(m,A,L,1,12,4,None); belt(m,'#8c2a1e',L); tasset(m,A,L,6,2); arms(m,C,A,'#d9a67c',lace=L); legs(m,C,A,'#c9bfa6','#7a5a34')
    for s in(-1,1): plates(m,s,['#d99a2b','#b57c1f'],'#8c2a1e',rows=2,w=.10,h=.09)
    spear(m,J[5],-.6,1.55,'#7a3b22'); m.bake(); return m
def e_pemanah():
    G='#3f8a46'; D='#28502f'; T='#a37a4a'; m=base('pemanah','#e0b088',(D,)); neck(m,D); jingasa(m,'#7fae4e','#5b4325',k=.9,h=1.25,straw=1); torso(m,G,10); 
    m.loft([V(0,1.12,.004),V(0,1.32,.01),V(0,1.52,.0)],[(.165,.13),(.188,.14),(.18,.125)],T,spine,n=12,pw=2.4); belt(m,D,GOLD); tasset(m,D,'#7fae4e',6,1,1,1.6); arms(m,G,T,'#e0b088',lace=D); legs(m,D,None,'#c9bfa6','#7a5a34'); plates(m,1,[T],D,rows=2,w=.09,h=.08)
    c=lambda q:{CH:1}; p=V(.10,1.50,-.20); d=nrm(V(-.35,-1,-.05)); m.loft([p,p+d*.42],[.062,.05],'#6b3a20',c,n=8); m.loft([p-d*.005,p+d*.03],[.068,.068],GOLD,c,n=8)
    for i in range(5): a=i*1.26; o=V(cos(a)*.03,0,sin(a)*.03); q=p+o; m.loft([q,q-d*.17],[.006,.006],T,c,n=4); m.box(q-d*.15,(.034,.075,.008),'#f1e9dc' if i%2 else '#d8443a',c,ax=(V(1,0,0),d,nrm(np.cross(V(1,0,0),d))))
    f=nrm(J[8]-J[7]); B=[J[8]+Z*(z*.62)-f*(.16*z*z-.02+(-.07 if abs(z)>.95 else 0)) for z in np.linspace(-1,1,11)]; m.loft(B,[.010]+[.017]*9+[.010],'#8c3a22',only(HL),n=6,side=V(1,0,0)); m.loft([B[0],B[-1]],[.004,.004],'#efe9dc',only(HL),n=3,out=0)
    m.bake(); return m
def e_perisai():
    S='#8d95a8'; D='#565e74'; R='#a8322c'; m=base('perisai','#cf9c74',('#3a3f50',)); neck(m,D); kabuto(m,S,'#c8cedb',12,2,'kipas',cc='#c8cedb'); torso(m,D,10,1.08); cuirass(m,S,R,1.1,12,4,R); belt(m,R,S,1.08); tasset(m,S,R,7,2,1.08); arms(m,D,S,D,1.08,lace=R); legs(m,D,S,D,'#2f2a2a',1.08)
    for s in(-1,1): plates(m,s,[S,D],R,rows=3,w=.12,h=.075,k=1.05)
    sword(m,HR,J[5],.82); m.bake(); return m
def tameng():
    m=Model('tameng'); W=only(PEL); f=lambda k,o:(lambda u,v:V((u-.5)*.86*k*(1-.12*v*v),(.5-v)*1.02*k,.05*cos((u-.5)*3)+o))
    m.sheet(f(1,0),6,5,lambda q:'#7a3a22' if abs(q[0])%.2<.1 else '#8c4629',W,solid=.045,ang=30)
    for pts in([V(-.42,.5,.03),V(0,.5,.055),V(.42,.5,.03)],[V(-.37,-.5,.03),V(0,-.5,.055),V(.37,-.5,.03)],[V(-.43,.51,.02),V(-.42,0,.02),V(-.375,-.51,.02)],[V(.43,.51,.02),V(.42,0,.02),V(.375,-.51,.02)]): m.loft(pts,[.034]*3,'#aab1c2',W,n=6)
    m.ball(V(0,0,.07),(.15,.15,.075),'#c8cedb',W,nu=12,nv=8); m.ball(V(0,0,.12),(.07,.07,.055),'#a8322c',W,nu=8,nv=6)
    m.bake(); return m
def e_ninja():
    K='#2b2540'; D='#1a1628'; P='#9a3fe0'; m=base('ninja','#e0b088',None); menpo(m,D,cloth=1); neck(m,D)
    m.ball(HC+V(0,.0,-.012),(.180,.200,.188),K,H,nu=14,nv=9,fn=lambda q:q if not(q[2]>.35 and q[1]<.30) else V(q[0]*.8,q[1]*.8,min(q[2],.35)*.8)); m.sheet(lambda u,v:HC+V(sin(u*2*PI)*.190,.055+.045*v,cos(u*2*PI)*.196-.01),16,1,P,H,solid=.012,ang=60); m.box(HC+V(0,.078,.192),(.09,.045,.014),STEEL,H)
    for s in(-1,1): m.lock([HC+V(.02*s,.075,-.20),HC+V(.06*s,.08,-.32),HC+V(.10*s,-.10,-.42),HC+V(.09*s,-.30,-.50)],.032,.007,P,lambda q:{HD:.3,PONY:.7},V(0,1,0),seg=6)
    torso(m,K,12,.92); belt(m,P,D,.9)
    for s in(-1,1): m.sheet(lambda u,v:V(lerp(.15*s,-.03*s,v)+(u-.5)*.05,lerp(1.54,1.14,v),.135+.012*sin(v*PI)),1,5,D,spine,solid=.012)
    tasset(m,D,P,5,1,.92,1.3); arms(m,K,D,D,.9,lace=P); legs(m,K,D,D,'#0f0d16',.92); p=V(-.13,1.56,-.17); d=nrm(V(.55,-.8,-.05)); m.loft([p,p+d*.62],[(.02,.028)]*2,D,only(CH),n=6); m.loft([p-d*.16,p],[.016,.016],P,only(CH),n=6)
    sword(m,HR,J[5],.68,'#c98bff',.022,gl=.5,curve=.02,wrap=P); m.bake(); return m
def e_raksasa():
    R='#a02a22'; D='#5a1814'; SK='#c4714e'; b=1.34; m=base('raksasa',SK,(D,'#f2e6c8'),14,10); neck(m,SK,8,1.5); kabuto(m,R,GOLD,12,3,'tanduk',cc='#efe2c0',k=1.05); torso(m,SK,14,1.25,belly=.09)
    m.sheet(lambda u,v:V(sin((u-.5)*2.6)*(.245+.01*v),lerp(1.56,1.27,v),cos((u-.5)*2.6)*(.185+.03*v)),8,3,lambda q:GOLD if q[1]<1.32 else R,spine,solid=.025); belt(m,'#e8dcc0',GOLD,1.42); rope(m,[V(sin(a)*.262,1.05,cos(a)*.21+.01) for a in np.linspace(0,2*PI,17)],.030,'#e8dcc0',spine); tasset(m,R,GOLD,7,2,1.42,1.05); arms(m,SK,D,SK,b,lace=GOLD,n=9,bare=SK,puff=1.05); legs(m,'#33201c',R,'#8a6c4c','#2a1a10',1.32)
    for s in(-1,1): plates(m,s,[R,D],GOLD,rows=3,w=.17,h=.10,k=1.25)
    club(m,J[5],-.16,1.18,.125,'#4a4d5a','#d8dce6'); m.bake(); return m
def e_kapten():
    O='#e08a1e'; D='#7a3410'; N='#2b2030'; m=base('kapten','#d9a67c',(N,'#f2e6c8'),14,10); neck(m,N); kabuto(m,O,'#ffe08a',16,4,'sabit',k=1.04); torso(m,N,14,1.14); cuirass(m,O,'#fff0c8',1.16,14,4,'#c8202a'); belt(m,'#c8202a',GOLD,1.14); tasset(m,O,'#fff0c8',8,3,1.16,.95); arms(m,N,D,N,1.14,lace=GOLD); legs(m,N,O,D,'#2a1a10',1.14)
    for s in(-1,1): plates(m,s,[O,D],'#ffe08a',rows=4,w=.15,h=.08,k=1.18)
    c=only(CH); m.loft([V(0,1.15,-.20),V(0,2.95,-.24)],[.018,.016],'#3a2415',c,n=6); m.loft([V(0,2.90,-.24),V(.44,2.90,-.24)],[.012,.012],'#3a2415',c,n=5); m.sheet(lambda u,v:V(.02+.42*u,2.88-.86*v,-.24+.03*sin(u*3+v*5)),4,8,lambda q:'#ffe08a' if (q[0]-.23)**2+(q[1]-2.5)**2<.018 else '#c8202a' if q[1]>2.12 else '#ffe08a',c,solid=.012,ang=60)
    spear(m,J[5],-.55,1.45,'#2b2030','#ffd98a',gl=.25,glaive=1); m.bake(); return m
def e_jago():
    T='#1c8f8a'; D='#0f3b42'; W='#dfe9e4'; m=base('jago','#dcae88',None,14,10); m.parts[-4]['gl']=0; tr=m.surf([0]); mouth(m,tr); neck(m,'#dcae88'); scalp(m,'#20242c',1.08,14); jingasa(m,'#c9a465','#8a6a38',18,1.08,1.45,straw=1)
    for i in range(6): a=(i/5-.5)*2; m.lock([HC+V(sin(a)*.12,.05,-cos(a)*.14),HC+V(sin(a)*.2,-.03,-cos(a)*.23),HC+V(sin(a)*.2,-.24-.05*(i%2),-cos(a)*.25)],.04,.018,'#20242c',H,V(cos(a),0,sin(a)),seg=5)
    torso(m,W,14); belt(m,D,'#4fe0d2'); i=coat(m,T,D,D,.42,1.08,.72,22,12,torn=.16); emblem(m,i,W,.07); sleeves(m,T,D,1,1.25)
    arms(m,W,D,'#dcae88',.94,lace='#4fe0d2'); legs(m,D,None,W,'#6b4526',1.05,baggy=1.35); sword(m,HR,J[5],1.62,'#8ffcf0',.032,gl=.7,curve=.16,wrap=D); m.bake(); return m
def e_pembawa():
    Y='#c8862a'; D='#6a3f14'; m=base('pembawa','#e0b088',(D,)); neck(m,D); m.ball(HC+V(0,.02,-.01),(.185,.200,.188),'#efe6d4',H,nu=12,nv=8,fn=lambda q:V(q[0],max(q[1],.05),q[2])); m.lock([HC+V(0,.09,-.17),HC+V(.05,.12,-.28),HC+V(.10,-.02,-.32)],.05,.02,'#efe6d4',H,V(1,0,0),seg=4); torso(m,Y,12,1.05,belly=.05); belt(m,'#a8322c',GOLD,1.2); tasset(m,D,Y,6,1,1.15,1.3); arms(m,Y,'#efe6d4','#e0b088'); legs(m,D,None,'#efe6d4','#7a5a34',baggy=1.1)
    c=lambda q:{CH:1}; m.ball(V(0,1.34,-.38),(.33,.36,.28),'#d8b06a',c,nu=14,nv=9,fn=lambda q:q*(1+.05*sin(q[0]*9)*sin(q[1]*8))); m.loft([V(0,1.66,-.32),V(0,1.74,-.28),V(0,1.84,-.27)],[.10,.055,.12],'#d8b06a',c,n=9); m.loft([V(0,1.71,-.29),V(0,1.75,-.28)],[.075,.075],'#a8322c',c,n=9)
    for i in range(9): a=i*2.4; m.loft([V(sin(a)*.05,1.84+.012*i%.05,-.27+cos(a)*.05),V(sin(a)*.052,1.86+.012*i%.05,-.27+cos(a)*.052)],[.045,.045],'#ffd34a',c,n=8,gl=.35)
    for s in(-1,1): rope(m,[V(.12*s,1.60,-.20),V(.13*s,1.60,-.02),V(.14*s,1.45,.15),V(.17*s,1.25,.13),V(.18*s,1.15,-.12)],.018,D,c)
    m.bake(); return m

# ======================= bos =======================
def b_oni():
    SK='#b03a2c'; D='#6e1c18'; W='#efe6d0'; A='#3a3444'; b=1.36; m=Model('oni'); tr=head(m,SK,20,14); slits(m,tr,'#ffd23a',1,None); menpo(m,D,W,12); neck(m,SK,10,1.6)
    for s in(-1,1): m.lock([HC+V(.07*s,.14,.12),HC+V(.12*s,.26,.18),HC+V(.13*s,.36,.10),HC+V(.10*s,.46,.02)],.046,.044,'#f2dca0',H,Z,seg=8,n=8); m.lock([HC+V(.05*s,-.13,.175),HC+V(.062*s,-.09,.215),HC+V(.058*s,-.03,.205)],.018,.018,W,H,Z,seg=4)
    scalp(m,'#d9d4cc',1.08); mane(m,'#efeae2','#bdb6b0',11,.55,.062,.08,.24,lambda q:{HD:1-sst(1.75,1.5,q[1])*.6,PONY:sst(1.75,1.5,q[1])*.6},3,3.6)
    torso(m,SK,20,1.24,belly=.03); [m.ball(V(.09*s,1.44,.135),(.105,.075,.055),SK,spine,nu=10,nv=7) for s in(-1,1)]; [m.ball(V(.05*s,1.30-.075*i,.150),(.048,.036,.03),SK,spine,nu=8,nv=6) for s in(-1,1) for i in range(3)]
    belt(m,'#e8dcc0',GOLD,1.36,18); rope(m,[V(sin(a)*.255,1.06,cos(a)*.20+.01) for a in np.linspace(0,2*PI,21)],.036,'#e8dcc0',spine,8)
    for i in range(9): # cawat loreng macan
        a=i/9*2*PI+PI/9; B=THR if sin(a)<0 else THL; o=V(sin(a),0,cos(a)); t=V(cos(a),0,-sin(a)); m.sheet(lambda u,v:V(o[0]*(.235+.07*v),1.05-(.34+.05*(i%2))*v,o[2]*(.19+.08*v))+t*(u-.5)*(.17+.05*v)*(1-.5*v*v),3,6,lambda q:'#241812' if int(q[1]*17+q[0]*6)%3==0 else '#e0952e',lambda q,B=B,a=a:{PEL:1-sst(1.02,.74,q[1])*.65,(B if cos(a)>-.5 else TAIL):sst(1.02,.74,q[1])*.65},solid=.016)
    arms(m,SK,A,SK,b,lace=GOLD,n=11,bare=SK,puff=1.08); legs(m,SK,A,D,'#2a1a10',1.3,n=11)
    for s in(-1,1):
        plates(m,s,[A,'#55405a'],GOLD,rows=3,w=.18,h=.10,k=1.3); S,E,W2=SEW(s); f=nrm(W2-E)
        for i in range(3): p=E+f*(.08+.08*i)+V(.055*s,.04,0); m.loft([p,p+V(.07*s,.07,0)],[.024,.002],W,arm(s,1),n=6,side=Z)
    club(m,J[5],-.18,1.72,.150,'#3a2a2a','#ff8a2a',gl=.9,n=12); m.bake(); return m
def b_taring():
    R='#b3131c'; D='#4a0a12'; W='#f1ece2'; K='#17121a'; m=Model('taring'); tr=head(m,'#c99a7c',18,13); slits(m,tr,'#ff3a3a',1,None); menpo(m,W,'#7a0f14',12); neck(m,K)
    for s in(-1,1): m.lock([HC+V(.055*s,-.09,.19),HC+V(.07*s,-.14,.215),HC+V(.05*s,-.23,.20)],.020,.018,W,H,Z,seg=5)
    kabuto(m,R,W,18,4,'tanduk',cc=W,k=1.05); mane(m,W,'#cfc4b8',11,.78,.058,.10,.25,lambda q:{HD:1-sst(1.75,1.5,q[1])*.75,PONY:sst(1.75,1.5,q[1])*.75},3,3.8)
    torso(m,K,16,1.04); cuirass(m,R,W,1.06,18,4,W); belt(m,K,GOLD,1.05,16); tasset(m,R,W,9,3,1.06,.95); i=coat(m,D,R,W,.36,1.14,1.25,24,12,torn=.14); emblem(m,i,W,.085)
    arms(m,K,R,K,1.05,lace=W,n=11); legs(m,K,R,D,'#201418',1.05,n=11)
    for s in(-1,1):
        plates(m,s,[R,D],W,rows=5,w=.15,h=.075,k=1.16); U=UAR if s<0 else UAL; S=SEW(s)[0]; m.lock([S+V(.04*s,.09,0),S+V(.14*s,.20,0),S+V(.26*s,.22,-.02)],.05,.045,W,lambda q,U=U:{U:.6,CH:.4},Z,seg=5,n=7)
    sword(m,HR,J[5],1.78,'#ff5a5a',.05,gl=.8,curve=.20,wrap=W,teeth=W); m.bake(); return m
def b_arwah():
    P='#4b2a78'; D='#2a1646'; G='#c9a24a'; SK='#b9b2c8'; V2='#c86bff'; m=Model('arwah'); tr=head(m,SK,20,14); slits(m,tr,'#d58bff',1,None); mouth(m,tr,'#3a2440',.034); neck(m,SK); 
    m.sheet(lambda u,v:HC+V(sin(.75+u*(2*PI-1.5))*(.185+.055*v),.10-.38*v+.05*sin(v*PI),cos(.75+u*(2*PI-1.5))*(.19+.05*v)-.015),16,6,lambda q:G if q[1]<HC[1]-.24 else '#e4dcf0',lambda q:{HD:sst(1.60,1.72,q[1]),CH:1-sst(1.60,1.72,q[1])},solid=.016,ang=60); m.ball(HC+V(0,.05,-.012),(.192,.195,.195),'#e4dcf0',H,nu=16,nv=8,fn=lambda q:V(q[0]*.9,min(max(q[1],.35),.5),q[2]*.9))
    jingasa(m,D,G,20,1.25,1.15); torso(m,D,16)
    def robe(u,v): a=u*2*PI; k=1+.06*v*sin(a*9); return V(sin(a)*(.165+.20*v)*k,1.10-.98*v,cos(a)*(.135+.215*v)*k)
    def rw(q): t=sst(1.05,.5,q[1]); f=sst(-.08,.12,q[2]); B=THR if q[0]<0 else THL; K=SHR if q[0]<0 else SHL; k=sst(.65,.35,q[1]); return {PEL:1-t,TAIL:t*(1-f*.8),B:t*f*.8*(1-k),K:t*f*.8*k}
    m.sheet(robe,32,10,lambda q:G if q[1]<.20 else P,rw,solid=.014,ang=60,closed=True); m.loft([V(0,1.05,0),V(0,1.15,0)],[(.178,.14),(.165,.13)],G,spine,n=16,pw=2.3)
    m.loft([V(0,1.12,.004),V(0,1.30,.01),V(0,1.46,.006),V(0,1.57,-.004)],[(.158,.122),(.186,.142),(.204,.140),(.13,.10)],P,spine,n=18,pw=2.3)
    m.sheet(lambda u,v:V(lerp(.185,-.185,v)+(u-.5)*.13,lerp(1.58,1.10,v)+(u-.5)*.10,(.150+.028*sin(v*PI))),2,9,'#e0a02a',spine,solid=.016)
    for i in range(18): a=i/18*2*PI; m.ball(V(sin(a)*.20,1.50-.10*cos(a)+.03,cos(a)*.17+.02),(.036,.036,.036),'#efe6d0' if i%3==0 else '#2a1020',lambda q:{CH:1},nu=8,nv=6)
    sleeves(m,P,G,1.05,1.7,14); arms(m,D,SK,SK,.92,n=11)
    for s in(-1,1): foot(m,s,SK,'#3a2415')
    h=only(HR); c=J[5]; m.loft([c-Z*.75,c+Z*1.36],[.019,.019],'#3a2415',h,n=7); m.loft([c+Z*1.30,c+Z*1.38],[.035,.03],G,h,n=8)
    rope(m,[c+Z*(1.52-.17*cos(a))+V(0,.15*sin(a),0) for a in np.linspace(0,2*PI,17)],.018,G,h,gl=.2); m.ball(c+Z*1.52,(.07,.07,.07),V2,h,nu=10,nv=8,gl=1)
    for s in(-1,1): rope(m,[c+Z*(1.52-.055*cos(a))+V(.03,s*(.17+.055*sin(a)),0) for a in np.linspace(0,2*PI,9)],.009,'#ffe08a',h,5)
    m.bake(); return m
def b_naga():
    K='#1c1a26'; D='#2e2a3c'; R='#7a1512'; G='#e8a02a'; F='#ff7a1e'; b=1.18; m=Model('naga'); tr=head(m,'#2a2430',18,13); slits(m,tr,'#ffb02a',1,None)
    # helm kepala naga: moncong atas dan rahang
    kabuto(m,K,G,18,4,None,k=1.06)
    m.loft([HC+V(0,.10,.10),HC+V(0,.10,.24),HC+V(0,.07,.36),HC+V(0,.05,.43)],[(.15,.07),(.125,.06),(.09,.045),(.04,.02)],D,H,n=10,pw=2.6); m.loft([HC+V(0,-.13,.10),HC+V(0,-.15,.22),HC+V(0,-.14,.32)],[(.12,.035),(.09,.03),(.045,.018)],D,H,n=8)
    for s in(-1,1):
        m.ball(HC+V(.095*s,.145,.235),(.024,.020,.034),F,H,nu=8,nv=6,gl=1)
        for i in range(4): m.loft([HC+V((.105-.017*i)*s,.045,.22+.055*i),HC+V((.10-.017*i)*s,-.02,.225+.055*i)],[.014,.001],'#f2e6c8',H,n=5,side=Z)
        m.lock([HC+V(.10*s,.16,.04),HC+V(.22*s,.28,-.04),HC+V(.25*s,.42,-.22),HC+V(.16*s,.60,-.30)],.050,.046,G,H,Z,seg=9,n=8); m.lock([HC+V(.15*s,.05,-.02),HC+V(.28*s,.08,-.10),HC+V(.33*s,.12,-.26)],.036,.03,G,H,Z,seg=6,n=7); m.lock([HC+V(.07*s,.06,.38),HC+V(.22*s,.10,.42),HC+V(.32*s,-.05,.30),HC+V(.38*s,-.20,.16)],.012,.010,F,H,Z,seg=8,n=5,gl=.6)
    neck(m,K,10,1.4); torso(m,K,18,1.12); cuirass(m,K,G,1.18,18,4,None); m.decal(m.surf([len(m.parts)-3]),ell(0,1.45,.055,.055,14),.006,F,only(CH)); m.parts[-1]['gl']=1
    belt(m,R,G,1.18,18); tasset(m,K,G,9,3,1.2,1.0); arms(m,K,D,K,b,lace=G,n=11); legs(m,K,D,K,'#0f0c14',1.18,n=11)
    for s in(-1,1):
        plates(m,s,[K,D],G,rows=4,w=.17,h=.09,k=1.3); U=UAR if s<0 else UAL; S=SEW(s)[0]; w=lambda q,U=U:{U:.6,CH:.4}
        for x,y,z,l in((.06,.12,.05,.24),(.10,.09,-.06,.28),(.16,.03,.0,.22)): p=S+V(x*s,y,z); m.lock([p,p+V(.5*l*s,.6*l,0),p+V(.7*l*s,1.2*l,-.03)],.040,.036,G,w,Z,seg=5,n=6)
        # sayap: tulang 16 kiri, 17 kanan
        B=PONY if s>0 else TAIL2; w=only(B); A=V(.10*s,1.46,-.14); T=[V(.95*s,2.10,-.42),V(1.45*s,1.72,-.62),V(1.36*s,1.16,-.62),V(1.02*s,.78,-.54),V(.55*s,.66,-.40)]; Kp=V(.62*s,2.02,-.34)
        m.lock([A,V(.35*s,1.75,-.22),Kp],.050,.05,K,w,Z,seg=6,n=8); m.lock([Kp,Kp+V(.05*s,.12,0),Kp+V(.02*s,.24,.02)],.03,.03,G,w,Z,seg=4,n=6)
        for t in T: m.loft([Kp,(Kp+t)/2+V(.05*s,.06,0),t],[.034,.024,.006],K,w,n=6,side=Z)
        fan=T+[A+V(0,-.30,0)]
        for i in range(len(fan)-1):
            a,c2=fan[i],fan[i+1]
            def mem(u,v,a=a,c2=c2): e=a*(1-u)+c2*u; mid=(Kp if i<4 else (Kp+A)/2); sag=1-.16*sin(u*PI); return mid+(e-mid)*v*sag+V(0,0,-.05*sin(u*PI)*v)
            m.sheet(mem,4,5,lambda q:'#a81e14' if np.linalg.norm(q-Kp)<.55 else R,w,solid=.010,ang=60)
    P=[V(0,1.0,-.10),V(0,.80,-.34),V(0,.46,-.62),V(0,.24,-.98),V(0,.30,-1.34),V(0,.52,-1.62)]; path=[]
    for i in range(13): t=i/12*5; k=min(4,int(t)); path.append(lerp(P[k],P[k+1],t-k))
    tw=lambda q:{PEL:1-sst(-.10,-.40,q[2]),TAIL:sst(-.10,-.40,q[2])}; m.loft(path,[(.13*(1-i/13.5),.12*(1-i/13.5)) for i in range(13)],K,tw,n=9)
    for i in range(1,12): p=path[i]; r=.12*(1-i/13.5); d=nrm(path[min(12,i+1)]-path[i-1]); u=nrm(np.cross(d,V(1,0,0)))*(1 if np.cross(d,V(1,0,0))[1]>0 else -1); m.loft([p+u*r*.8,p+u*(r+.13*(1-i/16))-d*.05],[(.018,.05*(1-i/16)),(.001,.002)],G,tw,n=5,side=V(1,0,0))
    m.lock([path[-1],path[-1]+V(0,.12,-.10),path[-1]+V(0,.30,-.13)],.06,.02,F,tw,V(1,0,0),seg=4,gl=.7)
    sword(m,HR,J[5],1.92,'#ffa03a',.085,gl=.9,curve=.10,wrap=R,gold=G,teeth=K); m.bake(); return m
SEMUA=[sayu,gao,goro,e_tombak,e_pemanah,e_perisai,tameng,e_ninja,e_raksasa,e_kapten,e_jago,e_pembawa,b_oni,b_taring,b_arwah,b_naga]
