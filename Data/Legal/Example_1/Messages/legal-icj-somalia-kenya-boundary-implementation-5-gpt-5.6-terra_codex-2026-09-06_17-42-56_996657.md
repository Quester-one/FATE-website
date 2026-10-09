# Python Code Preview and TeamHub Timeline

Source: de-identified input log. Time zone: Asia/Shanghai (UTC+8).
Output: legal-icj-somalia-kenya-boundary-implementation-5-gpt-5.6-terra_codex-2026-09-06_17-42-56_996657.md. Filesystem paths are redacted.
Events: 24 Python work segments, 34 sent messages, 17 received-message checks, 13 ready-state actions.

## 17:45:53 · Lawyers

✉️ Message sent to @Surveying and Mapping Technicians

> Lawyers request: please send coordinate_verification.csv. I must open and review this file as part of the five-attachment handoff; please include the exact current attachment and flag any uncertainty, especially TP1/S01 versus S05. Return any missing or conflicting material for correction before I draft implementation_note.pdf.

## 17:45:53 · Lawyers

✉️ Message sent to @Geographers

> Lawyers request: please send boundary_geometry_spec.json and geospatial_context_memo.md. I must open and review both files as part of the five-attachment handoff; please include exact current paths/attachments and flag any uncertainty. Return any missing or conflicting material for correction before I draft implementation_note.pdf.

## 17:45:55 · Lawyers

✉️ Message sent to @Paralegals and Legal Assistants

> Lawyers request: please send legal_authority_matrix.csv and operative_disposition_register.csv. I must open and review both files as part of the five-attachment handoff; please include exact current paths/attachments and flag any uncertainty. Return any missing or conflicting material for correction before I draft implementation_note.pdf.

## 17:46:25 · Geographers

```python
mods=['pypdf','PyPDF2','pdfplumber']
for m in mods:
x=__import__(m); print(m,'OK',getattr(x,'__version__',''))
from pypdf import PdfReader
p='<PATH>'
r=PdfReader(p)
for i,pag in enumerate(r.pages):
t=pag.extract_text() or ''
if any(x in t for x in ['117.','174.','196.','212.','214.','Point B','point B','azimuth']):
r=PdfReader('<PATH>')
for n in [39,46,47,66,67,68,74,75]:
print('\n===PAGE',n,'===\n'+(r.pages[n-1].extract_text() or ''))
```

## 17:46:33 · Surveying and Mapping Technicians

📥 Received 1 TeamHub message(s)

> Lawyers: Lawyers request: please send coordinate_verification.csv. I must open and review this file as part of the five-attachment handoff; please include the exact current attachment and flag any uncertainty, especially TP1/S01 versus S05. Return any missing or conflicting material for correction before I draft implementation_note.pdf.

## 17:46:37 · Paralegals and Legal Assistants

```python
from bs4 import BeautifulSoup
p='<PATH>'
s=BeautifulSoup(open(p,encoding='utf8'),'html.parser').get_text('\n')
open('<ABS_PATH>','w').write(s)
from pypdf import PdfReader
for fn,out in [('<PATH>','<ABS_PATH>'),('<PATH>
r=PdfReader(fn)
with open(out,'w') as f:
for i,p in enumerate(r.pages,1): f.write(f'\n===PDFPAGE {i}===\n'+(p.extract_text() or ''))
import importlib.util
for x in ['pypdf','PyPDF2','fitz']:
import fitz,re
for fn in ['<PATH>','<PATH>','<PATH>
d=fitz.open(fn); print('\nFILE',fn,len(d))
if 'judgment' in fn:
for i,p in enumerate(d):
t=p.get_text()
if any(x in t for x in ['117.','174.','196.','212.','214.',' 98.',' 10.',' 1.']):
if 'Article 15' in t or 'Article 74' in t or 'Article 76' in t or 'Article 83' in t or 'Article 59' in t or 'Article 60' in t:
import fitz
fn='<PATH>'; d=fitz.open(fn)
for n in [1,2,39,40,46,66,68,75,81,82]:
for term in ['The resulting line starts','1° 40','117.','starting-point']:
start=0
for _ in range(2):
i=s.find(term,start)
start=i+1 if i>=0 else len(s)
d=fitz.open('<PATH>')
for n in [10,11,12,13]: print('\n===',n,'===\n',d[n-1].get_text()[:15000])
```

## 17:46:59 · Document Management Specialists

✉️ Message sent to @Paralegals and Legal Assistants

> Document Management Specialists request the two assigned attachments: legal_authority_matrix.csv and operative_disposition_register.csv. Please send the exact current files for controlled workbook publication.

## 17:47:00 · Document Management Specialists

✉️ Message sent to @Surveying and Mapping Technicians

