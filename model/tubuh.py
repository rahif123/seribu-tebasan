"""Bagian tubuh yang dipakai bersama semua karakter."""
from dasar import *
AX=lambda d,s:(nrm(np.cross(d,V(0,0,1))),d,nrm(np.cross(nrm(np.cross(d,V(0,0,1))),d)))
def hshape(q):
    x,y,z=q; t=max(0,-y); x*=1-.40*t**1.7; z=z*(1-.22*t)+.10*t*t; 
    if z>0: z*=.94; x*=1+.05*(1-abs(y))
    return V(x,y,z)
HC=V(0,1.875,.02); HR3=(.158,.182,.168)
def head(m,skin,nu=20,nv=14,ears=1):
    m.ball(HC,HR3,skin,only(HD),nu=nu,nv=nv,fn=hshape); i=len(m.parts)-1
    if ears:
        for s in(-1,1): m.ball(HC+V(.155*s,-.02,-.01),(.02,.042,.028),skin,only(HD),nu=6,nv=5)
        m.ball(HC+V(0,-.052,.160),(.011,.018,.016),skin,only(HD),nu=6,nv=4,out=0,ao=0)
    return m.surf([i])
def ell(cx,cy,a,b,n=14,rot=0,cut=None):
    r=[]
    for i in range(n):
        u=i/n*2*PI; x,y=a*cos(u),b*sin(u); 
        if cut is not None and y>cut: y=cut+(y-cut)*.25
        r.append((cx+x*cos(rot)-y*sin(rot),cy+x*sin(rot)+y*cos(rot)))
    return r
def eyes(m,tr,iris,brow,mean=1,ex=.066,ey=-.012,w=.034,h=.032):
    H=only(HD); Y=HC[1]+ey
    for s in(-1,1):
        cx=ex*s; q=lambda pts:[(cx+s*x,Y+y) for x,y in pts]
        m.decal(tr,ell(cx,Y,w,h,rot=.12*s*mean,cut=h*.55),.003,'#fbf8f2',H)
        m.decal(tr,ell(cx-.003*s,Y-.002,w*.60,h*.86,cut=h*.55),.0045,iris,H); m.decal(tr,ell(cx-.003*s,Y-.001,w*.30,h*.52),.006,'#120d14',H)
        m.decal(tr,ell(cx+.006,Y+h*.26,w*.17,h*.2,n=8),.0075,'#ffffff',H)
        m.decal(tr,q([(-w*1.02,h*.25),(-w*.3,h*.60),(w*.6,h*.98),(w*1.35,h*1.08),(w*1.12,h*.55),(w*.55,h*.52),(-w*.3,h*.26)]),.007,'#120d14',H)
        m.decal(tr,q([(-w*.9,h*(1.75-.45*mean)),(w*.2,h*1.75),(w*1.35,h*(1.75+.42*mean)),(w*1.3,h*(1.5+.42*mean)),(w*.2,h*1.36),(-w*.8,h*(1.36-.4*mean))]),.006,brow,H)
def mouth(m,tr,col='#7a2f28',w=.026,y=-.108): m.decal(tr,[(-w,HC[1]+y+.004),(0,HC[1]+y),(w,HC[1]+y+.004),(w*.9,HC[1]+y-.003),(0,HC[1]+y-.007),(-w*.9,HC[1]+y-.003)],.003,col,only(HD))
def fist(m,s,col,cuff=None,k=1):
    """Kepalan menggenggam searah z."""
    H=HR if s<0 else HL; w=J[5] if s<0 else J[8]; e=J[4] if s<0 else J[7]; d=nrm(w-e); sd=nrm(np.cross(V(0,0,1),d))*(1 if s<0 else 1); c=w+d*.012
    m.box(c-sd*.012*-s*0,(.066*k,.078*k,.088*k),col,only(H),ax=(sd,d,V(0,0,1)),bev=.3)
    for i in range(4):
        z=(i-1.5)*.021*k; o=-s
        m.loft([c+d*.030*k+V(0,0,z)-sd*.02*o,c+d*.052*k+V(0,0,z)+sd*.012*o,c+d*.030*k+V(0,0,z)+sd*.042*o,c-d*.004*k+V(0,0,z)+sd*.036*o],[.012*k,.0125*k,.012*k,.009*k],col,only(H),n=5,side=V(0,0,1))
    m.loft([c+V(0,0,.046*k)+sd*.02*-s-d*.02,c+V(0,0,.054*k)+sd*.036*-s+d*.012,c+V(0,0,.03*k)+sd*.046*-s+d*.03],[.0135*k,.0135*k,.010*k],col,only(H),n=5,side=V(0,0,1))
