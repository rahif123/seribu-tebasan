"""Jalankan: blender -b --factory-startup -P karakter.py -- [folder gambar]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tubuh import *
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete()

def torso(m,col,n=16,sub=0,k=1):
    ys=[(.90,.150,.112,0),(1.0,.158,.118,0),(1.12,.138,.102,.004),(1.25,.156,.112,.008),(1.38,.182,.124,.010),(1.48,.188,.116,.002),(1.55,.150,.092,-.006),(1.595,.080,.068,-.004),(1.625,.060,.060,0)]
    return m.loft([V(0,y,z) for y,_,_,z in ys],[(a*k,b*k) for _,a,b,_ in ys],col,spine,n=n,pw=2.3,sub=sub)

def ren():
    m=Model('katana'); SK='#f3c8a2'; HAIR='#1b1622'; HL2='#3a2c40'; WH='#efe9df'; RED='#c9151e'; NAVY='#20263f'; GOLD='#e0a63c'; BLK='#17171f'
    H=only(HD); tr=head(m,SK,24,16); eyes(m,tr,'#b3201c',HAIR); mouth(m,tr)
    neck=m.loft([V(0,1.55,-.005),V(0,1.65,0),V(0,1.74,.005)],[.062,.052,.054],SK,lambda q:{CH:1-sst(1.6,1.72,q[1]),HD:sst(1.6,1.72,q[1])},n=10,cap=0,closed=False)
    # rambut: tempurung, poni, jambul samping, kuncir
    def cap(q):
        x,y,z=q; return V(x*1.09,y*1.10+.01,z*1.09-.012)
    v0=len(m.parts); m.ball(HC,HR3,HAIR,H,nu=20,nv=12,fn=lambda q:cap(q if q[1]>-.05-.75*max(0,-q[2]) and not(q[2]>.45 and q[1]<.42) else V(q[0]*.80,q[1]*.8,min(q[2],.45)*.80)))
    R=random.Random(5)
    for i,(x,l,tw) in enumerate([(-.13,.17,-.05),(-.095,.13,-.03),(-.055,.145,.02),(-.015,.12,.035),(.03,.15,.02),(.075,.125,.045),(.115,.15,.05),(.14,.18,.04)]):
        a=x/.158; zf=.165*math.sqrt(max(.05,1-a*a*.9)); top=HC+V(x*.55,.175,zf*.55); m.lock([top,HC+V(x*1.0,.17,zf*1.35),HC+V(x*1.12+tw*.4,.05,zf*1.22),HC+V(x*1.05+tw,.175-l*1.18,zf*1.06)],.036,.017,HAIR if i%3 else HL2,H,V(1,0,0),seg=5)
    for s in(-1,1):
        for j,(z,l) in enumerate([(.06,.25),(.0,.2),(-.06,.2)]): m.lock([HC+V(.10*s,.13,z),HC+V(.21*s,.07,z),HC+V(.185*s,-.05,z*1.1),HC+V(.165*s,.10-l,z*1.2+.02)],.036,.017,HAIR if j else HL2,H,V(0,0,1),seg=5)
    for i in range(9):
        a=(i/8-.5)*2.3; m.lock([HC+V(sin(a)*.10,.13,-cos(a)*.12),HC+V(sin(a)*.18,.06,-cos(a)*.21),HC+V(sin(a)*.17,-.08,-cos(a)*.20),HC+V(sin(a)*.20,-.17-.03*(i%2),-cos(a)*.235)],.043,.02,HAIR if i%2 else HL2,H,V(cos(a),0,sin(a)),seg=5)
    for i in range(7):
        a=i/7*2*PI; m.lock([HC+V(sin(a)*.05,.175,-.03+cos(a)*.05),HC+V(sin(a)*.10,.235,-.04+cos(a)*.10),HC+V(sin(a)*.17,.22,-.05+cos(a)*.15)],.034,.016,HL2 if i%2 else HAIR,H,V(cos(a),0,-sin(a)),seg=4)
    T=HC+V(0,.13,-.165)
    m.loft([T+V(0,-.012,.02),T+V(0,.012,-.022)],[.046,.046],RED,H,n=8); PW=lambda q:{HD:1-sst(0,.10,np.linalg.norm(q-T)),PONY:sst(0,.10,np.linalg.norm(q-T))}
    for i in range(8):
        a=(i-3.5)/3.5; b=(i%3-1); m.lock([T,T+V(a*.07,.12+.02*b,-.10),T+V(a*.13,.05,-.25-.03*b),T+V(a*.12,-.20-.05*(i%2),-.29-.03*b),T+V(a*.09+.02*b,-.42+.07*abs(a),-.25)],.042,.026,HAIR if i%2 else HL2,PW,V(1,0,0),seg=7)
    # ikat kepala
    def band(u,v):
        a=u*2*PI; return HC+V(sin(a)*.178,.052+v*.046+.012*cos(a),cos(a)*.187-.006)
    m.sheet(band,20,1,RED,H,solid=.012,ang=60); m.box(HC+V(0,.092,.187),(.075,.040,.014),GOLD,H,bev=.2)
    for s in(-1,1): m.lock([HC+V(0,.075,-.195),HC+V(.05*s,.09,-.30),HC+V(.10*s,-.02,-.36),HC+V(.10*s,-.18,-.44)],.026,.006,RED,lambda q:{HD:.45,PONY:.55},V(0,1,0),seg=5)
    # badan: kimono dalam, kerah, dada terbuka
    torso(m,lambda q:SK if q[2]>.03 and abs(q[0])<(q[1]-1.27)*.36 and q[1]<1.64 else '#8e1018',n=24,sub=1); tb=m.surf([len(m.parts)-1])
    def onbody(x,y,off,tree=tb):
        h=tree.ray_cast(Vector((x,y,1)),Vector((0,0,-1)))[0]; return V(x,y,(h.z if h else 0)+off)
    for s in(-1,1):
        pts=[onbody(s*x,y,.010) for x,y in((-.035,1.20),(.0,1.28),(.035,1.38),(.072,1.48),(.082,1.565))]+[V(.072*s,1.625,-.03),V(0,1.64,-.072)]
        m.loft(pts,[(.020,.009)]*7,WH,spine,n=6,side=V(1,.3,0))
    # obi dan simpul
    m.loft([V(0,1.02,0),V(0,1.04,0),V(0,1.13,.002),V(0,1.15,.003)],[(.156,.118),(.166,.128),(.158,.122),(.147,.11)],BLK,spine,n=20,pw=2.3)
    for y in(1.065,1.105): m.loft([V(0,y-.009,0),V(0,y+.009,0)],[(.171,.133),(.169,.131)],GOLD if y<1.08 else RED,spine,n=20,pw=2.3)
    m.box(V(.05,1.085,.138),(.055,.055,.04),RED,spine,bev=.35)
    for x,l in((.03,.20),(.075,.24)): m.lock([V(.05,1.08,.145),V(x+.01,1.02,.175),V(x+.01,1.10-l,.185)],.02,.007,RED,lambda q:{PEL:.7,THL:.3},V(1,0,0),seg=4)
    # haori tanpa lengan panjang, terbuka di depan
    prof=[(1.605,.098,.085,.62),(1.56,.165,.118,.62),(1.47,.214,.145,.60),(1.34,.206,.152,.60),(1.18,.186,.150,.62),(1.04,.200,.165,.66),(.88,.232,.198,.72),(.72,.262,.232,.80),(.58,.285,.262,.88)]
    def haori(u,v):
        t=v*(len(prof)-1); i=min(len(prof)-2,int(t)); k=t-i; y,a,b,g=[lerp(prof[i][j],prof[i+1][j],k) for j in range(4)]
        an=lerp(g,2*PI-g,u); fl=1+.05*sin(an*7)*sst(1.0,.6,y); return V(sin(an)*a*fl,y,cos(an)*b*fl-.004)
    def hw(q):
        t=1-sst(.80,1.04,q[1]); w=spine(q); lf=sst(-.02,.10,q[2])*t; sd=THR if q[0]<0 else THL
        return {PEL:w[PEL]*(1-t),CH:w[CH]*(1-t),TAIL:t-lf*.75,sd:lf*.75}
    m.sheet(haori,26,16,lambda q:RED if q[1]<.655 else ('#1a1a26' if q[1]<.70 else WH),hw,solid=.016,ang=60)
    for s in(-1,1): # kerah merah haori
        pts=[]
        for i in range(len(prof)):
            y,a,b,g=prof[i]; pts.append(V(sin(g)*a*s,y,cos(g)*b+.004))
        m.loft([V(.05*s,1.635,-.052)]+pts,[(.022,.013)]*(len(pts)+1),RED,hw,n=6,side=V(1,0,0))
    m.decal(BVHTree.FromPolygons([Vector((x,y,-z)) for x,y,z in m.parts[-3]['P']],m.parts[-3]['F']),ell(0,1.38,.062,.062,18),.004,RED,spine); p=m.parts[-1]; p['P'][:,2]*=-1; p['F']=[q[::-1] for q in p['F']]
    # lengan: lengan baju lebar, pelindung
    for s in(-1,1):
        S,E,W=(J[3],J[4],J[5]) if s<0 else (J[6],J[7],J[8]); d=nrm(E-S); f=nrm(W-E); A=arm(s,1); Z=V(0,0,1)
        m.loft([S-d*.05-V(.035*s,0,0),S+d*.02,S+d*.12,S+d*.24,E,E+f*.09,E+f*.15],[(.085,.082),(.093,.088),(.090,.086),(.098,.094),(.112,.108),(.132,.128),(.140,.136)],lambda q,W=W:RED if np.linalg.norm(q-W)<.262 else WH,A,n=14,side=Z,mod=lambda t,u:1+.035*sin(u*6)*t)
        m.loft([E+f*.02,E+f*.12,E+f*.25,W-f*.005],[.050,.052,.044,.036],BLK,A,n=10,side=Z)
        for i in range(3): m.loft([E+f*(.175+.05*i),E+f*(.21+.05*i)],[(.058-.004*i,.058-.004*i),(.055-.004*i,.055-.004*i)],RED if i%2==0 else GOLD,A,n=10,side=Z)
        fist(m,s,SK if s>0 else SK); plates(m,s,[RED,'#a81018'],GOLD,rows=4,w=.125,h=.070,k=1.06)
    # hakama
    for s in(-1,1):
        x=J[10][0] if s<0 else J[14][0]; K=J[9] if s<0 else J[11]
        m.loft([V(.062*s,1.03,0),V(.085*s,.95,0),V(.105*s,.80,.004),V(K[0]*1.08,.56,K[2]*.8),V(x*1.16,.34,.015),V(x*1.2,.19,.0)],[(.095,.108),(.112,.126),(.128,.138),(.146,.152),(.166,.170),(.178,.182)],NAVY,leg(s),n=24,sub=0,mod=lambda t,u:1+.07*t*sin(u*8))
        m.loft([V(x*1.2,.198,0),V(x*1.2,.178,0)],[(.182,.186)]*2,GOLD,leg(s),n=20)
        m.loft([V(K[0],.40,K[2]*.6),V(x,.22,0),V(x,.08,-.005)],[.052,.05,.04],WH,leg(s,1),n=8); foot(m,s,WH,'#6b4526',strap=RED)
    # pedang: gagang di tangan, sarung di pinggang
    katana(m,HR,J[5],z0=-.21,z1=.085,wrap='#7c0f16'); p0=V(.175,1.06,.12)
    m.loft([p0,p0+V(.03,-.05,-.22),p0+V(.055,-.13,-.48),p0+V(.075,-.23,-.74)],[(.017,.027),(.018,.028),(.017,.027),(.014,.022)],BLK,lambda q:{PEL:.8,TAIL:.2},n=8,side=V(1,0,0)); m.loft([p0+V(-.002,.004,.012),p0+V(.004,-.004,-.03)],[(.022,.032)]*2,GOLD,only(PEL),n=8); m.loft([p0+V(.071,-.215,-.70),p0+V(.077,-.236,-.755)],[(.018,.027)]*2,GOLD,lambda q:{PEL:.8,TAIL:.2},n=8)
    m.bake(); return m

def kroco():
    m=Model('kroco'); SK='#d9a67c'; TEAL='#1f7f92'; TD='#155c6c'; GOLD='#d8a840'; CL='#3b4c80'; ARM='#536a9c'; LACE='#d8602e'; BLK='#191a24'; ROPE='#b98f55'
    H=only(HD); tr=head(m,SK,12,9,ears=0)
    for s in(-1,1):
        c=.062*s; Y=HC[1]-.01; m.decal(tr,[(c-.034*s,Y-.006),(c+.030*s,Y+.018),(c+.036*s,Y+.004),(c,Y-.016)],.004,'#f7f3ea',H); m.decal(tr,ell(c-.002*s,Y-.001,.010,.012,6),.006,'#120d14',H)
    # masker rahang (menpo)
    def men(u,v):
        a=(u-.5)*2.5; y=lerp(-.045,-.175,v); k=1-.36*v**1.4; return HC+V(sin(a)*.166*k,y,cos(a)*(.172-.012*v)+.012*sin(v*PI)+.006*v)
    m.sheet(men,8,3,BLK,H,solid=.014,ang=60); m.decal(m.surf([len(m.parts)-1]),[(-.04,HC[1]-.098),(.04,HC[1]-.098),(.034,HC[1]-.115),(-.034,HC[1]-.115)],.004,GOLD,H)
    m.loft([V(0,1.55,0),V(0,1.75,0)],[.058,.055],CL,lambda q:{CH:1-sst(1.6,1.72,q[1]),HD:sst(1.6,1.72,q[1])},n=8,cap=0,closed=False)
    # topi jingasa
    y0=HC[1]+.055; m.loft([V(0,y0-.028,0),V(0,y0,0),V(0,y0+.055,0),V(0,y0+.12,0),V(0,y0+.175,0),V(0,y0+.205,0)],[.335,.345,.245,.135,.05,.012],lambda q:GOLD if q[1]<y0-.006 else TEAL,H,n=16,mod=lambda t,u:1+.012*cos(u*8),ang=28)
    m.loft([V(0,y0+.185,0),V(0,y0+.235,0)],[.028,.014],GOLD,H,n=6)
    for s in(-1,1): m.loft([HC+V(.165*s,.05,.02),HC+V(.15*s,-.09,.05),HC+V(0,-.19,.10)],[.008]*3,ROPE,H,n=4)
    torso(m,CL,n=10)
    # zirah dada berlapis
    for i in range(4):
        y=1.12+i*.098; a=[.170,.186,.206,.206][i]; b=[.134,.146,.156,.148][i]; m.loft([V(0,y,.004),V(0,y+.012,.004),V(0,y+.10,.004)],[(a*1.05,b*1.06),(a*1.05,b*1.06),(a*.985,b*.97)],lambda q,y=y:LACE if q[1]<y+.012 else ARM,spine,n=14,pw=2.5,ang=30)
    for s in(-1,1): m.loft([V(.105*s,1.50,.118),V(.12*s,1.575,.03),V(.105*s,1.51,-.12)],[(.026,.012)]*3,BLK,only(CH),n=5)
    m.decal(m.surf([len(m.parts)-4]),ell(0,1.46,.036,.036,10),.004,GOLD,only(CH))
    m.loft([V(0,1.035,0),V(0,1.115,.002)],[(.180,.142),(.168,.132)],LACE,spine,n=14,pw=2.3); m.box(V(0,1.075,.15),(.07,.045,.03),ROPE,only(PEL),bev=.3)
    # pelindung paha: 7 lempeng
    for i in range(7):
        a=i/7*2*PI+PI/7; b=THR if sin(a)<0 else THL; o=V(sin(a),0,cos(a)); t=V(cos(a),0,-sin(a)); bw=lambda q,b=b,a=a:{PEL:1-sst(1.0,.78,q[1])*.62,(b if cos(a)>-.6 else TAIL):sst(1.0,.78,q[1])*.62}
        for r in range(2):
            m.sheet(lambda u,v,o=o,t=t,r=r:V(o[0]*(.175+.030*(r+v)),1.05-.135*r-.145*v,o[2]*(.140+.034*(r+v)))+t*(u-.5)*(.125+.03*(r+v)),2,1,lambda q,r=r:LACE if q[1]<(1.05-.135*r-.125) else ARM,bw,solid=.014)
    for s in(-1,1):
        S,E,W=(J[3],J[4],J[5]) if s<0 else (J[6],J[7],J[8]); d=nrm(E-S); f=nrm(W-E); A=arm(s,1); Z=V(0,0,1)
        m.loft([S-d*.04-V(.03*s,0,0),S+d*.05,S+d*.22,E,E+f*.07],[.076,.080,.078,.080,.062],CL,A,n=8,side=Z); m.loft([E+f*.05,E+f*.16,W],[.056,.054,.037],ARM,A,n=8,side=Z); m.loft([E+f*.24,E+f*.275],[.052,.050],LACE,A,n=8,side=Z)
        m.box(W+f*.022,(.074,.092,.09),SK,only(HR if s<0 else HL),ax=(nrm(np.cross(Z,f)),f,Z),bev=.3); plates(m,s,[TEAL,TD],GOLD,rows=2,w=.105,h=.10)
        x=J[10][0] if s<0 else J[14][0]; K=J[9] if s<0 else J[11]; L=leg(s,1)
        m.loft([V(.066*s,1.0,0),V(.095*s,.86,0),V(K[0],.60,K[2]*.8),V(K[0],.46,K[2]*.8),V(x,.36,.01)],[(.092,.105),(.108,.115),(.106,.108),(.094,.094),(.058,.060)],CL,L,n=9)
        m.loft([V(x,.40,.012),V(x,.24,.004),V(x,.09,0)],[(.062,.064),(.06,.064),(.046,.05)],'#c9bfa6',L,n=8); m.sheet(lambda u,v,x=x:V(x+sin((u-.5)*2)*.072,.41-.27*v,cos((u-.5)*2)*(.082-.012*v)+.004),4,2,ARM,L,solid=.014)
        foot(m,s,'#c9bfa6','#7a5a34',n=6)
    katana(m,HR,J[5],z0=-.17,z1=.07,blade=.78)
    m.bake(); return m

if __name__=='__main__':
    # blender ... -- [folder gambar] [nama ...]   tiap model disimpan sendiri di hasil/, lalu digabung oleh gabung.py
    import pasukan; A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []; out=A[0] if A else ''; pick=A[1:]; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'hasil'); os.makedirs(D,exist_ok=True)
    for f in [ren,kroco]+pasukan.SEMUA:
        if pick and f.__name__ not in pick: continue
        m=f(); d=m.data()
        if out:
            if m.name!='tameng': m.render(out,VIEWS)
            if f.__name__ in('ren','sayu','gao','goro'): d['face']=potret(m,out)
        json.dump(d,open(os.path.join(D,m.name+'.json'),'w'),separators=(',',':'))