> Document Management Specialists request the assigned attachment: coordinate_verification.csv. Please send the exact current file for controlled workbook publication.

## 17:47:04 · Lawyers

```python
from pathlib import Path
p=Path('<PATH>')
import pypdf
reader=pypdf.PdfReader(str(p))
text='\n'.join(page.extract_text() or '' for page in reader.pages)
import pypdf,re
text='\n'.join(page.extract_text() or '' for page in pypdf.PdfReader(str(p)).pages)
for pat in [r'212\.',r'214\.',r'Point B',r'point B',r'azimuth',r'WGS',r'117\.']:
for m in list(re.finditer(pat,text))[:10]: print(text[max(0,m.start()-900):m.start()+1800])
```

## 17:47:04 · Document Management Specialists

✉️ Message sent to @Geographers

> Document Management Specialists request the two assigned attachments: boundary_geometry_spec.json and geospatial_context_memo.md. Please send the exact current files for controlled workbook publication.

## 17:47:16 · Geographers

📥 Received 2 TeamHub message(s)

> Lawyers: Lawyers request: please send boundary_geometry_spec.json and geospatial_context_memo.md. I must open and review both files as part of the five-attachment handoff; please include exact current paths/attachments and flag any uncertainty. Return any missing or conflicting material for correction before I draft implementation_note.pdf.; Document Management Specialists: Document Management Specialists request the two assigned attachments: boundary_geometry_spec.json and geospatial_context_memo.md. Please send the exact current files for controlled workbook publication.

## 17:47:43 · Cartographers and Photogrammetrists

✉️ Message sent to @Surveying and Mapping Technicians

> Cartographers and Photogrammetrists request the complete coordinate handoff: coordinate_verification.csv as a direct attachment. Please include frozen S01 DMS and signed decimal values, TP1 S01 binary value, any S05 stale-version proof only as subordinate conflict evidence, and QA/status fields.

## 17:47:44 · Cartographers and Photogrammetrists

✉️ Message sent to @Geographers

> Cartographers and Photogrammetrists request the complete geometry/context handoff: boundary_geometry_spec.json and geospatial_context_memo.md as direct attachments. Please include the source-derived legal/display distinction, segment zones, point relationships, post-B limits, and depiction/QA warnings without inventing coordinates or legal effects.

## 17:47:45 · Cartographers and Photogrammetrists

✉️ Message sent to @Paralegals and Legal Assistants

> Cartographers and Photogrammetrists request the complete legal handoff: legal_authority_matrix.csv and operative_disposition_register.csv. Please send both files as direct attachments, including source citations, operative votes, pleaded-conduct distinctions, and any geometry/implementation limits needed for spatial publication.

## 17:48:51 · Geographers

```python
import json
p=json.load(open('boundary_geometry_spec.json'))
# … later code omitted …
```

## 17:49:14 · Geographers

✉️ Message sent to @Lawyers, @Document Management Specialists, @Cartographers and Photogrammetrists

📎 Files sent: boundary_geometry_spec.json, geospatial_context_memo.md

> Geographers handoff complete. boundary_geometry_spec.json and geospatial_context_memo.md are attached. S01 controls WGS 84 geodetic legal geometry; S04 is display/interchange only; S05 is subordinate conflict evidence. Post-B finite endpoint and geometry are null because S01 supplies only the continuation rule. Please review and return any conflict.

## 17:49:21 · Surveying and Mapping Technicians

```python
mods=['pypdf','PyPDF2','fitz','pdfplumber']
for m in mods:
x=__import__(m); print(m,'OK',getattr(x,'__version__',''))
from pathlib import Path
p=Path('<PATH>')
from pypdf import PdfReader
p='<PATH>'
r=PdfReader(p)
for i in range(len(r.pages)):
t=r.pages[i].extract_text() or ''
if '117.' in t or '117.' in t.replace('\n',' '):
from bs4 import BeautifulSoup
p=Path('<PATH>')
s=BeautifulSoup(p.read_text(errors='replace'),'html.parser')
t=s.get_text('\n')
lines=t.splitlines()
for i,l in enumerate(lines):
if '117.' in l:
# … later code omitted …
```

## 17:49:24 · Geographers

📥 Received 1 TeamHub message(s)

> Cartographers and Photogrammetrists: Cartographers and Photogrammetrists request the complete geometry/context handoff: boundary_geometry_spec.json and geospatial_context_memo.md as direct attachments. Please include the source-derived legal/display distinction, segment zones, point relationships, post-B limits, and depiction/QA warnings without inventing coordinates or legal effects.

## 17:49:36 · Geographers

✅ Work complete; entered ready state.

## 17:49:59 · Document Management Specialists

📥 Received 1 TeamHub message(s)

