import numpy as np,json,math,hashlib
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem
p=Path(__file__).resolve().parent/'source-archive'
cys=Path(__file__).resolve().parent/'source-cys'
out=Path(__file__).resolve().parent
man=json.loads((p/'manifest.json').read_text()); maps={'C5':list(range(26)), 'C2':[0,1,8,7,3,4,5,6,2,11,12,9,10,13,14,15,25,24,17,18,19,20,21,22,23,16]}
def readxyz(txt):
 lines=[l.split() for l in txt.strip().splitlines()[2:]];return [l[0] for l in lines], np.array([[float(v) for v in l[1:4]] for l in lines])
sites={}
for label,key in [('C5','DAQ_MeS_C5_validated'),('C2','DAQ_MeS_C2_validated')]:
 site=sites[label]={}
 for role,row in zip(man['path_cases'][key]['roles'],man['path_cases'][key]['rows']):
  src=p/row['path'];raw=src.read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256']
  e,x=readxyz(raw.decode());idx=maps[label]
  site[role]=(x[idx],[e[i] for i in idx],row)
assert sites['C5']['R'][1]==sites['C2']['R'][1]
# Ionic microstate: NAC carboxylate and thiolate net -2, protonated DAQ +1 gives total -1, closed shell.
smiles='CC(=O)N[C@@H](C[S-])C(=O)[O-]'
m=Chem.AddHs(Chem.MolFromSmiles(smiles));assert Chem.FindMolChiralCenters(Chem.RemoveHs(m))==[(4,'R')]
par=AllChem.ETKDGv3();par.randomSeed=20261231;par.pruneRmsThresh=.12;par.numThreads=1
ids=list(AllChem.EmbedMultipleConfs(m,numConfs=48,params=par)); mm=AllChem.MMFFOptimizeMoleculeConfs(m,numThreads=1,maxIters=600,mmffVariant='MMFF94s')
sym=[a.GetSymbol() for a in m.GetAtoms()]
nacorder=[5,6,3,4,7,8,9,1,2,0,10,11,12,13,14,15,16]
daqorder=list(range(2,13))+list(range(16,26))
output_e=[sym[i] for i in nacorder[:2]]+[sites['C5']['R'][1][i] for i in daqorder[:11]]+[sym[i] for i in nacorder[2:]]+[sites['C5']['R'][1][i] for i in daqorder[11:]]
def unit(v):return v/np.linalg.norm(v)
def frame(u,v):
 u=unit(u);v=unit(v-u*np.dot(u,v));w=np.cross(u,v);return np.array([u,v,w]).T
def transform(x,ref,phi,label):
 source=frame(x[5]-x[6],x[4]-x[5]);atk=2 if label=='C5' else 8
 dest=frame(ref[0]-ref[1],ref[atk]-ref[1]);a=math.radians(phi)
 rot=np.array([[1,0,0],[0,math.cos(a),-math.sin(a)],[0,math.sin(a),math.cos(a)]])
 q=(x-x[5])@source@rot.T@dest.T+ref[0];q[5]=ref[0];q[6]=ref[1];return q
def contacts(q,ref,label):
 ds=np.linalg.norm(q[:,None,:]-ref[daqorder][None,:,:],axis=2);target=2 if label=='C5' else 8
 groups={k:[] for k in ['heavy','mixed','HH']};pen=0
 for i in range(len(q)):
  for j,jj in enumerate(daqorder):
   if i==6 and jj==target:continue
   a,b=sym[i],sites[label]['R'][1][jj];d=ds[i,j];g='heavy' if a!='H' and b!='H' else 'mixed' if a!='H' or b!='H' else 'HH'
   cutoff={'heavy':2.35,'mixed':1.65,'HH':1.15}[g];pen+=max(0,cutoff-d)**2;groups[g].append((float(d),i,jj))
 return float(pen),{k:min(v) for k,v in groups.items()}
def output(q,ref):
 return np.vstack((q[nacorder[:2]],ref[daqorder[:11]],q[nacorder[2:]],ref[daqorder[11:]]))
def select(sets):
 candidates=[]
 for cid,(status,E) in zip(ids,mm):
  if status:continue
  x=np.asarray(m.GetConformer(cid).GetPositions());scores={}
  for label in sets:
   vals=[]
   for phi in range(0,360,15):
    a=[contacts(transform(x,r,phi,label),r,label) for r,e,prov in sets[label].values()]
    vals.append((sum(z[0] for z in a),-min(z[1]['heavy'][0] for z in a),phi))
   scores[label]=min(vals)
  candidates.append((sum(v[0] for v in scores.values()),sum(v[1] for v in scores.values()),float(E),int(cid),scores))
 return min(candidates)
