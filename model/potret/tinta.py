# alat gambar tinta: garis tebal-tipis, helai rambut, bidang warna -> SVG
import math
def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def cr(P,closed=False,n=8):
    """Catmull-Rom; titik yang diulang dua kali menjadi sudut tajam"""
    if closed: P=[P[-1]]+list(P)+[P[0],P[1]]
    else: P=[P[0]]+list(P)+[P[-1]]
    o=[]
    for a,b,c,d in zip(P,P[1:],P[2:],P[3:]):
        if b==c: continue
        for i in range(n):
            t=i/n; o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in(0,1)))
    if not closed: o.append(P[-2])
    return o
class Kertas:
    def __init__(s,nama='k'): s.nama=nama; s.o=[]; s.defs=[]; s.n=0
    def poly(s,P,c,extra=''): s.o.append(f'<path d="M{"L".join(f(x)+" "+f(y) for x,y in P)}Z" fill="{c}"{extra}/>')
    def bidang(s,P,c,line=0,ink='#120d14',extra=''):
        s.poly(cr(P,True),c,(f' stroke="{ink}" stroke-width="{line}" stroke-linejoin="round"' if line else '')+extra)
    def garis(s,P,w=6,c='#120d14',a=0,b=0,peak=.45):
        """garis tinta: tipis di ujung, paling tebal di 'peak'"""
        Q=cr(P); L=[0]
        for p,q in zip(Q,Q[1:]): L.append(L[-1]+math.dist(p,q))
        A=[];B=[]
        for i,(x,y) in enumerate(Q):
            t=L[i]/L[-1]; k=t/peak if t<peak else (1-t)/(1-peak); e=a if t<peak else b; h=w/2*(e+(1-e)*math.sin(max(0,min(1,k))*math.pi/2))
            p,q=Q[max(0,i-1)],Q[min(len(Q)-1,i+1)]; d=math.dist(p,q) or 1; nx,ny=-(q[1]-p[1])/d,(q[0]-p[0])/d; A.append((x+nx*h,y+ny*h)); B.append((x-nx*h,y-ny*h))
        s.poly(A+B[::-1],c)
    def helai(s,a,b,tip,bend,c,line=5,ink='#120d14',hi=None):
        """helai rambut: akar a-b, ujung tip, lengkung bend"""
        def side(p,k):
            m=((p[0]+tip[0])/2,(p[1]+tip[1])/2); dx,dy=tip[0]-p[0],tip[1]-p[1]; q=(m[0]-dy*k,m[1]+dx*k); return [tuple((1-t)**2*p[i]+2*t*(1-t)*q[i]+t*t*tip[i] for i in(0,1)) for t in[j/10 for j in range(11)]]
        A=side(a,bend); B=side(b,bend); s.poly(A+B[::-1],c,f' stroke="{ink}" stroke-width="{line}" stroke-linejoin="round"' if line else '')
        if hi: # kilap: irisan tipis di dalam helai
            u,v,col=hi; k=[A[j] for j in range(11) if u<=j/10<=v]; m=[tuple(A[j][i]+(B[j][i]-A[j][i])*.42*math.sin((j/10-u)/(v-u)*math.pi) for i in(0,1)) for j in range(11) if u<=j/10<=v]; s.poly(k+m[::-1],col)
    def grup(s,clip=None,tr=None):
        a=''
        if clip: s.n+=1; i=f'{s.nama}{s.n}'; s.defs.append(f'<clipPath id="{i}"><path d="M{"L".join(f(x)+" "+f(y) for x,y in clip)}Z"/></clipPath>'); a+=f' clip-path="url(#{i})"'
        if tr: a+=f' transform="{tr}"'
        s.o.append(f'<g{a}>')
    def tutup(s): s.o.append('</g>')
    def svg(s,box='0 0 600 600',bg=''): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}"><defs>{"".join(s.defs)}</defs>{bg}{"".join(s.o)}</svg>'
    def isi(s): return f'<defs>{"".join(s.defs)}</defs>{"".join(s.o)}'