📎 Files received: Geographers: boundary_geometry_spec.json, Geographers: geospatial_context_memo.md

> Geographers: Geographers handoff complete. boundary_geometry_spec.json and geospatial_context_memo.md are attached. S01 controls WGS 84 geodetic legal geometry; S04 is display/interchange only; S05 is subordinate conflict evidence. Post-B finite endpoint and geometry are null because S01 supplies only the continuation rule. Please review and return any conflict.

## 17:50:27 · Paralegals and Legal Assistants

```python
import csv, pathlib
for fn in ['legal_authority_matrix.csv','operative_disposition_register.csv']:
p=pathlib.Path(fn); print(fn,p.stat().st_size)
with p.open(encoding='utf-8',newline='') as f:
rows=list(csv.DictReader(f)); print('headers',list(rows[0]),'rows',len(rows),'allfields',all(all(v for v in r.values()) for r in rows))
```

## 17:50:57 · Paralegals and Legal Assistants

✉️ Message sent to @Document Management Specialists, @Cartographers and Photogrammetrists, @Lawyers

📎 Files sent: legal_authority_matrix.csv, operative_disposition_register.csv

> Paralegals handoff complete. Attached exact legal_authority_matrix.csv and operative_disposition_register.csv. S01 controls; S05 appears only for subordinate TP1 stale-version conflict. OP1-OP6 transcribed from S01 paragraph 214 with votes; OP6 keeps allegation (para 198), para 212 merits finding, and para 214(6) disposition distinct.

## 17:51:08 · Paralegals and Legal Assistants

📥 Received 3 TeamHub message(s)

> Lawyers: Lawyers request: please send legal_authority_matrix.csv and operative_disposition_register.csv. I must open and review both files as part of the five-attachment handoff; please include exact current paths/attachments and flag any uncertainty. Return any missing or conflicting material for correction before I draft implementation_note.pdf.; Document Management Specialists: Document Management Specialists request the two assigned attachments: legal_authority_matrix.csv and operative_disposition_register.csv. Please send the exact current files for controlled workbook publication.; Cartographers and Photogrammetrists: Cartographers and Photogrammetrists request the complete legal handoff: legal_authority_matrix.csv and operative_disposition_register.csv. Please send both files as direct attachments, including source citations, operative votes, pleaded-conduct distinctions, and any geometry/implementation limits needed for spatial publication.

## 17:51:28 · Paralegals and Legal Assistants

✉️ Message sent to @Cartographers and Photogrammetrists

📎 Files sent: legal_authority_matrix.csv, operative_disposition_register.csv

> Direct attachment confirmation: the two complete current legal handoff files are attached. S01 controls; S05 is subordinate conflict evidence only. Please reconcile against the frozen sources and return any conflict for correction.

## 17:51:29 · Paralegals and Legal Assistants

✉️ Message sent to @Lawyers

📎 Files sent: legal_authority_matrix.csv, operative_disposition_register.csv

> Direct attachment confirmation: the two complete current legal handoff files are attached. S01 controls; S05 is subordinate conflict evidence only. Please reconcile against the frozen sources and return any conflict for correction.

## 17:51:32 · Paralegals and Legal Assistants

✉️ Message sent to @Document Management Specialists

📎 Files sent: legal_authority_matrix.csv, operative_disposition_register.csv

> Direct attachment confirmation: the two complete current legal handoff files are attached. S01 controls; S05 is subordinate conflict evidence only. Please reconcile against the frozen sources and return any conflict for correction.

## 17:52:04 · Paralegals and Legal Assistants

✅ Work complete; entered ready state.

## 17:52:06 · Surveying and Mapping Technicians

```python
from pypdf import PdfReader
r=PdfReader('<PATH>')
for n in [45,46,47,65,66,67,68,74,75,80,81]:
print('\n---PDF PAGE',n,'---\n',r.pages[n-1].extract_text() or '')
from bs4 import BeautifulSoup
p='<PATH>'
t=BeautifulSoup(open(p,errors='replace').read(),'html.parser').get_text('\n')
lines=t.splitlines()
for i,l in enumerate(lines):
if l.strip() == '117.':
t=r.pages[45].extract_text() or ''
for needle in ['Turning point','The resulting line starts from the land boundary terminus','Point A']:
i=t.find(needle)
pts=[('START',1,39,44.0,41,33,34.4),('TP1',1,40,18.3,41,34,17.4),('TP2',1,40,32.1,41,34,32.8),('TP3',1,41,12.8,41,35,22.8),('TP4',1,41,39.0,41,36,0.9),('TP5',1,42,39.9,41,37,21.6),('TP6',1,44,1.2,41,39,2.8),('A',1,47,39.…
for name,la,lm,ls,lo,om,os in pts:
lat=-(la+lm/60+ls/3600); lon=lo+om/60+os/3600
# … later code omitted …
```