def foot(m,s,sock,sole,n=8,strap=None):
    F=FTR if s<0 else FTL; a=J[10] if s<0 else J[14]; x=a[0]; W=leg(s,1)
    m.loft([V(x,.045,-.075),V(x,.055,-.03),V(x,.06,.04),V(x+.004*s,.045,.11),V(x+.006*s,.038,.155)],[(.03,.03),(.042,.05),(.046,.05),(.05,.034),(.034,.02)],sock,only(F),n=n,side=V(1,0,0),pw=2.6)
    m.box(V(x+.003*s,.008,.035),(.108,.022,.27),sole,only(F),bev=.2)
    if strap:
        for o in(-1,1): m.loft([V(x+.003*s,.07,.115),V(x+o*.034,.082,.07),V(x+o*.05,.03,.02)],[.0085]*3,strap,only(F),n=5)
def plates(m,s,cols,trim,rows=4,w=.115,h=.062,bulge=.05,k=1,drop=.0,wt=None):
    """Pelindung bahu berlapis (sode)."""
    U=UAR if s<0 else UAL; S=J[3] if s<0 else J[6]; E=J[4] if s<0 else J[7]; d=nrm(E-S); o=nrm(V(s*.75,.72,0)-d*np.dot(V(s*.75,.72,0),d))
    W=wt or (lambda q:{U:.72,CH:.28})
    for r in range(rows):
        b=S+d*(-.055+drop+r*h*.82)*k+o*(.082+.012*r)*k
        def fn(u,v,b=b,r=r):
            a=(u-.5)*2; wd=(w+.006*r)*k; return b+V(0,0,1)*a*wd+d*v*h*k+o*(bulge*(1-a*a)*k-.02*k+v*.012)
        m.sheet(fn,6,1,cols[r%len(cols)],W,solid=.016,ang=35)
        def ft(u,v,b=b,r=r):
            a=(u-.5)*2; wd=(w+.008+.006*r)*k; return b+V(0,0,1)*a*wd+d*(.86+v*.16)*h*k+o*(bulge*(1-a*a)*k-.012*k+.012)
        m.sheet(ft,6,1,trim,W,solid=.018,ang=35)
def katana(m,H,c,z0=-.2,z1=.08,wrap='#1a1622',gold='#d9a13a',blade=0,steel='#cfd6e2'):
    m.loft([c+V(0,0,z0),c+V(0,0,(z0+z1)/2),c+V(0,0,z1-.012)],[(.0165,.021)]*3,wrap,only(H),n=8,side=V(1,0,0),mod=lambda t,u:1)
    m.loft([c+V(0,0,z0-.014),c+V(0,0,z0+.012)],[(.02,.025)]*2,gold,only(H),n=8); m.loft([c+V(0,0,z1-.012),c+V(0,0,z1+.004)],[(.045,.05)]*2,gold,only(H),n=10)
    if blade:
        n=6; pts=[c+V(0,.055*(i/n)**2,z1+blade*i/n) for i in range(n+1)]; m.loft(pts,[(.007*(1 if i<n else .1),.028*(1 if i<n-1 else .75 if i<n else .08)) for i in range(n+1)],steel,only(H),n=4,side=V(1,0,0),ang=20)
