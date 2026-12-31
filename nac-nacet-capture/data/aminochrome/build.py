from pathlib import Path
import json,hashlib,collections,math
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem
D=Path(__file__).resolve().parent;src=D/'source-archive';D.mkdir(parents=True,exist_ok=True)
M=json.load(open(src/'manifest.json'))['adduct_fate']['GFN2-xTB']['states'];acsm='O=[C:5]1[CH:4]=C2CCNC2=C[C:6]1=O';redsm='[OH:50][c:5]1[cH:4]c2CCNc2c[c:6]1[OH:60]'
donors={'NAC':'CC(=O)N[C@@H](C[SH:99])C(=O)[O-]','NACET':'CC(=O)N[C@@H](C[SH:99])C(=O)OCC'}
def load(path):
 l=path.read_text().splitlines();a=[v.split() for v in l[2:] if v.strip()];assert len(a)==int(l[0]);return [v[0] for v in a],np.array([list(map(float,v[1:])) for v in a])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(path,els,pos,comment):path.write_text(f'{len(els)}\n{comment}\n'+''.join(f'{e} {x:.8f} {y:.8f} {z:.8f}\n' for e,(x,y,z) in zip(els,pos)))
def atom(m,n):return next(a.GetIdx() for a in m.GetAtoms() if a.GetAtomMapNum()==n)
def adjust(m,i,h,q):
 a=m.GetAtomWithIdx(i);a.SetNumExplicitHs(h);a.SetFormalCharge(q);a.SetNoImplicit(True)
def fit(x,y):
 x0=x.mean(0);y0=y.mean(0);u,s,vt=np.linalg.svd((x-x0).T@(y-y0));a=u@vt
 if np.linalg.det(a)<0:u[:,-1]*=-1;a=u@vt
 return a,x0,y0
def apply(x,t):
 a,x0,y0=t;return (x-x0)@a+y0
def source(key):
 rec=M[key];p=src/rec['file'];assert sha(p)==rec['sha256'];return p,load(p),rec