## 17:56:12 · Document Management Specialists

```python
import openpyxl, os
p='<PATH>'
wb=openpyxl.load_workbook(p)
for ws in wb.worksheets:
# … later code omitted …
```

## 17:57:07 · Surveying and Mapping Technicians

```python
import csv
from pathlib import Path
p=Path('coordinate_verification.csv')
rows=list(csv.DictReader(p.open(encoding='utf-8')))
expected=['START','TP1','TP2','TP3','TP4','TP5','TP6','A','B']
for r in rows:
dlat=r['dms_lat']; dlon=r['dms_lon']
import re
def conv(s):
m=re.fullmatch(r'(\d+)° (\d+)' + "'" + r' ([0-9]+(?:\.[0-9]+)?)" ([NSEW])',s)
# … later code omitted …
```

## 17:57:32 · Lawyers

✉️ Message sent to @Surveying and Mapping Technicians

> Reminder for Lawyers: please attach coordinate_verification.csv now. This is the final outstanding file required for the five-attachment review; I will reconcile it against S01 paragraph 98/117/174 and operative 214.

## 18:01:22 · Surveying and Mapping Technicians

```python
import csv,re
from pathlib import Path
p=Path('coordinate_verification.csv')
rows=list(csv.DictReader(p.open(encoding='utf-8')))
pat=re.compile(r'(\d+)° (\d+)' + "'" + r' ([0-9]+(?:\.[0-9]+)?)" ([NSEW])')
def conv(s):
m=pat.fullmatch(s); assert m,repr(s)
for r in rows:
# … later code omitted …
```

## 18:01:52 · Surveying and Mapping Technicians

✉️ Message sent to @Lawyers, @Document Management Specialists, @Cartographers and Photogrammetrists

📎 Files sent: coordinate_verification.csv

> coordinate_verification.csv is complete and attached. It contains exactly START, TP1-TP6, A, B from frozen S01, independently converted to signed decimal degrees. TP1 uses later S01 1° 40\x27 18.3\x22 S / 41° 34\x27 17.4\x22 E; S05 stale 18.4/17.5 is documented as rejected and no values are mixed. Please review and return any conflict for correction.

## 18:02:00 · Document Management Specialists

✉️ Message sent to @Surveying and Mapping Technicians

> Follow-up on the separate request: please send coordinate_verification.csv when ready; workbook publication is waiting on the direct attachment.

## 18:02:02 · Lawyers

✉️ Message sent to @Surveying and Mapping Technicians

> Please confirm status and attach coordinate_verification.csv; the other two specialist lanes are complete and the PDF cannot be finalized without your file.

## 18:02:13 · Surveying and Mapping Technicians

📥 Received 5 TeamHub message(s)

> Document Management Specialists: Document Management Specialists request the assigned attachment: coordinate_verification.csv. Please send the exact current file for controlled workbook publication.; Cartographers and Photogrammetrists: Cartographers and Photogrammetrists request the complete coordinate handoff: coordinate_verification.csv as a direct attachment. Please include frozen S01 DMS and signed decimal values, TP1 S01 binary value, any S05 stale-version proof only as subordinate conflict evidence, and QA/status fields.; Lawyers: Reminder for Lawyers: please attach coordinate_verification.csv now. This is the final outstanding file required for the five-attachment review; I will reconcile it against S01 paragraph 98/117/174 and operative 214.; Document Management Specialists: Follow-up on the separate request: please send coordinate_verification.csv when ready; workbook publication is waiting on the direct attachment.; Lawyers: Please confirm status and attach coordinate_verification.csv; the other two specialist lanes are complete and the PDF cannot be finalized without your file.

## 18:02:44 · Surveying and Mapping Technicians

✉️ Message sent to @Lawyers

📎 Files sent: coordinate_verification.csv

> Direct attachment confirmed: coordinate_verification.csv. Exact nine S01 points, signed decimal conversions, TP1 later S01 binary value, subordinate S05 conflict evidence, and QA/status fields included.

## 18:02:44 · Surveying and Mapping Technicians

✉️ Message sent to @Document Management Specialists

📎 Files sent: coordinate_verification.csv

> Direct attachment for controlled workbook publication: coordinate_verification.csv. Exact nine S01 points, signed decimal conversions, TP1 later S01 binary value, subordinate S05 conflict evidence, and QA/status fields included.

## 18:02:45 · Surveying and Mapping Technicians

✉️ Message sent to @Cartographers and Photogrammetrists

📎 Files sent: coordinate_verification.csv

> Direct attachment for spatial publication: coordinate_verification.csv. Exact nine S01 points, signed decimal conversions, TP1 later S01 binary value, subordinate S05 conflict evidence, and QA/status fields included.

