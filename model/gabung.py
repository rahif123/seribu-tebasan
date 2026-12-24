"""Gabungkan hasil/*.json menjadi karakter.js yang ringkas.
Tiap atribut disimpan sebagai selisih antar titik, dipisah per komponen dan per byte, lalu di-gzip. Dibaca kembali oleh bongkar() di index.html."""
import json,glob,os,base64,gzip,struct,sys
import numpy as np
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+'/potret')
import io; from PIL import Image; from piksel import SEMUA; from sprite import lembar
POTRET=dict(katana='ren',ganda='sayu',gao='gao',palu='goro') # gambar piksel untuk panel ultimate
def png(im): o=io.BytesIO(); im.save(o,'PNG',optimize=True); return 'data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()
T=dict(p='<i2',no='i1',ol='i1',c='u1',b='u1',w='u1',i='<u2'); head={}; body=[]
for f in sorted(glob.glob(D+'/hasil/*.json')):
    d=json.load(open(f)); k=os.path.basename(f)[:-5]; h=dict(J=d['J'])
    for a,t in T.items():
        x=np.frombuffer(base64.b64decode(d[a]),t).reshape(-1,1 if a=='i' else 4); h['i' if a=='i' else 'n']=len(x)
        u=x.astype(np.int64); u=np.diff(u,axis=0,prepend=0*u[:1]); u=u.astype('<u2' if '2' in t else 'u1')
        for c in range(u.shape[1]):
            b=u[:,c].copy(); body.append(b.tobytes() if b.dtype.itemsize==1 else (b&255).astype('u1').tobytes()+(b>>8).astype('u1').tobytes())
    if k in POTRET: l,a=lembar(POTRET[k]); h['px']=[png(Image.fromarray(SEMUA[POTRET[k]]().a)),png(l),png(a)]
    head[k]=h
j=json.dumps(head,separators=(',',':')).encode(); z=gzip.compress(struct.pack('<I',len(j))+j+b''.join(body),9,mtime=0); p=os.path.join(D,'..','karakter.js')
open(p,'w').write('/* Dibuat otomatis oleh model/karakter.py dan gabung.py */window.MODEL64="'+base64.b64encode(z).decode()+'"'); print(len(head),'model, gzip',len(z)//1024,'KB, berkas',os.path.getsize(p)//1024,'KB')
