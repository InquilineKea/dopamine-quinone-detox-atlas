import numpy as np, json,hashlib
from pathlib import Path
from rdkit import Chem
from rdkit.Chem import AllChem
p=Path(__file__).resolve().parent/'source-archive';out=Path(__file__).resolve().parent
manifest=json.loads((out/'manifest.json').read_text());src=json.loads((p/'manifest.json').read_text())
def readxyz(path):
 arr=path.read_text().splitlines()[2:];arr=[a.split() for a in arr if len(a.split())==4];return [a[0] for a in arr],np.array([[float(v) for v in a[1:]] for a in arr])
def write(name,e,x,comment):
 txt=str(len(e))+'\n'+comment+'\n'+''.join(f'{a:2s} {v[0]: .8f} {v[1]: .8f} {v[2]: .8f}\n' for a,v in zip(e,x));path=out/(name+'.xyz');path.write_text(txt);return {'file':path.name,'sha256':hashlib.sha256(txt.encode()).hexdigest(),'natoms':len(e)}
# separated DAQ exact archive
row=src['endpoint_species']['DAQ_cat'];raw=(p/row['path']).read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256'];(out/'separated-DAQ_cat.xyz').write_bytes(raw);sep=[{'file':'separated-DAQ_cat.xyz','sha256':row['sha256'],'source':row['source'],'charge':1,'multiplicity':1,'natoms':21}]
# isolated Cys represented by primary grafted fragment (distorted by anchor <= tiny amount); then MMFF relax to find corresponding isolated:
e,x=readxyz(out/'C5-R.xyz');ii=[13,14,0,1,15,16,17]+list(range(18,24));m=Chem.AddHs(Chem.MolFromSmiles(manifest['smiles_cysteine']));co=Chem.Conformer(13)
for i,j in enumerate(ii):co.SetAtomPosition(i,x[j])
m.AddConformer(co);stat=AllChem.MMFFOptimizeMolecule(m,mmffVariant='MMFF94s',maxIters=300);q=np.array(m.GetConformer().GetPositions())
r=write('separated-Cys_thiolate',[a.GetSymbol() for a in m.GetAtoms()],q,'L-cysteine thiolate NH3+/COO-/S(-), MMFF94s generated, net -1 singlet')
sep.append(dict(r,charge=-1,multiplicity=1,optimization_status=int(stat),source='isolated primary graft conformer, relaxed MMFF94s with fixed chemical topology'))
manifest['separated_reference']=sep
# Product graph; optional transfer intermediates are atom-equivalent, chemically valid endpoint hypotheses but not computed TS.
single=Chem.BondType.SINGLE;double=Chem.BondType.DOUBLE;ar=Chem.BondType.AROMATIC
for site in ['C5','C2']:
 for ho_state in ['phenolate','catechol-internal-proton']:
  e,x=readxyz(out/(site+'-P.xyz'))
  target,ring_h,carb_oh,oh,other_ox=(2,24,11,12,10) if site=='C5' else (8,33,9,10,12)
  M=Chem.RWMol()
  for atom in e:M.AddAtom(Chem.Atom(atom))
  for i in [7,13]:M.GetAtomWithIdx(i).SetFormalCharge(1)
  M.GetAtomWithIdx(17).SetFormalCharge(-1);M.GetAtomWithIdx(other_ox).SetFormalCharge(-1)
  def bond(a,b,typ=single):M.AddBond(a,b,typ)
  ring=[4,8,9,11,2,3]
  for a,b in zip(ring,ring[1:]+ring[:1]):bond(a,b,ar)
  for a,b in [(4,5),(5,6),(6,7),(9,10),(11,12),(target,1),(1,0),(0,14),(14,13),(14,15),(15,17),(13,18),(13,19),(13,20),(14,21),(0,22),(0,23),(3,25),(5,26),(5,27),(6,28),(6,29),(7,30),(7,31),(7,32)]:bond(a,b)
  bond(15,16,double)
  for i,j in [(2,24),(8,33)]:
   if i!=target:bond(i,j)
  bond(oh,ring_h)
  def reposition(H,O,C):
   vec=x[O]-x[C];vec/=np.linalg.norm(vec);perp=np.cross(vec,np.array([1.,.1,.2]));perp/=np.linalg.norm(perp)
   x[H]=x[O]+.97*(.32*vec+.947*perp)
  reposition(ring_h,oh,carb_oh)
  if ho_state=='catechol-internal-proton':
   # Optional internal N-H->O endpoint: cysteine ammonium becomes amine, maintaining atom/charge conservation.
   # This may be energetically unfavorable in aqueous phase, and need external buffer or relay in realistic mechanisms.
   H=18;M.RemoveBond(13,H);M.AddBond(other_ox,H,single);M.GetAtomWithIdx(13).SetFormalCharge(0);M.GetAtomWithIdx(other_ox).SetFormalCharge(0)
   reposition(H,other_ox,9 if other_ox==10 else 11)
  m=M.GetMol();Chem.SanitizeMol(m)
  co=Chem.Conformer(len(e))
  for i,pt in enumerate(x):co.SetAtomPosition(i,pt)
  m.AddConformer(co);Chem.AssignAtomChiralTagsFromStructure(m);Chem.AssignStereochemistry(m,force=True,cleanIt=True)
  chir=m.GetAtomWithIdx(14).GetProp('_CIPCode');assert chir=='R',chir
  assert sum(a.GetFormalCharge() for a in m.GetAtoms())==0
  assert AllChem.MMFFHasAllMoleculeParams(m)
  stat=AllChem.MMFFOptimizeMolecule(m,mmffVariant='MMFF94s',maxIters=500)
  q=np.array(m.GetConformer().GetPositions())
  Chem.AssignAtomChiralTagsFromStructure(m);Chem.AssignStereochemistry(m,force=True,cleanIt=True);assert m.GetAtomWithIdx(14).GetProp('_CIPCode')=='R'
  print(site,ho_state,stat,Chem.rdMolDescriptors.CalcMolFormula(m),Chem.MolToSmiles(Chem.RemoveHs(m)), 'C-S',np.linalg.norm(q[target]-q[1]))
  r=write(site+'-aromatized-'+ho_state,e,q,'Generated aromatic candidate product; neutral singlet; MMFF94s topology fixed, not validated TS product')
  r.update(route=site,role=ho_state,charge=0,multiplicity=1,chemistry=Chem.MolToSmiles(Chem.RemoveHs(m)),optimization_status=int(stat),transferred_ring_H_index_0based=ring_h,destination_O_index_0based=oh,second_transferred_NH_H_index_0based=18 if ho_state=='catechol-internal-proton' else None,source='product-stage hypothesis from primary grafted first-addition candidate, same atom inventory; change chemical topology explicitly, MMFF94s optimize; aromatic endpoint not proven to follow the first addition')
  manifest.setdefault('aromatized_candidate_endpoints',[]).append(r)
(out/'manifest.json').write_text(json.dumps(manifest,indent=2))
