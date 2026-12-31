import json,numpy as np,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
for p in D.glob('*/manifest.json'):
 m=json.load(open(p));ids=m['atom_indices_1based'];s=ids['S']-1;c=ids['C4']-1
 def read(n):
  f=p.parent/n;v=[l.split() for l in f.read_text().splitlines()[2:]];return [x[0] for x in v],np.array([list(map(float,x[1:])) for x in v])
 e,r=read('reactant-complex.xyz');_,mid=read('addition-midpoint-guess.xyz');_,i=read('addition-intermediate.xyz')
 # Midpoint severe overlaps, retire from executable set.
 bad=p.parent/'addition-midpoint-guess.xyz';bad.rename(p.parent/'REJECTED-midpoint-overlap.xyz')
 # In reactant geometry, use mapped heavy atom graph connected components based on short bonds, no C4/S contact.
 nh=ids['O5']-1;N=len([x for x in e if x!='H']);h=[k for k,v in enumerate(e) if v=='H'];hd=np.argmin(np.linalg.norm(r[h,None,:]-r[None,:N,:],axis=2),axis=1);di=list(range(nh))+[k for k,o in zip(h,hd) if o<nh];ai=[k for k in range(len(e)) if k not in di]
 assert s in di and c in ai
 axis=r[s]-r[c];dist=np.linalg.norm(axis);axis/=dist
 chosen=[]
 for target in [3.1,2.9,2.7,2.5,2.35]:
  x=r.copy();x[di]+=(target-dist)*axis
  ds=np.linalg.norm(x[di,None,:]-x[None,ai,:],axis=2);lim=np.array([[1.65 if e[a]=='H' and e[b]=='H' else 1.85 if 'H' in (e[a],e[b]) else 2.65 for b in ai] for a in di]);lim[di.index(s),ai.index(c)]=1.65
  cl=float(np.min(ds-lim))
  if cl<0:continue
  f=p.parent/f'approach-SC-{target:.2f}A.xyz';f.write_text(f'{len(e)}\nRigid donor approach, geometry only, not a saddle; {target:.2f} A C4-S\n'+''.join(f'{a} {q[0]:.8f} {q[1]:.8f} {q[2]:.8f}\n' for a,q in zip(e,x)));chosen.append({'file':f.name,'SC_A':target,'nonbonded_clearance_A':cl})
 m['approach_seeds']=chosen
 m['rejected_midpoint_reason']='Linear interpolation switched atom directions and generated sub-0.19 Å minimum pair distances. DO NOT use rejected midpoint. Use rigid approach only, or omit TS guess.'
 m['intermediate_seed_limitations']='The generated sulfur cation forcefield advisory indicates unrecognized UFF charge state; do not trust forcefield energies. Intermediate geometry is only a trial seed and both S-H/C4-H ownership retained. Verify new stationary point before interpreting a pathway. Do not force an aromatic endpoint.'
 m['sha256']={f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in p.parent.glob('*.xyz')};p.write_text(json.dumps(m,indent=2))
 print(p.parent.name,chosen)
