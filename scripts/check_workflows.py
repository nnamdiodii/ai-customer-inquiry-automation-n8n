#!/usr/bin/env python3
"""Static JSON and redaction audit for this repository; does NOT run n8n."""
import json, re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
files=[root/'workflows/main-inquiry-processing.json',root/'workflows/revision-feedback.json']
expected_counts=[34,18]
for p,expected in zip(files,expected_counts):
    d=json.loads(p.read_text(encoding='utf8'))
    nodes=d.get('nodes',[])
    names=[n['name'] for n in nodes]
    ids=[n['id'] for n in nodes]
    assert len(nodes)==expected,(p.name,len(nodes),expected)
    assert len(set(names))==len(names),('Duplicate names',p.name)
    assert len(set(ids))==len(ids),('Duplicate IDs',p.name)
    for source,outputs in d['connections'].items():
        assert source in names,(p.name,'Missing source',source)
        for branch in outputs.get('main',[]):
            for edge in branch:
                assert edge['node'] in names,(p.name,'Missing target',edge['node'])
    raw=p.read_text(encoding='utf8')
    for forbidden in ('enatech.app.n8n.cloud','kingeugene063@gmail.com','1PeR7e0gTOoWwJj3tmPvgb2LfIEqrtdIYy3uqG6e-kgo'):
        assert forbidden not in raw,('private identifier remains',forbidden)
    assert 'credentials' not in [key for n in nodes for key in n.keys()]
    assert not d.get('active'),(p.name,'public sample should be inactive')
    print(f'PASS {p.name}: {len(nodes)} nodes, {len(d["connections"])} connection sources; redaction check passed')
print('PASS: static checks only. Import and manual end-to-end testing still required.')
