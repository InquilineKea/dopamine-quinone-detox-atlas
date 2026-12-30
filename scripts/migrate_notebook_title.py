#!/usr/bin/env python3
"""Migrate site title and canonical public URL, without changing calculation data."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
OLD='da-detox-qc'
NEW='dopamine-quinone-detox-atlas'
BASE='https://inquilinekea.github.io/'+NEW+'/'
NAME='Dopamine Quinone Detoxification Atlas'
TYPES={'.html','.json','.js','.mjs','.jsx','.tsx','.ts','.md','.xml','.py','.css','.txt','.yaml','.yml'}
changed=[]
for p in sorted(ROOT.rglob('*')):
    rel=p.relative_to(ROOT)
    if p==Path(__file__).resolve() or not p.is_file() or p.suffix not in TYPES or any(q in {'.git','node_modules','_site'} for q in rel.parts): continue
    if p.stat().st_size>25_000_000: continue
    try: src=p.read_text(encoding='utf-8')
    except UnicodeDecodeError: continue
    t=src
    # Do not rename the real external share-image asset or exact original scientific project identifiers.
    t=re.sub(r'(?i)(https?://inquilinekea\.github\.io/)'+OLD+r'(?=/|[?#"\'<>\s]|$)',lambda m:m.group(1)+NEW,t)
    t=re.sub(r'(?i)(https?://github\.com/inquilinekea/)'+OLD+r'(?=/|[?#"\'<>\s]|$)',lambda m:m.group(1)+NEW,t)
    t=t.replace('/'+OLD+'/','/'+NEW+'/')
    t=t.replace('var HERE = "'+OLD+'";','var HERE = "'+NEW+'";')
    t=t.replace("Quinone Catchers | What could intercept dopamine's reactive products",NAME+" | Quinone Catchers")
    t=t.replace("Quinone Catchers: what could intercept reactive dopamine products?",NAME+" — Quinone Catchers")
    if t.startswith('# Quinone Catchers\n'): t=t.replace('# Quinone Catchers\n','# '+NAME+' — Quinone Catchers\n',1)
    if t!=src:
        p.write_text(t,encoding='utf-8')
        changed.append(str(rel))
for f in ['index.html','notebook/da-detox-notebook.html']:
    s=(ROOT/f).read_text(encoding='utf-8')
    assert NAME in s and BASE in s
    assert 'inquilinekea.github.io/'+OLD+'/' not in s
    assert 'interim' in s.lower() and 'incomplete' in s.lower()
print('Updated',len(changed),'source files:',changed)