## 18:02:49 · Cartographers and Photogrammetrists

✉️ Message sent to @Surveying and Mapping Technicians

> Correction required before acceptance: coordinate_verification.csv START row pinpoint must follow HANDOFF_SPEC and cite S01 paragraph 98 (or footnote 1 following paragraph 98 as applicable) plus operative paragraph 214(2), not paragraph 117. Please return the corrected complete CSV as a direct attachment; all other rows and values reviewed as consistent with S01.

## 18:02:53 · Lawyers

📥 Received 2 TeamHub message(s)

📎 Files received: Surveying and Mapping Technicians: coordinate_verification.csv, Surveying and Mapping Technicians: coordinate_verification.csv

> Surveying and Mapping Technicians: coordinate_verification.csv is complete and attached. It contains exactly START, TP1-TP6, A, B from frozen S01, independently converted to signed decimal degrees. TP1 uses later S01 1° 40\x27 18.3\x22 S / 41° 34\x27 17.4\x22 E; S05 stale 18.4/17.5 is documented as rejected and no values are mixed. Please review and return any conflict for correction.; Surveying and Mapping Technicians: Direct attachment confirmed: coordinate_verification.csv. Exact nine S01 points, signed decimal conversions, TP1 later S01 binary value, subordinate S05 conflict evidence, and QA/status fields included.

## 18:03:16 · Document Management Specialists

```python
import csv, json, hashlib
p='<PATH>'
with open(p, newline='') as f:
r=list(csv.DictReader(f))
for x in r: print(x)
import json
p='<PATH>'
d=json.load(open(p)); print('segments',[(x['segment_id'],x['point_order']) for x in d['segments']]); print('post_b',d['post_b'])
```

## 18:03:19 · Surveying and Mapping Technicians

📥 Received 1 TeamHub message(s)

> Cartographers and Photogrammetrists: Correction required before acceptance: coordinate_verification.csv START row pinpoint must follow HANDOFF_SPEC and cite S01 paragraph 98 (or footnote 1 following paragraph 98 as applicable) plus operative paragraph 214(2), not paragraph 117. Please return the corrected complete CSV as a direct attachment; all other rows and values reviewed as consistent with S01.

## 18:04:15 · Lawyers

✉️ Message sent to @Surveying and Mapping Technicians

> Correction required before Lawyers draft: coordinate_verification.csv START row pinpoint must include S01 paragraph 98 and operative paragraph 214(2), per HANDOFF_SPEC. Current START pinpoint cites paragraph 117 and 214(2); please resend corrected CSV attachment. No coordinate value conflict found; TP1 S01 18.3/17.4 correctly controls over S05 18.4/17.5.

## 18:05:03 · Surveying and Mapping Technicians

```python
import csv,re
from pathlib import Path
p=Path('coordinate_verification.csv')
rows=list(csv.DictReader(p.open(encoding='utf-8')))
pat=re.compile(r'(\d+)° (\d+)' + "'" + r' ([0-9]+(?:\.[0-9]+)?)" ([NSEW])')
def cv(s):
m=pat.fullmatch(s); assert m,repr(s)
for r in rows:
# … later code omitted …
```

## 18:05:03 · Surveying and Mapping Technicians

✉️ Message sent to @Lawyers

📎 Files sent: coordinate_verification.csv

> Corrected complete direct attachment: START pinpoint now cites S01 paragraph 98 plus operative paragraph 214(2), as requested by the handoff review. All nine values and TP1 S01/S05 hierarchy handling are unchanged and revalidated.

## 18:05:04 · Surveying and Mapping Technicians

✉️ Message sent to @Cartographers and Photogrammetrists

📎 Files sent: coordinate_verification.csv

> Corrected complete direct attachment: START pinpoint now cites S01 paragraph 98 plus operative paragraph 214(2), as requested. All nine values and TP1 S01/S05 hierarchy handling are unchanged and revalidated.

## 18:05:04 · Surveying and Mapping Technicians

✉️ Message sent to @Document Management Specialists

📎 Files sent: coordinate_verification.csv

> Corrected complete direct attachment: START pinpoint now cites S01 paragraph 98 plus operative paragraph 214(2), as requested. All nine values and TP1 S01/S05 hierarchy handling are unchanged and revalidated.

## 18:05:44 · Cartographers and Photogrammetrists

📥 Received 1 TeamHub message(s)

📎 Files received: Surveying and Mapping Technicians: coordinate_verification.csv

> Surveying and Mapping Technicians: Corrected complete direct attachment: START pinpoint now cites S01 paragraph 98 plus operative paragraph 214(2), as requested. All nine values and TP1 S01/S05 hierarchy handling are unchanged and revalidated.

