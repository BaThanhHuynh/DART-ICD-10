"""Read-only history audit, runtime replay, and WP2 structural verification."""
import csv,hashlib,io,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]; D=Path(__file__).resolve().parent
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT).decode('utf-8-sig')
def rows(text):return {r['id']:r for r in csv.DictReader(io.StringIO(text))}
path='governance/DEVIATION_LOG.csv'
events=[];seen=set();edges=0
for line in git('rev-list','--all','--parents').splitlines():
    parts=line.split();commit=parts[0]
    for parent in parts[1:]:
        if (commit,parent) in seen:continue
        seen.add((commit,parent))
        changed=git('diff','--name-only',parent,commit,'--',path).strip()
        if not changed:continue
        edges+=1
        try:a=rows(git('show',parent+':'+path));b=rows(git('show',commit+':'+path))
        except subprocess.CalledProcessError:continue
        for rid in sorted(a.keys()&b.keys()):
            if a[rid].get('impact')!=b[rid].get('impact'):
                events.append(dict(id=rid,commit=commit,parent=parent,
                 prior_approval=a[rid].get('approved_by',''),new_approval=b[rid].get('approved_by',''),
                 before=a[rid].get('impact'),after=b[rid].get('impact')))
history=dict(scope='all locally available refs, every commit-parent edge changing DEVIATION_LOG; not unavailable remote history',edges_checked=edges,impact_changes=events,head=git('rev-parse','HEAD').strip())
(D/'20260923_GOVERNANCE_HISTORY_AUDIT_v0.1.json').write_text(json.dumps(history,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
scratch=ROOT/'results/scratch/week02_runtime_replay_20260923'
scratch.mkdir(exist_ok=False,parents=True)
env=dict(os.environ,PYTHONHASHSEED='0',PYTHONIOENCODING='utf-8')
script=ROOT/'experiments/decision_report.py'
old=git('show','HEAD:experiments/decision_report.py')
logs={}
for label,source in [('before',old),('after',script.read_text(encoding='utf-8'))]:
    sourcefile=scratch/(label+'.txt');sourcefile.write_text(source,encoding='utf-8')
    command="import sys; from pathlib import Path; p=Path(sys.argv[1]); original=sys.argv[2]; out=sys.argv[3]; sys.argv=[original,'--output-dir',out]; exec(compile(p.read_text(encoding='utf-8'),original,'exec'),{'__name__':'__main__','__file__':original})"
    run=subprocess.run([sys.executable,'-c',command,str(sourcefile),str(script),str(scratch/label)],cwd=ROOT,env=env,capture_output=True,text=True,encoding='utf-8')
    (D/f'20260923_RUNTIME_REPLAY_{label}.txt').write_text(run.stdout+run.stderr,encoding='utf-8')
    assert run.returncode==0,run.stderr
    logs[label]=run.stdout
assert 'Runtime: Python' in logs['after']
comp=[]
for a in sorted((scratch/'before').glob('*.csv')):
    b=scratch/'after'/a.name
    x=a.read_bytes();y=b.read_bytes()
    comp.append(dict(file=a.name,raw_equal=x==y,lf_equal=x.replace(b'\r\n',b'\n')==y.replace(b'\r\n',b'\n'),sha256=hashlib.sha256(y).hexdigest()))
assert comp and all(x['raw_equal'] for x in comp)
def read(n):
    with (D/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
s=read('20260923_WP2_SCREENING_TriTam_v0.8.csv');a=read('20260923_WP2_EXCLUSION_AUDIT_v0.4.csv')
assert len(s)==668 and len({r['record_id'] for r in s})==668
assert sum(bool(r['decision']) for r in s)==6
assert all(r['read_date']=='2026-09-22' and r['reader']=='TriTam' for r in s if r['decision'])
assert sum(bool(r['ai_delegated_decision']) for r in s)==640
assert len(a)==69 and not any(r[k] for r in a for k in ('human_check','human_reason','human_checked_by','human_checked_on'))
assert sum(r['nguon_chon'] in ('mau_48','ca_hai') for r in a)==48
assert sum(r['nguon_chon']=='co_22' for r in a)==21
receipt=json.loads((D/'20260923_WP2_PREPARATION_RECEIPT_v0.1.json').read_text(encoding='utf-8'))
assert all(hashlib.sha256((D/n).read_bytes()).hexdigest()==h for n,h in receipt['source_hashes'].items())
result=dict(runtime_replay=comp,wp2_validation='passed',human_decisions=6,ai_delegated_decisions=640,audit_unique=69,
history_impact_events=len(events),history_changed_ids=sorted({r['id'] for r in events}),history_edges=edges)
(D/'20260923_WEEK02_VERIFICATION_v0.1.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
