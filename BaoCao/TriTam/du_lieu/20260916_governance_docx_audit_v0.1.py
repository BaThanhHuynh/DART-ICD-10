"""Read-only audit of governance approved wording and historical DOCX save."""
import csv
import hashlib
import io
import json
import subprocess
import zipfile
from pathlib import Path
from lxml import etree

ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'BaoCao/TriTam/du_lieu'
P='docs/document/DART_ICD_BaoCao_ChiTiet_KetQua_Va_NoiDung_DaThucHien_31-07-2026.docx'
def blob(ref,path): return subprocess.check_output(['git','show',f'{ref}:{path}'],cwd=ROOT)
def digest(b): return hashlib.sha256(b).hexdigest()
def text_parts(z):
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    return {n:''.join(etree.fromstring(z.read(n)).xpath('//w:t/text()',namespaces=ns)) for n in z.namelist() if n.startswith('word/') and (n=='word/document.xml' or n.startswith('word/header') or n.startswith('word/footer'))}


def main():
    old,new=blob('894ab6c',P),blob('0a42c37',P)
    a,b=zipfile.ZipFile(io.BytesIO(old)),zipfile.ZipFile(io.BytesIO(new))
    ta,tb=text_parts(a),text_parts(b)
    media=[n for n in a.namelist() if n.startswith('word/media/')]
    result={'docx_path':P,'old_commit':'894ab6c','save_commit':'0a42c37',
            'sha256':{'old':digest(old),'saved':digest(new),'working':digest((ROOT/P).read_bytes())},
            'bytes':{'old':len(old),'saved':len(new)},'body_joined_text_equal':ta['word/document.xml']==tb['word/document.xml'],
            'header_footer_text_equal':ta==tb,'media_exact_equal':all(n in b.namelist() and a.read(n)==b.read(n) for n in media),
            'changed_zip_parts':[n for n in a.namelist() if n in b.namelist() and a.read(n)!=b.read(n)],
            'added_zip_parts':sorted(set(b.namelist())-set(a.namelist())),
            'action':'No DOCX write. Text equality is not proof of layout equivalence or accidental intent. Proposal requests isolated restoration to 894ab6c if lead/user confirms save was unintended; exact source blob is available in Git.'}
    approved=list(csv.DictReader(io.StringIO(blob('e16ecaa^','governance/DEVIATION_LOG.csv').decode('utf-8'))))
    current=list(csv.DictReader((ROOT/'governance/DEVIATION_LOG.csv').open(encoding='utf-8')))
    result['approved_impacts']={r['id']:r for r in approved if r['id'] in ['DEV-006','DEV-008']}
    result['current_impacts']={r['id']:r for r in current if r['id'] in ['DEV-006','DEV-008']}
    result['governance_sha256_before']={str(p.relative_to(ROOT)):digest(p.read_bytes()) for p in (ROOT/'governance').glob('*.csv')}
    result['source_sha256_lf']={str(p.relative_to(ROOT)):digest(p.read_bytes().replace(b'\r\n',b'\n').replace(b'\r',b'\n')) for p in [*sorted((ROOT/'dart_icd_v2').glob('*.py')),ROOT/'governance/LOCKED_PARAMETERS.json']}
    (D/'20260916_GOVERNANCE_DOCX_AUDIT_v0.1.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k not in ['approved_impacts','current_impacts','governance_sha256_before','source_sha256_lf']},ensure_ascii=False,indent=2))


if __name__=='__main__': main()