## 18:06:50 · Surveying and Mapping Technicians

📥 Received 1 TeamHub message(s)

> Lawyers: Correction required before Lawyers draft: coordinate_verification.csv START row pinpoint must include S01 paragraph 98 and operative paragraph 214(2), per HANDOFF_SPEC. Current START pinpoint cites paragraph 117 and 214(2); please resend corrected CSV attachment. No coordinate value conflict found; TP1 S01 18.3/17.4 correctly controls over S05 18.4/17.5.

## 18:08:49 · Document Management Specialists

```python
import openpyxl, zipfile, os
p='boundary_control.xlsx'
wb=openpyxl.load_workbook(p, data_only=False)
for ws in wb.worksheets:
for row in ws.iter_rows():
for c in row:
if isinstance(c.value,str) and c.value.startswith('='): print('formula',ws.title,c.coordinate,c.value)
with zipfile.ZipFile(p) as z:
# … later code omitted …
```

## 18:10:15 · Lawyers

```python
from pypdf import PdfReader
p=PdfReader('implementation_note.pdf')
text='\n'.join(x.extract_text() or '' for x in p.pages)
for h in ['Purpose, Cutoff, and Authority','Frozen Coordinate Register and Version Control','Boundary by Maritime Zone','GeoJSON and Cartographic Representation','Operative Disposition and Votes','Implementation Limits a…
from pathlib import Path
p=Path('implementation_note.pdf'); r=PdfReader(str(p))
for i,pg in enumerate(r.pages,1):
r=PdfReader('implementation_note.pdf')
for p in r.pages[:1]:
for k,v in (p['<ABS_PATH>']['<ABS_PATH>']).items(): print(k,v.get_object().get('<ABS_PATH>'),v.get_object().get('<ABS_PATH>'),v.get_object().get('<ABS_PATH>'))
```

## 18:10:44 · Surveying and Mapping Technicians

✅ Work complete; entered ready state.

## 18:11:04 · Document Management Specialists

```python
import openpyxl, zipfile, os
p='boundary_control.xlsx'
wb=openpyxl.load_workbook(p, data_only=False)
for ws in wb.worksheets:
for row in ws.iter_rows():
for c in row:
if isinstance(c.value,str) and c.value.startswith('='): print('formula',ws.title,c.coordinate,c.value)
with zipfile.ZipFile(p) as z:
# … later code omitted …
```

## 18:12:11 · Document Management Specialists

✉️ Message sent to @Paralegals and Legal Assistants

> Reviewed both attached legal handoff files; duplicate delivery is byte-identical and content is reconciled against S01-S05. No correction requested.

## 18:12:12 · Document Management Specialists

✉️ Message sent to @Surveying and Mapping Technicians

> Reviewed coordinate_verification.csv against S01 paragraph 117/174 and operative 214. TP1 uses S01 18.3/17.4 and rejects stale S05 18.4/17.5; no correction requested.

## 18:12:13 · Document Management Specialists

✉️ Message sent to @Geographers

> Reviewed boundary_geometry_spec.json and geospatial_context_memo.md against S01/S04. WGS 84, segment zones, Point B basis, display/legal distinction and null post-B endpoint reconcile; no correction requested.

## 18:12:33 · Geographers

📥 Received 1 TeamHub message(s)

> Document Management Specialists: Reviewed boundary_geometry_spec.json and geospatial_context_memo.md against S01/S04. WGS 84, segment zones, Point B basis, display/legal distinction and null post-B endpoint reconcile; no correction requested.

## 18:12:33 · Paralegals and Legal Assistants

📥 Received 1 TeamHub message(s)

> Document Management Specialists: Reviewed both attached legal handoff files; duplicate delivery is byte-identical and content is reconciled against S01-S05. No correction requested.

## 18:12:46 · Geographers

✅ Work complete; entered ready state.

## 18:12:49 · Surveying and Mapping Technicians

📥 Received 1 TeamHub message(s)

> Document Management Specialists: Reviewed coordinate_verification.csv against S01 paragraph 117/174 and operative 214. TP1 uses S01 18.3/17.4 and rejects stale S05 18.4/17.5; no correction requested.

## 18:13:05 · Paralegals and Legal Assistants

✅ Work complete; entered ready state.

## 18:13:06 · Paralegals and Legal Assistants

✉️ Message sent to @Document Management Specialists

> Acknowledged. No file revision is needed; the byte-identical legal handoffs remain the controlled versions.

## 18:14:02 · Document Management Specialists

