import numpy as np,json,math,hashlib
from pathlib import Path
p=Path(__file__).resolve().parent;man=json.loads((p/'manifest.json').read_text())
def xyz(n):
 rows=[l.split() for l in (p/n).read_text().splitlines()[2:]];return [r[0] for r in rows],np.array([[float(v) for v in r[1:4]] for r in rows])
ci=[0,1]+list(range(13,24));di=list(range(2,13))+list(range(24,34));roles=['R','TS','P']
def rotated(x,deg):
 q=x.copy();a=math.radians(deg);u=(x[0]-x[1]);u/=np.linalg.norm(u);v=x[ci]-x[0]
 q[ci]=x[0]+v*math.cos(a)+np.cross(u,v)*math.sin(a)+np.outer(v@u,u)*(1-math.cos(a));q[[0,1]]=x[[0,1]];return q
def score(e,x,site):
 ds=[]
 for i in ci:
  for j in di:
   if i==1 and j==(2 if site=='C5' else 8):continue
   g='heavy' if e[i]!='H' and e[j]!='H' else 'mixed' if e[i]!='H' or e[j]!='H' else 'HH';d=float(np.linalg.norm(x[i]-x[j]));ds.append((g,d,i,j,max(0,{'heavy':2.35,'mixed':1.65,'HH':1.15}[g]-d)**2))
 return sum(a[-1] for a in ds), {g:min([(a[1],a[2],a[3]) for a in ds if a[0]==g]) for g in ['heavy','mixed','HH']}
man['rows']=[r for r in man['rows'] if r['variant']==0]
for site in ['C5','C2']:
 inp={r:xyz(f'{site}-{r}.xyz') for r in roles};candidates=[]
 for phi in range(60,301,15):
  sc=[score(e,rotated(x,phi),site) for e,x in inp.values()]
  candidates.append((sum(a[0] for a in sc),-min(a[1]['heavy'][0] for a in sc),phi))
 pen,_,phi=min(candidates)
 for role,(e,x) in inp.items():
  q=rotated(x,phi);s,d=score(e,q,site);file=f'{site}-{role}-alt.xyz'
  txt='34\n'+f'{site} {role} cysteine rotated orientation sensitivity; neutral singlet; unvalidated seed\n'+''.join(f'{el:2s} {v[0]: .8f} {v[1]: .8f} {v[2]: .8f}\n' for el,v in zip(e,q));(p/file).write_text(txt)
  r=dict(next(r for r in man['rows'] if r['route']==site and r['role']==role and r['variant']==0));r.update(file=file,sha256=hashlib.sha256(txt.encode()).hexdigest(),variant=1,rotation_from_primary_degrees=phi,phi_degrees=(r['phi_degrees']+phi)%360,cross_clash_penalty=s,min_cross_fragment_distances_A_nonreactive=d,geometry_status='unoptimized orientation sensitivity; only run if clash penalty acceptable; distances here are global indices')
  man['rows'].append(r)
 print(site,'orientation sensitivity',phi,'combined penalty',pen)
(p/'manifest.json').write_text(json.dumps(man,indent=2))