def make(name,thiolate):
 ds=Chem.RWMol(Chem.MolFromSmiles(donors[name]));s0=atom(ds,99)
 if thiolate:adjust(ds,s0,0,-1)
 Chem.SanitizeMol(ds);ds=ds.GetMol()
 ac=Chem.MolFromSmiles(acsm);nh=ds.GetNumAtoms();c4=nh+atom(ac,4)
 react=Chem.CombineMols(ds,ac);rm=Chem.AddHs(react)
 im=Chem.RWMol(react);adjust(im,s0,0 if thiolate else 1,0 if thiolate else 1);im.AddBond(s0,c4,Chem.BondType.SINGLE)
 # C4 keeps its original H; conjugated pi shift to carbonyl O6, not a catechol.
 for i,j,b in [(2,3,1),(3,7,2),(7,8,1),(8,9,2),(9,10,1)]:
  im.GetBondBetweenAtoms(nh+i,nh+j).SetBondType(Chem.BondType.DOUBLE if b==2 else Chem.BondType.SINGLE)
 adjust(im,nh+10,0,-1)
 Chem.SanitizeMol(im);im=Chem.AddHs(im.GetMol())
 assert [a.GetSymbol() for a in rm.GetAtoms()]==[a.GetSymbol() for a in im.GetAtoms()]
 assert Chem.GetFormalCharge(rm)==Chem.GetFormalCharge(im)
 q=Chem.GetFormalCharge(rm);assert q in (-1,0)
 acp,(ace,acx),acmeta=source('AC');dk=name+('_Sminus' if thiolate else '');dp,(de,dx),dm=source(dk)
 redkey=name+('_red_O6' if thiolate else '_red');pp,(pe,px),pm=source(redkey)
 rmels=[a.GetSymbol() for a in rm.GetAtoms()]
 dmH=Chem.AddHs(ds);acH=Chem.AddHs(ac)
 assert de==[a.GetSymbol() for a in dmH.GetAtoms()] and ace==[a.GetSymbol() for a in acH.GetAtoms()]
 # Product exact atom order is donor heavy then AC heavy; H ordering remapped by connected owner.
 prod=Chem.RWMol(Chem.CombineMols(Chem.MolFromSmiles(donors[name]),Chem.MolFromSmiles(redsm)));adjust(prod,s0,0,0);adjust(prod,c4,0,0);prod.AddBond(s0,c4,Chem.BondType.SINGLE)
 if thiolate:adjust(prod,nh+10,0,-1)
 Chem.SanitizeMol(prod);prod=Chem.AddHs(prod.GetMol())
 assert pe==[a.GetSymbol() for a in prod.GetAtoms()]
 def own(m):return {i:[n.GetIdx() for n in a.GetNeighbors() if n.GetSymbol()=='H'] for i,a in enumerate(m.GetAtoms()) if a.GetSymbol()!='H'}
 N=react.GetNumAtoms();od=own(dmH);oa=own(acH);orr=own(rm);op=own(prod)
 # All endpoint atoms mapped by explicit heavy owner; two H labels moved only in final aromatic endpoint.
 aordered=np.empty((rm.GetNumAtoms(),3));aordered[:nh]=dx[:nh];aordered[nh:N]=acx[:ac.GetNumAtoms()]
 for i in range(N):
  local=od[i] if i<nh else oa[i-nh];arr=dx if i<nh else acx
  for h,j in zip(orr[i],local):aordered[h]=arr[j]
 prod_order=list(range(N))+[-1]*(rm.GetNumAtoms()-N);extras=[];missing=[]
 for i in range(N):
  for h,j in zip(orr[i],op[i]):prod_order[h]=j
  missing+=orr[i][len(op[i]):];extras+=op[i][len(orr[i]):]
 assert len(missing)==len(extras)==(1 if thiolate else 2)
 # Explicit chosen atom mapping: incoming thiol H to O5; original C4-H to O6. Thiolate leaves O6 deprotonated and C4 H goes O5.
 if thiolate:prod_order[orr[c4][0]]=op[nh][0]
 else:prod_order[orr[s0][0]]=op[nh][0];prod_order[orr[c4][0]]=op[nh+10][0]
 assert sorted(prod_order)==list(range(len(pe)))
 pordered=px[prod_order]
 # Candidate intermediate starts generated from chemically explicit graph, not archived or optimized electronic stationary point.
 par=AllChem.ETKDGv3();par.randomSeed=391171;par.numThreads=1
 confs=AllChem.EmbedMultipleConfs(im,numConfs=8,params=par);assert len(confs)
 best=None
 for c in confs:
  if AllChem.MMFFHasAllMoleculeParams(im):res=AllChem.MMFFOptimizeMolecule(im,confId=c,maxIters=500,mmffVariant='MMFF94s')
  else:res=AllChem.UFFOptimizeMolecule(im,confId=c,maxIters=500)
  x=im.GetConformer(c).GetPositions();y=apply(x,fit(x[nh:N],pordered[nh:N]));score=np.linalg.norm(y[:N]-pordered[:N])**2
  if best is None or score<best[0]:best=(score,y,res)
 _,ip,opt=best
 # Rigid-donor/acceptor encounter built by separate Kabsch alignment to intermediate, then translating along S-C approach.
 donoridx=list(range(nh))+[h for i in range(nh) for h in orr[i]]
 acidx=list(range(nh,N))+[h for i in range(nh,N) for h in orr[i]]
 base=aordered.copy();base[donoridx]=apply(base[donoridx],fit(base[:nh],ip[:nh]));base[acidx]=apply(base[acidx],fit(base[nh:N],ip[nh:N]))
 axis=(base[s0]-base[c4]);axis/=np.linalg.norm(axis)
 def rotmat(phi):
  x,y,z=axis;K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]]);return np.eye(3)*math.cos(phi)+(1-math.cos(phi))*np.outer(axis,axis)+math.sin(phi)*K
 candidates=[]
 for d in [3.3,3.5,3.7,3.9,4.1]:
  for phi in np.linspace(0,2*np.pi,36,endpoint=False):
   r=base.copy();r[donoridx]=(r[donoridx]-r[s0])@rotmat(phi).T+r[c4]+d*axis
   ds2=np.linalg.norm(r[donoridx,None,:]-r[None,acidx,:],axis=2);lims=np.array([[1.65 if rmels[i]=='H' and rmels[j]=='H' else 1.85 if 'H' in (rmels[i],rmels[j]) else 2.65 for j in acidx] for i in donoridx])
   clearance=np.min(ds2-lims)
   if clearance>=0:candidates.append((np.linalg.norm(r-ip),r,d,float(clearance),phi))
 assert candidates
 _,rp,d,clear,phi=min(candidates,key=lambda x:x[0])
 folder=D/(name+('_thiolate' if thiolate else '_SH'));folder.mkdir(exist_ok=True)
 for fn,p,info in [('donor-exact.xyz',dp,dm),('AC-exact.xyz',acp,acmeta),('aromatic-product-exact.xyz',pp,pm)]: (folder/fn).write_bytes(p.read_bytes())
 write(folder/'reactant-complex.xyz',rmels,rp,'Rigid aligned exact separated component geometries; encounter seed not a minimum')
 write(folder/'addition-intermediate.xyz',rmels,ip,'Generated explicit C4 sigma-adduct seed; C4 retains H; no proton transfer; not stationary')
 write(folder/'aromatic-product-remapped.xyz',rmels,pordered,'Exact archived final product coordinates permuted into common atom order; not direct elementary product')
 # R->I seed midpoint; flag only geometric interpolation, no TS.
 mid=(rp+ip)/2;write(folder/'addition-midpoint-guess.xyz',rmels,mid,'Unvalidated linear geometry guess; not TS; inspect/relax before saddle search')
 assert np.allclose(np.linalg.norm(rp[donoridx,None]-rp[None,donoridx],axis=2),np.linalg.norm(aordered[donoridx,None]-aordered[None,donoridx],axis=2))
 assert np.allclose(np.linalg.norm(rp[acidx,None]-rp[None,acidx],axis=2),np.linalg.norm(aordered[acidx,None]-aordered[None,acidx],axis=2))
 m={'charge':q,'multiplicity':1,'source_commit':json.load(open(src/'manifest.json'))['commit'],'reactant_graph':Chem.MolToSmiles(rm),'intermediate_graph':Chem.MolToSmiles(im),'element_counts':dict(collections.Counter(rmels)),'NAC_carboxylate_thiolate_excluded':'q=-2 not supported by requested range; not neutralized to evade gate','source_components':{dk:dm,'AC':acmeta,redkey:pm},'atom_indices_1based':{'S':s0+1,'C4':c4+1,'H_C4':orr[c4][0]+1,'H_S':None if thiolate else orr[s0][0]+1,'O5':nh+1,'O6':nh+11},'final_product_permutation_1based':[x+1 for x in prod_order],'distance_S_C4_A':{'encounter':float(np.linalg.norm(rp[s0]-rp[c4])),'addition_seed':float(np.linalg.norm(ip[s0]-ip[c4])),'midpoint':float(np.linalg.norm(mid[s0]-mid[c4])),'aromatic_end':float(np.linalg.norm(pordered[s0]-pordered[c4]))},'encounter_min_nonbonded_clearance_A':clear,'intermediate_forcefield_opt_status':opt,'interpretation':'Elementary addition seed retains attached H on C4, S-H stays on sulfur for thiol (sulfonium/enolate). Thiolate addition has no S-H. Aromatic catechol/phenolate endpoint requires subsequent proton transfer/rearomatization; no saddle or intermediate minimum proof. Rigid exact separated reactant geometries translated/rotated; generated intermediate seed uses MMFF/UFF geometry only. No solvent, no kinetic inference. Midpoint is optional unvalidated guess.'}
 m['sha256']={p.name:sha(p) for p in folder.glob('*.xyz')};(folder/'manifest.json').write_text(json.dumps(m,indent=2))
 print(folder.name,q,len(rmels),m['atom_indices_1based'],m['distance_S_C4_A'],clear)
 return folder.name
dirs=[make('NAC',False),make('NACET',False),make('NACET',True)]
(D/'manifest.json').write_text(json.dumps({'cases':dirs,'excluded_NAC_thiolate':'q=-2 outside supported request','note':'No explicit-water relay generated yet; stage S-C addition only, separate proton transfer path remains unresolved.'},indent=2))