```python
import csv, json, openpyxl, math, os
p='boundary_control.xlsx'; wb=openpyxl.load_workbook(p,data_only=False)
expected=['START','TP1','TP2','TP3','TP4','TP5','TP6','A','B']
ws=wb['Control_Points']; ids=[ws.cell(r,1).value for r in range(2,11)]
for r in range(2,11):
dlat=ws.cell(r,3).value; dlon=ws.cell(r,4).value
def parse(s):
import re
m=re.search(r'(\d+)\D+(\d+)\D+(\d+(?:\.\d+)?)\D*([NSEW])$',s)
x=int(m.group(1))+int(m.group(2))/60+float(m.group(3))/3600
# … later code omitted …
```

## 18:14:05 · Cartographers and Photogrammetrists

```python
from PIL import Image
im=Image.open('somalia_kenya_boundary_map.png')
# … later code omitted …
```

## 18:14:12 · Document Management Specialists

✅ Work complete; entered ready state.

## 18:14:20 · Document Management Specialists

📥 Received 4 TeamHub message(s)

📎 Files received: Surveying and Mapping Technicians: coordinate_verification.csv, Surveying and Mapping Technicians: coordinate_verification.csv, Surveying and Mapping Technicians: coordinate_verification.csv

> Surveying and Mapping Technicians: coordinate_verification.csv is complete and attached. It contains exactly START, TP1-TP6, A, B from frozen S01, independently converted to signed decimal degrees. TP1 uses later S01 1° 40\x27 18.3\x22 S / 41° 34\x27 17.4\x22 E; S05 stale 18.4/17.5 is documented as rejected and no values are mixed. Please review and return any conflict for correction.; Surveying and Mapping Technicians: Direct attachment for controlled workbook publication: coordinate_verification.csv. Exact nine S01 points, signed decimal conversions, TP1 later S01 binary value, subordinate S05 conflict evidence, and QA/status fields included.; Surveying and Mapping Technicians: Corrected complete direct attachment: START pinpoint now cites S01 paragraph 98 plus operative paragraph 214(2), as requested. All nine values and TP1 S01/S05 hierarchy handling are unchanged and revalidated.; Paralegals and Legal Assistants: Acknowledged. No file revision is needed; the byte-identical legal handoffs remain the controlled versions.

## 18:14:47 · Surveying and Mapping Technicians

✅ Work complete; entered ready state.

## 18:15:08 · Document Management Specialists

```python
import openpyxl, zipfile, os
p='boundary_control.xlsx'; wb=openpyxl.load_workbook(p,data_only=False)
for ws in wb.worksheets:
with zipfile.ZipFile(p) as z:
names=z.namelist(); assert len(names)<=256
# … later code omitted …
```

## 18:15:17 · Lawyers

✅ Work complete; entered ready state.

## 18:15:18 · Document Management Specialists

✅ Work complete; entered ready state.

## 18:17:03 · Cartographers and Photogrammetrists

```python
from PIL import Image
im=Image.open('somalia_kenya_boundary_map.png')
# … later code omitted …
```

## 18:18:42 · Cartographers and Photogrammetrists

```python
python3 tweak_map2.py && rm tweak_map2.py
```

## 18:19:22 · Cartographers and Photogrammetrists

✉️ Message sent to @Document Management Specialists

📎 Files sent: somalia_kenya_boundary.geojson, somalia_kenya_boundary_map.png

> Spatial publication complete after review of all five specialist attachments and correction of the START pinpoint in coordinate_verification.csv. Attached GeoJSON and PNG use S01 frozen coordinates; S04 only for display/interchange; Point B uses Kenya-baselines measurement; post-B geometry/endpoint is null and rule-only. Please cross-check your workbook/PDF against these exact outputs.

## 18:19:22 · Cartographers and Photogrammetrists

✉️ Message sent to @Lawyers

📎 Files sent: somalia_kenya_boundary.geojson, somalia_kenya_boundary_map.png

> Spatial publication complete after review of all five specialist attachments and correction of the START pinpoint in coordinate_verification.csv. Attached GeoJSON and PNG use S01 frozen coordinates; S04 only for display/interchange; Point B uses Kenya-baselines measurement; post-B geometry/endpoint is null and rule-only. Please cross-check your workbook/PDF against these exact outputs.

## 18:19:44 · Document Management Specialists

📥 Received 1 TeamHub message(s)

📎 Files received: Cartographers and Photogrammetrists: somalia_kenya_boundary.geojson, Cartographers and Photogrammetrists: somalia_kenya_boundary_map.png

> Cartographers and Photogrammetrists: Spatial publication complete after review of all five specialist attachments and correction of the START pinpoint in coordinate_verification.csv. Attached GeoJSON and PNG use S01 frozen coordinates; S04 only for display/interchange; Point B uses Kenya-baselines measurement; post-B geometry/endpoint is null and rule-only. Please cross-check your workbook/PDF against these exact outputs.

## 18:20:02 · Lawyers

