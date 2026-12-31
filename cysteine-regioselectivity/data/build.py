import numpy as np,json,math,hashlib
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem
p=Path(__file__).resolve().parent/'source-archive'
out=Path(__file__).resolve().parent
man=json.loads((p/'manifest.json').read_text()); maps={'C5':list(range(26)), 'C2':[0,1,8,7,3,4,5,6,2,11,12,9,10,13,14,15,25,24,17,18,19,20,21,22,23,16]}
sites={}
for label,key in [('C5','DAQ_MeS_C5_validated'),('C2','DAQ_MeS_C2_validated')]:
 site=sites[label]={}
 for role,row in zip(man['path_cases'][key]['roles'],man['path_cases'][key]['rows']):
  src=p/row['path'];raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256']
  lines=raw.decode().splitlines()[2:];e=[x.split()[0] for x in lines];xyz=np.array([[float(v) for v in x.split()[1:4]] for x in lines]);idx=maps[label]
  e=[e[i] for i in idx];xyz=xyz[idx];site[role]=(xyz,e,row)
assert sites['C5']['R'][1]==sites['C2']['R'][1]
smiles='[NH3+][C@@H](C[S-])C(=O)[O-]'
m=Chem.AddHs(Chem.MolFromSmiles(smiles));assert Chem.FindMolChiralCenters(Chem.RemoveHs(m))==[(1,'R')]
par=AllChem.ETKDGv3();par.randomSeed=20261231;par.pruneRmsThresh=.15;par.numThreads=1
ids=list(AllChem.EmbedMultipleConfs(m,numConfs=32,params=par))
mm=AllChem.MMFFOptimizeMoleculeConfs(m,numThreads=1,maxIters=300,mmffVariant='MMFF94s')
csym=[m.GetAtomWithIdx(i).GetSymbol() for i in range(m.GetNumAtoms())]
# Preserve archived DAQ coordinates byte-equivalently to 8 decimals. Cys atom order separately tracked.
# Output order: Cys beta, sulfur, DAQ heavy atoms in S5 canonical order 2:13, Cys N,Calpha,Ccarb,O,O, cysteine H's, DAQ H's.
cyorder=[2,3,0,1,4,5,6,7,8,9,10,11,12]
daqorder=list(range(2,13))+list(range(16,26))
output_e=[csym[i] for i in cyorder[:2]]+[sites['C5']['R'][1][i] for i in daqorder[:11]]+[csym[i] for i in cyorder[2:]]+[sites['C5']['R'][1][i] for i in daqorder[11:]]
def unit(v):return v/np.linalg.norm(v)
def frame(u,v):
 u=unit(u); v=unit(v-u*np.dot(u,v));w=np.cross(u,v);return np.array([u,v,w]).T
def transform(x,ref,phi,label):
 # Cys S->Cbeta axis, secondary Cbeta->Calpha; destination S->Cbeta (archive) and S->attack carbon projected perpendicular.
 src=frame(x[2]-x[3],x[1]-x[2]); atac=2 if label=='C5' else 8
 dest=frame(ref[0]-ref[1],ref[atac]-ref[1]);a=math.radians(phi)
 rot=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]])
 q=(x-x[2])@src@rot.T@dest.T+ref[0];q[2]=ref[0];q[3]=ref[1]
 return q
def contacts(cys,ref,label):
 dists=np.linalg.norm(cys[:,None,:]-ref[daqorder][None,:,:],axis=2);target=2 if label=='C5' else 8
 hh=[];heavy=[];mh=[];pen=0
 for i in range(len(cys)):
  for j,jj in enumerate(daqorder):
   if i==3 and jj==target:continue
   a,b=csym[i],sites[label]['R'][1][jj];d=dists[i,j]
   cutoff=2.35 if a!='H' and b!='H' else 1.65 if a!='H' or b!='H' else 1.15
   pen+=max(0,cutoff-d)**2
   (heavy if a!='H' and b!='H' else mh if a!='H' or b!='H' else hh).append((float(d),i,jj))
 return pen, {'heavy':min(heavy),'mixed':min(mh),'HH':min(hh)}
# Find low-clash rotation for each route across all three frames, same conformer in both positional lanes.
candidates=[]
for cid,(status,energy) in zip(ids,mm):
 if status!=0:continue
 x=np.asarray(m.GetConformer(cid).GetPositions())
 scores={}
 for label in sites:
  vals=[]
  for phi in range(0,360,15):
   frames=[contacts(transform(x,ref,phi,label),ref,label) for ref,e,row in sites[label].values()]
   total=sum(z[0] for z in frames)
   mingap=min(z[1]['heavy'][0] for z in frames)
   vals.append((total,-mingap,phi))
  scores[label]=min(vals)
 candidates.append((sum(z[0] for z in scores.values()),sum(z[1] for z in scores.values()),float(energy),cid,scores))
