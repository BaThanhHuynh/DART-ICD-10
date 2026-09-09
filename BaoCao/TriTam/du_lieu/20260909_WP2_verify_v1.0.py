import csv,json,hashlib,subprocess,shutil
from pathlib import Path
from datetime import datetime,timezone

root=Path(__file__).resolve().parents[3]
data=root/'BaoCao/TriTam/du_lieu'
out=root/'BaoCao/TriTam/file_nop'
checks=[]
e=json.loads((data/'20260909_WP2_EVIDENCE_v0.1.json').read_text(encoding='utf-8'))
records=e['records']
assert len(records)==20 and len({r['id'] for r in records})==20
assert len({r['title'].casefold() for r in records})==20
assert len(e['matrix_columns'])==9
with (data/'20260909_WP2_NOVELTY_MATRIX_v0.1.csv').open(encoding='utf-8',newline='') as f:
    matrix=list(csv.reader(f))
assert matrix[0]==e['matrix_columns'] and len(matrix)==21
assert all(len(r)==9 for r in matrix)
for rec,row in zip(records,matrix[1:]):
    assert row[1:]==rec['matrix'] and rec['url'] in row[0] and rec['id'] in row[0]
checks.append('PASS: 20 unique candidate works; matrix has 9 columns; all rows match source evidence IDs/URLs.')
for reader in ['TriTam','BaThanh']:
    with (data/f'20260909_WP2_SCREENING_{reader}_v0.1.csv').open(encoding='utf-8',newline='') as f:
        rs=list(csv.DictReader(f))
    assert [r['record_id'] for r in rs]==[r['id'] for r in records]
    for r in rs:
        assert r['reader']==reader
        assert all(r[k]=='' for k in ['decision','exclusion_reason','read_date','full_text_url','notes'])
checks.append('PASS: both screening files have matching 20 IDs; all human decisions/reasons/dates/notes remain blank.')
search=json.loads((data/'20260909_WP2_SEARCH_LOG_v0.1.json').read_text(encoding='utf-8'))
assert len(search['batches'])==6 and sum(len(b['queries']) for b in search['batches'])==24
assert all(d['status']=='not_run_directly' and d['total_hits'] is None for d in search['database_searches'])
assert len(search['database_searches'])==7
assert all(v is None for k,v in search['prisma'].items() if k!='status')
checks.append('PASS: 24 executed web queries recorded; 7 direct database searches remain pending; PRISMA counts null.')
template=(root/'AGENTS_example.md').read_text(encoding='utf-8').split('## PHẦN C —')[0]
agents=(root/'AGENTS.md').read_text(encoding='utf-8')
assert agents.startswith(template) and 'Tên: Trí Tâm (TriTam)' in agents
for i in range(1,8): assert f'### C{i}.' in agents
checks.append('PASS: AGENTS.md preserves template introduction and parts A/B; TriTam parts C1-C7 populated.')
git=shutil.which('git')
if git is None:
    raise RuntimeError('Git executable is required on PATH for repository checks.')
ignored=subprocess.run([git,'check-ignore','-v','AGENTS.md'],cwd=root,capture_output=True,text=True,encoding='utf-8')
assert ignored.returncode==0
checks.append('PASS: '+ignored.stdout.strip())
protected=subprocess.run([git,'diff','--name-only','--','dart_icd_v2','experiments','tests','configs','governance/LOCKED_PARAMETERS.json','results'],cwd=root,capture_output=True,text=True,encoding='utf-8')
assert protected.returncode==0 and not protected.stdout.strip()
checks.append('PASS: no tracked diff in algorithms, runners, tests, configs, locked gamma or results.')
protocol=out/'20260909_WP2_SEARCH_PROTOCOL_v1.0.md'
checks.append('Protocol SHA256: '+hashlib.sha256(protocol.read_bytes()).hexdigest())
head=subprocess.run([git,'rev-parse','HEAD'],cwd=root,capture_output=True,text=True,encoding='utf-8')
checks.append('Base commit: '+head.stdout.strip())
checks.append('Check time UTC: '+datetime.now(timezone.utc).isoformat())
checks.append('No algorithm tests/simulations run; changes are documentation and screening data only.')
text='\n'.join(checks)+'\n'
(data/'20260909_WP2_VERIFICATION_v1.0.txt').write_text(text,encoding='utf-8',newline='\n')
print(text)