# Use original archival MeS templates primary, not a retrofitting of the already-found Cys lower C5 saddle.
primary=select(sites)
manifest={'title':'Matched N-acetyl-L-cysteine thiolate C5 vs C2 first-addition DAQ seeds','inputs_only':True,'formula':'C13H17N2O5S-','charge':-1,'multiplicity':1,'electron_count':166,'microstate':'DAQ protonated primary amine +1; N-acetyl-L-cysteine with neutral amide, deprotonated carboxylate and thiolate (net -2); total complex -1, singlet. This contrasts physiological cysteine thiolate (NH3+ at α carbon), with an amide rather than a second ammonium. Thiolate subset of carboxylate-SH dominant species; no protonation/solution equilibrium computed.','nac_smiles':smiles,'geometry_preparation':'RDKit ETKDGv3 seed 20261231; isolated ionic fixed-topology MMFF94s conformer, same best clash-screened conformer for both C5/C2 routes. Graft NAC beta-carbon and sulfur anchor onto archived MeS C/S coordinates; exact DAQ archived coordinates canonicalized, all NAC heavy atoms and explicit hydrogens retained. Orient same NAC conformer independently by 15-degree torsion sweep over all R/TS/P in each route. This creates unvalidated seeds only, not TS evidence. Original Cys actual path used for sensitivity if geometrically acceptable.','atom_indices_0based':{'NAC_Cbeta':0,'S':1,'DAQ_C5':2,'DAQ_C2':8,'DAQ_N_ammonium':7,'DAQ_O_C3':10,'DAQ_O_C4':12,'NAC_N_amide':13,'NAC_Calpha':14,'NAC_carboxyl_C':15,'NAC_O_carbonyl':16,'NAC_O_carboxylate':17,'NAC_acetyl_C':18,'NAC_acetyl_O':19,'NAC_acetyl_CH3':20,'NAC_H_indices':list(range(21,28)),'DAQ_H_attached_C5':28,'DAQ_H_attached_C2':37},'source_repo':man['repo'],'source_commit':man['commit'],'source_canonicalization':maps,'rows':[],'caveats':['NAC is a formal dianion for reactive thiolate plus carboxylate, not within provider isolated ±1 charge range. Do not submit isolated NAC(-2); common fixed far-separated pair with total -1 is supplied instead, but may be physically ill-conditioned in gas/vacuum and not equal to true ionic dissociation energy. Vary separation and monitor forces/long-range interaction.','The first-adduct product retains the attacked C-H; not final 5-(S)-NAC-dopamine catechol. Later proton-transfer must conserve atom inventory, and a buffered proton donor is required for a fully neutral catechol. NAC neutral amide cannot supply a cysteine ammonium proton analog directly.','Do not compare total absolute energies with Cys complex because formula and charge differ. Compare internal barriers within an explicitly stated baseline; for solution cross-scavenger preference use matched pH, solvation, reference and thiolate population.','Unconstrained gas optimization may transfer DAQ H to S/O and alter microstates; validate endpoint bond changes, full Hessian and actual IRC. The archived MeS or Cys verified saddle is not proof of any NAC saddle.','Do not use these gas-phase models for clinical dosing or product ranking.']}
def write(name,e,x,comment):
 txt=str(len(e))+'\n'+comment+'\n'+''.join(f'{a:2s} {v[0]: .8f} {v[1]: .8f} {v[2]: .8f}\n' for a,v in zip(e,x));f=out/(name+'.xyz');f.write_text(txt);return {'file':f.name,'sha256':hashlib.sha256(txt.encode()).hexdigest(),'natoms':len(e)}