candidates.sort()
assert candidates
# Prefer a single common conformer and no initial collisions; second conformer only as an optional sensitivity.
chosen=candidates[:2]
manifest={'title':'Matched actual L-cysteine thiolate C5/C2 dopamine-quinone first-addition seeds','inputs_only':True,'method':'RDKit ETKDGv3 seed 20261231, MMFF94s isolated topology conformer, rigid graft; no quantum calculations or true TS validation. Archived R/TS/P MeS templates retained exactly for DAQ and anchor S/Cbeta coordinates. Cys orientation chosen through 15-degree torsion scan with all-frame cross-fragment clash penalty. These are generated starting guesses, not verified minima or transition states. Both lanes use the same cysteine conformer (orientation may differ).','smiles_cysteine':smiles,'charge':0,'multiplicity':1,'dopamine_microstate':'protonated DAQ primary amine (+1), archived template','cysteine_microstate':'L-cysteine thiolate with NH3+ and COO- (net -1), prereactive thiolate; not dominant neutral thiol population; pH/solvent must be addressed in subsequent energetics','formula':'C11H16N2O4S','electron_count':144,'atom_order_0based':{'Cys_beta':0,'S':1,'DAQ_C5':2,'DAQ_C2':8,'DAQ_N':7,'DAQ_O_C3':10,'DAQ_O_C4':12,'Cys_N':13,'Cys_alpha':14,'Cys_carboxyl':15,'Cys_O':16,'Cys_O2':17,'Cys_H_indices':list(range(18,24)),'DAQ_H_attached_C5':24,'DAQ_H_attached_C2':33},'source_repo':man['repo'],'source_commit':man['commit'],'source_canonicalization':maps,'rows':[],'caveats':['First addition is sigma-adduct/quinolate addition endpoint and keeps the original ring C-H; do not identify as final 5-S/2-S-cysteinyl dopamine catechol.','Proton transfer/aromatization, thiol versus thiolate equilibria, and water-assisted channels are separate elementary steps. A matched endpoint/proton inventory is needed before subsequent proton-transfer TS search.','No solvent, entropy, standard state, or ensemble included in these geometries. Thiolate fraction matters. A gas optimization can collapse zwitterionic states.','Archived surrogate TS proof does not transfer to actual cysteine; verify Hessian and connected endpoints. Cys orientation is clash-screened, not optimized in complex.','C5 and C2 starting complexes should be evaluated against a common separated reference if comparing regioselectivity, not solely a local barrier from differently stabilized encounter complexes.']}
for variant,(pen,gap,energy,cid,scores) in enumerate(chosen):
 x=np.asarray(m.GetConformer(cid).GetPositions())
 for label in sites:
  phi=scores[label][2]
  for role,(ref,e,row) in sites[label].items():
   q=transform(x,ref,phi,label)
   allxyz=np.vstack((q[cyorder[:2]],ref[daqorder[:11]],q[cyorder[2:]],ref[daqorder[11:]]))
   assert len(allxyz)==34
   assert np.max(np.abs(allxyz[[0,1]]-ref[[0,1]]))==0
   assert np.max(np.abs(allxyz[2:13]-ref[2:13]))==0
   assert np.max(np.abs(allxyz[24:]-ref[16:]))==0
   penalty,d=contacts(q,ref,label);atac=2 if label=='C5' else 8
   name=f'{label}-{role}' + ('' if variant==0 else '-alt')
   path=out/(name+'.xyz')
   txt='34\n'+f'{label} {role} cysteine graft; neutral singlet; unvalidated generated seed\n'+''.join(f'{el:2s} {v[0]: .8f} {v[1]: .8f} {v[2]: .8f}\n' for el,v in zip(output_e,allxyz))
   path.write_text(txt)
   manifest['rows'].append({'file':path.name,'route':label,'role':role,'variant':variant,'source':row['source'],'source_sha256':row['sha256'],'sha256':hashlib.sha256(txt.encode()).hexdigest(),'charge':0,'multiplicity':1,'natoms':34,'cys_conformer_id':int(cid),'cys_mmff94s_energy':float(energy),'phi_degrees':phi,'cross_clash_penalty':float(penalty),'min_cross_fragment_distances_A_nonreactive':d,'target_S_C_A':float(np.linalg.norm(allxyz[1]-allxyz[atac])),'geometry_status':'unoptimized clash-screened starting guess'})
(out/'manifest.json').write_text(json.dumps(manifest,indent=2))
print('confs',len(candidates),'chosen',chosen)
for r in manifest['rows']:print(r['file'], 'S-C',round(r['target_S_C_A'],3),'heavy',round(r['min_cross_fragment_distances_A_nonreactive']['heavy'][0],3),'mixed',round(r['min_cross_fragment_distances_A_nonreactive']['mixed'][0],3),'HH',round(r['min_cross_fragment_distances_A_nonreactive']['HH'][0],3),'penalty',round(r['cross_clash_penalty'],4))