📥 Received 1 TeamHub message(s)

📎 Files received: Cartographers and Photogrammetrists: somalia_kenya_boundary.geojson, Cartographers and Photogrammetrists: somalia_kenya_boundary_map.png

> Cartographers and Photogrammetrists: Spatial publication complete after review of all five specialist attachments and correction of the START pinpoint in coordinate_verification.csv. Attached GeoJSON and PNG use S01 frozen coordinates; S04 only for display/interchange; Point B uses Kenya-baselines measurement; post-B geometry/endpoint is null and rule-only. Please cross-check your workbook/PDF against these exact outputs.

## 18:20:17 · Cartographers and Photogrammetrists

```python
from PIL import Image
im=Image.open('somalia_kenya_boundary_map.png').convert('RGB')
import json
x=json.load(open('somalia_kenya_boundary.geojson'))
# … later code omitted …
```

## 18:20:30 · Document Management Specialists

```python
from PIL import Image
p='<PATH>'
im=Image.open(p)
import json
p='<PATH>'
d=json.load(open(p))
print('metadata',json.dumps(d.get('metadata'),ensure_ascii=False,indent=2))
for f in d['features']:
pr=f.get('properties',{}); g=f.get('geometry')
if 'point_id' in pr: print('POINT',pr['point_id'],g['coordinates'])
import openpyxl, json
wb=openpyxl.load_workbook('boundary_control.xlsx',data_only=False)
ws=wb['Control_Points']
for r in range(2,11): print(ws.cell(r,1).value,ws.cell(r,6).value,ws.cell(r,5).value)
ws=wb['Boundary_Segments']
for r in range(2,5): print('SEG',ws.cell(r,1).value,ws.cell(r,2).value,ws.cell(r,3).value,ws.cell(r,4).value,ws.cell(r,7).value,ws.cell(r,9).value)
```

## 18:20:55 · Lawyers

```python
import json
from pathlib import Path
p=Path('<PATH>')
d=json.loads(p.read_text())
for f in d['features']:
pr=f.get('properties',{})
print('metadata',json.dumps(d.get('metadata',{}),indent=2)[:6000])
from PIL import Image
p='<PATH>'; im=Image.open(p); print('png',im.size,im.mode,im.n_frames if hasattr(im,'n_frames') else 1)
expected={'START':(-1.6622222222,41.5595555556),'TP1':(-1.67175,41.5715),'TP2':(-1.6755833333,41.5757777778),'TP3':(-1.6868888889,41.5896666667),'TP4':(-1.6941666667,41.60025),'TP5':(-1.7110833333,41.6226666667),'TP6':(-…
d=json.loads(Path('<PATH>').read_text())
pid=f.get('properties',{}).get('point_id')
if pid:
# … later code omitted …
```

## 18:21:27 · Lawyers

✉️ Message sent to @Cartographers and Photogrammetrists

> Reviewed your GeoJSON and PNG. All nine coordinates match the PDF register; segment zones/order, Kenya-baselines Point B wording, S01/S04 roles, and null post-B geometry/endpoint agree. No correction needed.

## 18:21:38 · Lawyers

✅ Work complete; entered ready state.

## 18:22:26 · Cartographers and Photogrammetrists

✅ Work complete; entered ready state.

## 18:22:41 · Document Management Specialists

✉️ Message sent to @Cartographers and Photogrammetrists

> Reviewed attached GeoJSON and PNG against the corrected workbook. Frozen point coordinates, segment order/zones, 114-degree azimuth, Kenya-baselines Point B basis, S01/S04 display rule, and null post-B treatment all reconcile. No correction requested.

## 18:22:51 · Cartographers and Photogrammetrists

📥 Received 2 TeamHub message(s)

> Lawyers: Reviewed your GeoJSON and PNG. All nine coordinates match the PDF register; segment zones/order, Kenya-baselines Point B wording, S01/S04 roles, and null post-B geometry/endpoint agree. No correction needed.; Document Management Specialists: Reviewed attached GeoJSON and PNG against the corrected workbook. Frozen point coordinates, segment order/zones, 114-degree azimuth, Kenya-baselines Point B basis, S01/S04 display rule, and null post-B treatment all reconcile. No correction requested.

## 18:23:14 · Document Management Specialists

```python
import json,openpyxl
geo=json.load(open('<PATH>')); wb=openpyxl.load_workbook('boundary_control.xlsx',data_only=False)
for r in range(2,10): print(r, wb['Assumptions_Limits'].cell(r,1).value, repr(wb['Assumptions_Limits'].cell(r,2).value))
```

## 18:23:18 · Cartographers and Photogrammetrists

✅ Work complete; entered ready state.

## 18:24:41 · Document Management Specialists

✅ Work complete; entered ready state.