def compile(sets,chosen,variant):
 pen,gap,E,cid,scores=chosen;x=np.asarray(m.GetConformer(cid).GetPositions())
 for label in sets:
  for role,(ref,e,src) in sets[label].items():
   phi=scores[label][2];q=transform(x,ref,phi,label);allxyz=output(q,ref);assert len(allxyz)==38
   assert np.max(np.abs(allxyz[[0,1]]-ref[[0,1]]))==0
   assert np.max(np.abs(allxyz[2:13]-ref[2:13]))==0 and np.max(np.abs(allxyz[28:]-ref[16:]))==0
   # chirality verified by preserved chiral center signed volume (same orientation as generated R conformer).
   def signed(y):return np.linalg.det(np.array([y[k]-y[4] for k in [3,5,7]]))
   assert signed(q)*signed(x)>0 and abs(signed(q))>0.05
   penalty,clash=contacts(q,ref,label);target=2 if label=='C5' else 8
   name=f'{label}-{role}' + ('' if variant=='archived-MeS-primary' else '-Cys-path-alt')
   r=write(name,output_e,allxyz,f'{label} {role}: NAC graft on {variant}; combined -1, singlet; unvalidated')
   r.update({'route':label,'role':role,'variant':variant,'source':src['source'],'source_sha256':src['sha256'],'charge':-1,'multiplicity':1,'nac_conformer_id':cid,'nac_MMFF94s_energy_kcal_mol':E,'phi_degrees':phi,'cross_clash_penalty':penalty,'cross_fragment_min_dist_A_excluding_reacting_S_C':clash,'target_S_C_A':float(np.linalg.norm(allxyz[1]-allxyz[target])),'stereochemistry':'R L-NAC retained by signed tetrahedron','geometry_status':'unrelaxed generated seed'})
   manifest['rows'].append(r)
compile(sites,primary,'archived-MeS-primary')
print('primary selection',primary)
# Optional Cys path alternative: transfer the atom-matched computed Cys R/TS/P DAQ and S/Cbeta positions to same 26-atom surrogate scaffold slots.
alt={}
for site in ['C5','C2']:
 j=json.loads((cys/f'{site}-TS-result.json').read_text());alt[site]={}
 for role,key in [('R','reactant_side_xyz'),('TS','xyz'),('P','product_side_xyz')]:
  txt=j[key];e,x=readxyz(txt);ref=np.zeros((26,3));ref[:13]=x[:13];ref[16:26]=x[24:34] # discard Cys graft, rebuild NAC
  alt[site][role]=(ref,sites[site]['R'][1],{'source':f'round3 published actual cysteine {site} computed {role} coords at https://inquilinekea.github.io/dopamine-quinone-detox-atlas/cysteine-regioselectivity/data/{site}-computed-{role}.xyz','sha256':hashlib.sha256(txt.encode()).hexdigest()})
altchoice=select(alt)
print('Cys path selection',altchoice)
if altchoice[0]<.05:compile(alt,altchoice,'actual-Cys-path-sensitivity')
# Fixed far-separated common complex reference with no formula/charge mismatch.
# Use archival DAQ cation geometry, atom-order remapped from its own structure, and shared isolated NAC conformer.
row=man['endpoint_species']['DAQ_cat'];raw=(p/row['path']).read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256']
e,xx=readxyz(raw.decode())
# DAQ source indices: N0, CH2 1, CH2 2, aromatic C1 index3, C2 index4, C3 index5 with O6, C4 index7 with O8, C5 index9, C6 index10. 
# Canonical C5 aromatic index 2, C6 3, C1 4, CH2 5-6, N7, C2 8, C3 9 O10, C4 11 O12.
canonical=[9,10,3,2,1,0,4,5,6,7,8, 19,20,16,17,14,15,11,12,13,18]
dref=np.zeros((26,3));dref[daqorder]=xx[canonical]-xx[canonical].mean(axis=0)
q=np.array(m.GetConformer(primary[3]).GetPositions());q-=q.mean(axis=0)
manifest['separated_pair_references']=[]
# Rotate neither species; two rigid translated components, centre-to-centre separations in x. This is model diagnostic only.
for distance in (12,20,30):
 ref=dref.copy();ref[daqorder]+=np.array([-distance/2,0.,0.]);qq=q+np.array([distance/2,0.,0.]);allxyz=output(qq,ref)
 rr=write(f'separated-pair-{distance}A',output_e,allxyz,f'Common NAC(-2)/DAQ(+1) pair centroid separation {distance} A; total -1 singlet; fixed diagnostic only')
 rr.update(charge=-1,multiplicity=1,centroid_separation_A=distance,minimum_interfragment_A=float(np.min(np.linalg.norm(qq[:,None,:]-ref[daqorder][None,:,:],axis=2))),DAQ_source=row['source'],DAQ_source_sha256=row['sha256'],NAC_conformer_id=primary[3])
 manifest['separated_pair_references'].append(rr)
(out/'manifest.json').write_text(json.dumps(manifest,indent=2))
for r in manifest['rows']:print(r['file'], 'S-C',round(r['target_S_C_A'],3),'clash penalty',round(r['cross_clash_penalty'],4),'min heavy',round(r['cross_fragment_min_dist_A_excluding_reacting_S_C']['heavy'][0],3))
