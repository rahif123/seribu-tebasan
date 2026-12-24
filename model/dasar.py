"""Perkakas pembuat karakter. Koordinat memakai koordinat game: x kanan layar, y atas, z depan tubuh.
Tangan kanan karakter ada di -x. Satu karakter = kumpulan bagian, tiap bagian punya bentuk, warna, dan bobot tulang."""
import bpy, math, base64, json, random
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
PI=math.pi; sin=math.sin; cos=math.cos
def V(*a): return np.array(a,float)
def nrm(v):
    l=np.linalg.norm(v); return v/l if l>1e-9 else v
def lerp(a,b,t): return a+(b-a)*t
def sst(a,b,x):
    t=min(1,max(0,(x-a)/(b-a))) if b!=a else float(x>a); return t*t*(3-2*t)
def ik(a,t,l,h):
    d=t-a; m=min(np.linalg.norm(d),l*1.99); d=nrm(d); hh=math.sqrt(max(0,l*l-m*m/4)); p=nrm(h-d*np.dot(h,d))
    return a+d*m/2+p*hh, a+d*m
# ---- sendi pose dasar, urutannya sama dengan W[] di index.html (14 = kaki kiri) ----
J=[None]*15
J[0]=V(0,.98,0); J[1]=V(0,1.6,0); J[2]=V(0,1.87,.03)
for s,o in((-1,3),(1,6)):
    J[o]=V(.2*s,1.54,0); J[o+1],J[o+2]=ik(J[o],J[o]+V(.72*s,-.69,.0)*.705,.37,V(.7*s,-.7,-.4))
for s,k,f in((-1,9,10),(1,11,14)): J[k],J[f]=ik(V(.09*s,.98,0),V(.115*s,.05,0),.49,V(0,.1,1))
J[12]=J[5]-V(0,0,.2); J[13]=J[5]+V(0,0,1.5)
PEL,CH,HD,UAR,FAR,HR,UAL,FAL,HL,THR,SHR,FTR,THL,SHL,FTL,TAIL,PONY,TAIL2=range(18)
SEG={PEL:(V(0,.9,0),V(0,1.06,0)),CH:(V(0,1.2,0),V(0,1.52,0)),HD:(V(0,1.75,0),V(0,2.0,0)),
 UAR:(J[3],J[4]),FAR:(J[4],J[5]),HR:(J[5],J[5]+V(-.06,-.06,0)),UAL:(J[6],J[7]),FAL:(J[7],J[8]),HL:(J[8],J[8]+V(.06,-.06,0)),
 THR:(V(-.09,.98,0),J[9]),SHR:(J[9],J[10]),FTR:(J[10],J[10]+V(0,-.03,.12)),THL:(V(.09,.98,0),J[11]),SHL:(J[11],J[14]),FTL:(J[14],J[14]+V(0,-.03,.12))}
def dseg(p,b):
    a,c=SEG[b]; d=c-a; t=np.clip(np.dot(p-a,d)/max(1e-9,np.dot(d,d)),0,1); return np.linalg.norm(p-a-d*t)
def near(*bones,p=5):
    """Bobot menurut kedekatan ke ruas tulang yang diizinkan."""
    def f(q):
        w={b:1/(dseg(q,b)+.012)**p for b in bones}; return w
    return f
def only(b): return lambda q:{b:1}
def spine(q):
    t=sst(1.02,1.3,q[1]); return {PEL:1-t,CH:t}
def arm(s,hand=False):
    U,F,H,SH,EL,WR=(UAR,FAR,HR,3,4,5) if s<0 else (UAL,FAL,HL,6,7,8)
    d1=nrm(J[EL]-J[SH]); d2=nrm(J[WR]-J[EL])
    def f(q):
        a=sst(-.07,.09,np.dot(q-J[SH],d1)); e=sst(-.07,.07,np.dot(q-J[EL],nrm(d1+d2))); w={CH:1-a,U:a*(1-e),F:a*e}
        if hand: h=sst(-.03,.03,np.dot(q-J[WR],d2)); w[F]*=1-h; w[H]=a*e*h
        return w
    return f
def leg(s,foot=False,pel=1):
    T,S,F,K,A=(THR,SHR,FTR,9,10) if s<0 else (THL,SHL,FTL,11,14)
    def f(q):
        a=1-sst(.84,1.04,q[1]) if pel else 1; k=1-sst(J[K][1]-.08,J[K][1]+.08,q[1]); w={PEL:1-a,T:a*(1-k),S:a*k}
        if foot: h=1-sst(.07,.15,q[1]); w[S]*=1-h; w[F]=a*k*h
        return w
    return f
def hx(s):
    s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))
class Model:
    def __init__(m,name): m.name=name; m.parts=[]; random.seed(7)
    def add(m,v,f,col,wt,sub=0,ao=1,out=1,ang=42,solid=0,flip=None,closed=True,gl=0):
        """v titik, f sisi, col warna '#rrggbb' atau fungsi(titik tengah sisi)."""
        me=bpy.data.meshes.new('t'); me.from_pydata([(p[0],-p[2],p[1]) for p in v],[],[list(q) for q in f]); ob=bpy.data.objects.new('t',me); bpy.context.collection.objects.link(ob)
        if solid: a=ob.modifiers.new('s','SOLIDIFY'); a.thickness=solid; a.offset=0
        if sub: a=ob.modifiers.new('u','SUBSURF'); a.levels=sub
        g=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        P=np.array([(q.co[0],q.co[2],-q.co[1]) for q in g.vertices]); F=[tuple(q.vertices) for q in g.polygons]
        bpy.data.objects.remove(ob); 
        if closed:
            vol=0
            for q in F:
                for i in range(1,len(q)-1): vol+=np.dot(P[q[0]],np.cross(P[q[i]],P[q[i+1]]))
            if vol<0: F=[q[::-1] for q in F]
        if flip: F=[q[::-1] for q in F]
        c=[hx(col) if isinstance(col,str) else hx(col(P[list(q)].mean(0))) for q in F]
        m.parts.append(dict(P=P,F=F,c=c,w=[wt(p) for p in P],ao=ao,out=out,ang=ang,gl=gl)); return m.parts[-1]
    # ---------- pembentuk ----------
    def loft(m,path,rad,col,wt,n=10,side=V(1,0,0),cap=1,pw=2,mod=None,**k):
        """Tabung mengikuti path. rad: [(a,b)] jari-jari tiap ruas; a searah side. pw>2 = makin kotak."""
        path=[np.array(p,float) for p in path]; v=[]; f=[]; N=len(path)
        for i,p in enumerate(path):
            t=nrm(path[min(N-1,i+1)]-path[max(0,i-1)]); a=nrm(side-t*np.dot(side,t)); b=np.cross(t,a); r=rad[i] if isinstance(rad[i],(tuple,list)) else (rad[i],rad[i])
            for j in range(n):
                u=j/n*2*PI; c,s=cos(u),sin(u); q=(abs(c)**pw+abs(s)**pw)**(-1/pw); z=mod(i/(N-1),u) if mod else 1
                v.append(p+a*c*q*r[0]*z+b*s*q*r[1]*z)
        for i in range(N-1):
            for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        if cap: f.append(tuple(range(n))[::-1]); f.append(tuple((N-1)*n+j for j in range(n)))
        return m.add(v,f,col,wt,**k)
    def sheet(m,fn,nu,nv,col,wt,solid=.014,**k):
        v=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)]; w=nu+1
        f=[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(nv) for i in range(nu)]
        return m.add(v,f,col,wt,solid=solid,**k)
    def box(m,c,sz,col,wt,ax=None,bev=.25,**k):
        """Kotak membulat. ax: tiga sumbu."""
        ax=ax or (V(1,0,0),V(0,1,0),V(0,0,1)); c=np.array(c,float); y=ax[1]; h=sz[1]/2; b=min(sz)*bev
        return m.loft([c-y*h,c-y*(h-b),c+y*(h-b),c+y*h],[(sz[0]/2-b,sz[2]/2-b),(sz[0]/2,sz[2]/2),(sz[0]/2,sz[2]/2),(sz[0]/2-b,sz[2]/2-b)],col,wt,n=8,side=ax[0],pw=5,**k)
    def ball(m,c,r,col,wt,nu=12,nv=8,fn=None,**k):
        v=[];f=[];r=r if isinstance(r,(tuple,list)) else (r,r,r)
        for j in range(nv+1):
            t=j/nv*PI
            for i in range(nu):
                u=i/nu*2*PI; q=V(sin(t)*sin(u),cos(t),sin(t)*cos(u)); q=fn(q) if fn else q; v.append(np.array(c)+q*np.array(r))
        for j in range(nv):
            for i in range(nu):
                a,b,d,e=j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i
                f.append((a,e,d) if j==0 else (a,e,b) if j==nv-1 else (a,e,d,b))
        # rapatkan kutub
        v=[q for q in v]; 
        for i in range(1,nu): pass
        mp=list(range(len(v)))
        for i in range(nu): mp[i]=0; mp[nv*nu+i]=nv*nu
        f=[tuple(dict.fromkeys(mp[x] for x in q)) for q in f]; f=[q for q in f if len(q)>2]
        used=sorted({x for q in f for x in q}); re={x:i for i,x in enumerate(used)}
        return m.add([v[x] for x in used],[tuple(re[x] for x in q) for q in f],col,wt,**k)
    def lock(m,pts,w,th,col,wt,side,seg=5,**k):
        """Helai rambut/ikat: melengkung lewat titik kendali dan meruncing."""
        P=[np.array(p,float) for p in pts]; path=[]; 
        for i in range(seg+1):
            t=i/seg; Q=P
            while len(Q)>1: Q=[Q[j]*(1-t)+Q[j+1]*t for j in range(len(Q)-1)]
            path.append(Q[0])
        prof=[.55+.45*sin(min(1,i/seg*2.2)*PI/2) if i/seg<.45 else max(.03,(1-(i/seg-.45)/.55)**.8) for i in range(seg+1)]
        return m.loft(path,[(w*p,th*p) for p in prof],col,wt,n=k.pop('n',5),side=side,**k)
    def surf(m,idx):
        P=[];F=[]
        for i in idx:
            o=len(P); P+=[Vector(q) for q in m.parts[i]['P']]; F+=[tuple(x+o for x in q) for q in m.parts[i]['F']]
        return BVHTree.FromPolygons(P,F)
    def decal(m,tree,poly,off,col,wt):
        """Gambar datar (x,y) yang ditempel ke permukaan dari depan."""
        c=np.mean(poly,axis=0); pts=[c]+[c+(np.array(p)-c)*k for k in(.5,1) for p in poly]; n=len(poly); v=[]
        for p in pts:
            h=tree.ray_cast(Vector((p[0],p[1],1)),Vector((0,0,-1)))[0]; v.append(V(p[0],p[1],(h.z if h else .0)+off))
        f=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)]
        nz=np.cross(v[1]-v[0],v[2]-v[0])[2]; f=f if nz>0 else [q[::-1] for q in f]
        return m.add(v,f,col,wt,ao=0,out=0,closed=False)
    # ---------- selesai: bayangan sudut, normal, ekspor ----------
    def bake(m):
        rnd=random.Random(3); dirs=[]
        for i in range(40):
            y=1-(i+.5)/40; r=math.sqrt(1-y*y); a=i*2.399963; dirs.append(V(r*cos(a),y,r*sin(a)))
        tree=m.surf([i for i,p in enumerate(m.parts) if p['ao']]); m.vb=[]; m.ix=[]; seen={}
        tot=0
        for pi,p in enumerate(m.parts):
            P,F=p['P'],p['F']; fn=[]; adj=[[] for _ in P]
            for fi,q in enumerate(F):
                n=sum((np.cross(P[q[i]]-P[q[0]],P[q[i+1]]-P[q[0]]) for i in range(1,len(q)-1)),V(0,0,0)); fn.append(n)
                for x in q: adj[x].append(fi)
            un=[nrm(n) for n in fn]; ca=cos(math.radians(p['ang'])); ao=[1]*len(P); sm=[nrm(sum((fn[a] for a in ad),V(0,0,0))) if ad else V(0,1,0) for ad in adj]
            if p['ao']:
                for i,q in enumerate(P):
                    n=sm[i]; t=nrm(np.cross(n,V(0,1,0) if abs(n[1])<.9 else V(1,0,0))); b=np.cross(n,t); o=Vector(q+n*.006); h=0
                    for d in dirs:
                        w=t*d[0]+n*d[1]+b*d[2]; x=tree.ray_cast(o,Vector(w),.32)
                        if x[0] is not None: h+=(1-x[3]/.32)*d[1]
                    ao[i]=max(0,1-h/11)
            for fi,q in enumerate(F):
                ids=[]
                for x in q:
                    n=nrm(sum((fn[a] for a in adj[x] if np.dot(un[a],un[fi])>ca),V(0,0,0))); c=p['c'][fi]; k=.42+.58*ao[x]; c=(c[0]*k,c[1]*(k*.97),c[2]*min(1,k*1.06))
                    w=sorted(((b,z) for b,z in p['w'][x].items() if z>1e-3),key=lambda t:-t[1])[:4]; s=sum(z for _,z in w); w=[(b,z/s) for b,z in w]+[(0,0)]*(4-len(w))
                    wi=[round(z*255) for _,z in w]; wi[0]+=255-sum(wi)
                    key=(pi,x,tuple(np.round(n*24).astype(int)),tuple(round(v*255) for v in c))
                    if key not in seen: seen[key]=len(m.vb); m.vb.append((P[x],n,sm[x],[min(255,max(0,round(v*255))) for v in c]+[round(255*p['out'])],[b for b,_ in w],wi,p['gl']))
                    ids.append(seen[key])
                for i in range(1,len(q)-1): m.ix+=[ids[0],ids[i],ids[i+1]]; tot+=1
        print('MODEL',m.name,'titik',len(m.vb),'segitiga',tot)
    def data(m):
        n=len(m.vb); K=8000; b=lambda a,t:base64.b64encode(np.array(a,dtype=t).tobytes()).decode()
        return dict(n=n,k=K,p=b([[round(c*K) for c in v[0]]+[0] for v in m.vb],'<i2'),no=b([[round(c*127) for c in v[1]]+[0] for v in m.vb],'i1'),ol=b([[round(c*127) for c in v[2]]+[round(v[6]*127)] for v in m.vb],'i1'),
          c=b([v[3] for v in m.vb],'u1'),b=b([v[4] for v in m.vb],'u1'),w=b([v[5] for v in m.vb],'u1'),i=b(m.ix,'<u2'),J=[[round(float(c),5) for c in j] for j in J])
    def render(m,out,views):
        """Gambar cek cepat dengan Workbench."""
        me=bpy.data.meshes.new(m.name); me.from_pydata([(v[0][0],-v[0][2],v[0][1]) for v in m.vb],[],[m.ix[i:i+3] for i in range(0,len(m.ix),3)]); at=me.color_attributes.new('Col','BYTE_COLOR','POINT')
        for i,v in enumerate(m.vb): at.data[i].color_srgb=[c/255 for c in v[3][:3]]+[1]
        for q in me.polygons: q.use_smooth=True
        me.normals_split_custom_set_from_vertices([(v[1][0],-v[1][2],v[1][1]) for v in m.vb]); ob=bpy.data.objects.new(m.name,me); bpy.context.collection.objects.link(ob)
        sc=bpy.context.scene; sc.render.engine='BLENDER_WORKBENCH'; sh=sc.display.shading; sh.light='STUDIO'; sh.color_type='VERTEX'; sh.show_object_outline=True; sh.show_shadows=False; sh.background_type='VIEWPORT'; sh.background_color=(.18,.2,.27)
        sc.view_settings.view_transform='Standard'; k9=sc.get('kotak',0); sc.render.resolution_x=600 if k9 else 620; sc.render.resolution_y=600 if k9 else 820; sh.light='FLAT' if k9==2 else 'STUDIO'; cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); bpy.context.collection.objects.link(co); sc.camera=co
        for k,(d,t,sz) in views.items():
            d=nrm(V(*d)); p=V(*t)+d*6; cd.type='ORTHO'; cd.ortho_scale=sz; co.location=(p[0],-p[2],p[1]); co.rotation_euler=Vector((-d[0],d[2],-d[1])).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=out+m.name+'-'+k+'.png'; bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(ob); bpy.data.objects.remove(co)
def potret(m,out):
    """Wajah untuk panel komik: warna datar, bayangan satu tingkat, garis tinta. Mata tepat di tengah."""
    sc=bpy.context.scene; sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'; R=[]
    for k in(1,2): # 1: berbayang, 2: warna datar
        sc['kotak']=k; m.render(out,{'potret':((.10,-.10,1),(0,1.863,.12),.66)}); im=bpy.data.images.load(out+m.name+'-potret.png',check_existing=False); w,h=im.size; R.append(np.array(im.pixels[:]).reshape(h,w,4)[::-1])
    del sc['kotak']; sc.render.film_transparent=False; sc.render.image_settings.color_mode='RGB'; A,B=R; al=B[...,3]; c=B[...,:3].copy(); L=A[...,:3].sum(2)/np.maximum(B[...,:3].sum(2),1e-3)
    for _ in range(3): L=(L+np.roll(L,1,0)+np.roll(L,-1,0)+np.roll(L,1,1)+np.roll(L,-1,1))/5
    t=np.median(L[al>.5])*.86; sh=np.where(L<t,1.,0.)[...,None]; c=c*(1-sh)+c*np.array([.58,.50,.66])*sh
    e=np.zeros((h,w)) # tepi warna dan tepi siluet
    for d in(1,2):
        for ax in(0,1): e=np.maximum(e,np.abs(np.roll(B[...,:3],d,ax)-np.roll(B[...,:3],-d,ax)).max(2)*1.6); e=np.maximum(e,np.abs(np.roll(al,d*2,ax)-np.roll(al,-d*2,ax))*1.5)
    e=np.clip((e-.18)*4,0,1)[...,None]; c=c*(1-e)+np.array([.045,.04,.06])*e; o=np.dstack([np.clip(c,0,1),np.maximum(al,e[...,0])]); q=bpy.data.images.new('p',w,h,alpha=True); q.pixels=o[::-1].ravel().tolist(); p=out+m.name+'-potret.png'; q.filepath_raw=p; q.file_format='PNG'; q.save()
    return 'data:image/png;base64,'+base64.b64encode(open(p,'rb').read()).decode()
VIEWS=dict(depan=((0,.12,1),(0,1.05,0),2.35),serong=((-.75,.35,.8),(0,1.05,0),2.35),belakang=((.5,.35,-1),(0,1.05,0),2.35),atas=((0,1.45,1),(0,1.1,0),2.35),wajah=((.25,.05,1),(0,1.8,0),.75))
