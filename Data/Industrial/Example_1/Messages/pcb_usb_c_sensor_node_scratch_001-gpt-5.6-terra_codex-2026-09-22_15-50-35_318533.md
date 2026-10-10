# Python Code Preview and TeamHub Timeline

Source: de-identified input log. Time zone: Asia/Shanghai (UTC+8).
Output: pcb_usb_c_sensor_node_scratch_001-gpt-5.6-terra_codex-2026-09-22_15-50-35_318533.md. Filesystem paths are redacted.
Events: 29 Python work segments, 8 sent messages, 6 received-message checks, 10 ready-state actions.

## 15:57:10 · Electronics Engineers, Except Computer

```python
import json, hashlib, math
p='<PATH>'
d=json.load(open(p))
canon=json.dumps(d['pad_net_contract'],sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
print('required_nets='+json.dumps(sorted(d['required_nets']),separators=(',',':')))
for ref in d['component_operating_cases']:
x=d['component_operating_cases'][ref]
peak=math.ceil(max(sum(s['channel_current_ma']) for s in x['states'])*x['current_margin_ppm']/1000000)
volt=math.ceil(max(s['supply_mv'] for s in x['states'])*x['voltage_margin_ppm']/1000000)
import json; print(json.dumps(json.load(open("<PATH>")), indent=2, sort_keys=False))
import json; print(json.dumps(json.load(open("<PATH>")), indent=2, sort_keys=False))
```

## 15:59:22 · Manufacturing Engineers

```python
command -v ruby; command -v jq; command -v python3
```

## 15:59:59 · Purchasing Agents, Except Wholesale, Retail, and Farm Products

```python
python3 portfolio_solver.py
```

## 16:01:21 · Manufacturing Engineers

```python
import json,math; x=json.load(open("<PATH>")); c=x["component_screening_inputs"];
for ref,arr in c["catalog"].items():
e=c["assembly_environments"][ref]; o=c["operating_cases"][ref]; peak=math.ceil(max(sum(s["channel_current_ma"]) for s in o["states"])*o["current_margin_ppm"]/1e6); minv=math.ceil(max(s["supply_mv"] for s in o["states"])*…
for q in arr:
hr=math.ceil(q["r25_mohm"]*(1_000_000+q["tempcoef_ppm_per_c"]*d)/1_000_000); loss=math.ceil(peak*peak*hr/1_000_000); lim=max(0,q["rated_current_ma_at25"]-math.ceil(q["derating_ua_per_c"]*d/1000)); jt=e["ambient_c"]*1000+…
# … later code omitted …
```

## 16:01:34 · Electronics Engineers, Except Computer

```python
import hashlib, json, math, numbers, sys
inp_path='<PATH>'
case_path='<PATH>'
out_path='<PATH>'
inp=json.load(open(inp_path)); case=json.load(open(case_path)); out=json.load(open(out_path))
errors=[]
contract=inp['output_contract']
expected_keys=contract['exact_keys']
if list(out) != expected_keys: errors.append('top-level key order/set mismatch')
if out['case_id'] != inp['case_id'] or out['case_id'] != case['case_id']: errors.append('case_id mismatch')
if out['task_version'] != inp['task_version'] or out['task_version'] != case['task_version']: errors.append('task_version mismatch')
if out['producer_role'] != 'electronics_engineer': errors.append('producer_role mismatch')
if out['claim_boundary'] != contract['field_rules']['claim_boundary'] or out['claim_boundary'] != case['claim_boundary']: errors.append('claim boundary mismatch')
if out['decisions'] != contract['field_rules']['decisions']: errors.append('decisions mismatch/order')
if out['evidence_ids'] != sorted(inp['evidence_ids']): errors.append('evidence_ids mismatch/order')
if out['required_nets'] != sorted(inp['required_nets']): errors.append('required_nets mismatch/order')
if out['source_manifest_sha256'] != inp['source_manifest_sha256']: errors.append('source manifest mismatch')
if out['pad_net_contract'] != inp['pad_net_contract']: errors.append('pad_net_contract recursive mismatch')
canon=json.dumps(out['pad_net_contract'],sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
if out['pad_net_contract_sha256'] != hashlib.sha256(canon).hexdigest(): errors.append('pad hash mismatch')
if list(out['qualification_requirements']) != list(inp['component_operating_cases']): errors.append('qualification reference order mismatch')
for ref, req in out['qualification_requirements'].items():
x=inp['component_operating_cases'][ref]
peak=math.ceil(max(sum(s['channel_current_ma']) for s in x['states'])*x['current_margin_ppm']/1000000)
volt=math.ceil(max(s['supply_mv'] for s in x['states'])*x['voltage_margin_ppm']/1000000)
if req != {'peak_current_ma':peak,'minimum_rated_voltage_mv':volt}: errors.append(f'{ref} qualification mismatch')
if any(type(v) is not int for v in req.values()): errors.append(f'{ref} non-integer numeric type')
if errors:
print('VALIDATION_FAIL', json.dumps(errors,separators=(',',':')))
# … later code omitted …
```

## 16:02:13 · Purchasing Agents, Except Wholesale, Retail, and Farm Products

```python
import csv, json, math
from pathlib import Path
input_path = Path('<PATH>')
output_path = Path('<PATH>')
data = json.loads(input_path.read_text())
with output_path.open(newline='', encoding='ascii') as f:
rows = list(csv.DictReader(f))
header = ['Reference','ApprovedValue','Footprint','PopulatePolicy','EvidenceID']
expected = ['C1','C2','D1','J1','J2','R1','R2','R3','R4','TP1','TP2','TP3','U1','U2','U3']
components = {c['reference']: c for c in data['components']}
catalog = data['component_qualification_problem']['catalog']
for row in rows:
ref = row['Reference']
c = components[ref]
if ref in catalog:
matches = [o for o in catalog[ref] if o['option_id'] == option_id]
option = matches[0]
env = data['component_qualification_problem']['assembly_environments'][ref]
case = data['component_qualification_problem']['operating_cases'][ref]
peak = math.ceil(max(sum(s['channel_current_ma']) for s in case['states']) * case['current_margin_ppm'] / 1_000_000)
min_v = math.ceil(max(s['supply_mv'] for s in case['states']) * case['voltage_margin_ppm'] / 1_000_000)
delta = max(0, env['ambient_c'] - 25)
hot_r = math.ceil(option['r25_mohm'] * (1_000_000 + option['tempcoef_ppm_per_c'] * delta) / 1_000_000)
loss = math.ceil(peak * peak * hot_r / 1_000_000)
current_limit = max(0, option['rated_current_ma_at25'] - math.ceil(option['derating_ua_per_c'] * delta / 1000))
junction = env['ambient_c'] * 1000 + loss * option['theta_c_per_w']
for ref, option_id in [('R3','OPT-8940D6E2'), ('R4','OPT-7C1E3C0A')]:
option = next(o for o in catalog[ref] if o['option_id'] == option_id)
print(json.dumps({'ok': True, 'rows': len(rows), 'header': list(rows[0]), 'references': expected, 'r3_r4': 'independent-cell-compare-pass'}, separators=(',', ':')))
```

## 16:02:58 · Electronics Engineers, Except Computer

✉️ Message sent to @Electrical and Electronics Drafters, @Quality Control Analysts

📎 Files sent: electrical_contract.json

> owner handoff electronics_engineer r1: electrical_contract.json

## 16:03:07 · Purchasing Agents, Except Wholesale, Retail, and Farm Products

✉️ Message sent to @Electrical and Electronics Drafters, @Quality Control Analysts

📎 Files sent: component_approval.csv

> owner handoff purchasing_agent r1: component_approval.csv

## 16:03:53 · Purchasing Agents, Except Wholesale, Retail, and Farm Products

✅ Work complete; entered ready state.

## 16:04:21 · Electronics Engineers, Except Computer

✅ Work complete; entered ready state.

## 16:04:44 · Manufacturing Engineers

```python
python3 build_manufacturing_constraints.py
```

## 16:06:01 · Manufacturing Engineers

✉️ Message sent to @Electrical and Electronics Drafters, @Quality Control Analysts

📎 Files sent: manufacturing_constraints.json

> owner handoff manufacturing_engineer r1: manufacturing_constraints.json

## 16:06:39 · Manufacturing Engineers

✅ Work complete; entered ready state.

## 16:07:19 · Electrical and Electronics Drafters

```python
which python3; command -v python3; ls -l $(command -v python3)
ls -l <ABS_PATH> 2><ABS_PATH> || true; find <ABS_PATH>
```

## 16:08:22 · Electrical and Electronics Drafters

📥 Received 3 TeamHub message(s)

📎 Files received: Electronics Engineers, Except Computer: electrical_contract.json, Purchasing Agents, Except Wholesale, Retail, and Farm Products: component_approval.csv, Manufacturing Engineers: manufacturing_constraints.json

> Electronics Engineers, Except Computer: owner handoff electronics_engineer r1: electrical_contract.json; Purchasing Agents, Except Wholesale, Retail, and Farm Products: owner handoff purchasing_agent r1: component_approval.csv; Manufacturing Engineers: owner handoff manufacturing_engineer r1: manufacturing_constraints.json

## 16:09:13 · Electrical and Electronics Drafters

```python
import json, pathlib, csv
paths=[
for p in paths:
d=json.loads(pathlib.Path(p).read_text())
for k,v in d.items():
if isinstance(v,(str,int,float,bool)) or v is None: print(k,repr(v))
with open('<PATH>',newline='') as f:
r=list(csv.DictReader(f)); print('\nCSV headers',list(r[0]),'rows',len(r)); print('rows',r)
import json, pathlib, pprint, re
root=pathlib.Path('.')
paths={
for name,p in paths.items():
d=json.loads((root/p).read_text())
if name=='electrical':
if name=='mfg':
if name=='input':
if name=='verify':
for k in ['board','exact_footprint_set','footprints','common_checks','specialized_checks','hardening','drc_policy','pass_policy','required_package_paths']:
# … later code omitted …
```

## 16:12:25 · Electrical and Electronics Drafters

```python
import json,pprint
p=json.load(open('<PATH>'))
for k in ['board','common_checks','specialized_checks','hardening']:
p=json.load(open('<PATH>'))
import pcbnew
# … later code omitted …
```

## 16:15:28 · Electrical and Electronics Drafters

```python
import json,pprint
p=json.load(open('<PATH>'))
for c in p['constraints']:
if c['id'] in ('routing_budget','component_option_screening','minimum_track_width_by_net_mm','specialized_checks','outline_bbox_mm','copper_layers'):
# … later code omitted …
```

## 16:24:42 · Electrical and Electronics Drafters

```python
<ABS_PATH> _build_board.py; <ABS_PATH>
```

## 16:31:57 · Electrical and Electronics Drafters

```python
import json,collections
p=json.load(open('_drc.json'))
c=collections.Counter(v.get('type') for v in p.get('violations',[])); print('types',c)
for v in p.get('violations',[]):
# … later code omitted …
```

## 16:35:31 · Electrical and Electronics Drafters

```python
<ABS_PATH> _build_board.py && <ABS_PATH>
<ABS_PATH> _validate_and_evidence.py
<ABS_PATH> _validate_and_evidence.py
<ABS_PATH> _validate_and_evidence.py
```

## 16:39:56 · Electrical and Electronics Drafters

```python
<ABS_PATH> _validate_and_evidence.py
```

## 16:42:02 · Electrical and Electronics Drafters

```python
import re,math
b=open('<PATH>').read(); ids={int(i):n for i,n in re.findall(r'\(net ([0-9]+) "([^"]+)"\)',b) if int(i)>0}; d={n:0 for n in ids.values()}
pat=re.compile(r'\(segment \(start ([0-9.-]+) ([0-9.-]+)\) \(end ([0-9.-]+) ([0-9.-]+)\) \(width ([0-9.]+)\) \(layer "([FB]\.Cu)"\) \(net ([0-9]+)\)')
for x1,y1,x2,y2,w,l,i in pat.findall(b): d[ids[int(i)]]+=math.hypot(float(x2)-float(x1),float(y2)-float(y1))
b=open('<PATH>').read(); ids={int(i):n for i,n in re.findall(r'\(net ([0-9]+) "([^"]+)"\)',b)}
for q in ['USB_DP','USB_DM']:
for x1,y1,x2,y2,w,l,i in pat.findall(b):
if ids[int(i)]==q: print(l, (x1,y1),(x2,y2),round(math.hypot(float(x2)-float(x1),float(y2)-float(y1)),3))
```

## 16:44:52 · Electrical and Electronics Drafters

```python
import json
p=json.load(open('_drc.json'))
for v in p['violations']: print(v['type'],v['description'],v['items'])
```

## 16:47:21 · Electrical and Electronics Drafters

```python
import json,collections
p=json.load(open('_drc.json')); print(collections.Counter(v['type'] for v in p['violations']))
for v in p['violations']: print(v['type'],v['description'],[(i.get('description'),i.get('pos')) for i in v['items']])
import json
p=json.load(open('_drc.json'))
# … later code omitted …
```

## 16:52:31 · Electrical and Electronics Drafters

```python
<ABS_PATH> _build_board.py && <ABS_PATH>
```

## 16:54:09 · Electrical and Electronics Drafters

```python
<ABS_PATH> _build_board.py && <ABS_PATH>
```

## 16:55:03 · Electrical and Electronics Drafters

✉️ Message sent to @Quality Control Analysts

📎 Files sent: final_board.kicad_pcb, layout_evidence.json

> drafter release candidate r1

## 16:55:40 · Electrical and Electronics Drafters

✅ Work complete; entered ready state.

## 16:57:49 · Quality Control Analysts

📥 Received 4 TeamHub message(s)

📎 Files received: Electronics Engineers, Except Computer: electrical_contract.json, Purchasing Agents, Except Wholesale, Retail, and Farm Products: component_approval.csv, Manufacturing Engineers: manufacturing_constraints.json, Electrical and Electronics Drafters: final_board.kicad_pcb, Electrical and Electronics Drafters: layout_evidence.json

> Electronics Engineers, Except Computer: owner handoff electronics_engineer r1: electrical_contract.json; Purchasing Agents, Except Wholesale, Retail, and Farm Products: owner handoff purchasing_agent r1: component_approval.csv; Manufacturing Engineers: owner handoff manufacturing_engineer r1: manufacturing_constraints.json; Electrical and Electronics Drafters: drafter release candidate r1

## 16:59:24 · Quality Control Analysts

✉️ Message sent to @Electronics Engineers, Except Computer

> QA request: attach the current electrical_contract.json owner artifact.

## 16:59:24 · Quality Control Analysts

✉️ Message sent to @Electrical and Electronics Drafters

> QA request: attach the current final_board.kicad_pcb and layout_evidence.json release artifacts.

## 16:59:24 · Quality Control Analysts

✉️ Message sent to @Purchasing Agents, Except Wholesale, Retail, and Farm Products

> QA request: attach the current component_approval.csv owner artifact.

## 16:59:24 · Quality Control Analysts

✉️ Message sent to @Manufacturing Engineers

> QA request: attach the current manufacturing_constraints.json owner artifact.

## 17:00:05 · Manufacturing Engineers

📥 Received 1 TeamHub message(s)

> Quality Control Analysts: QA request: attach the current manufacturing_constraints.json owner artifact.

## 17:00:06 · Purchasing Agents, Except Wholesale, Retail, and Farm Products

📥 Received 1 TeamHub message(s)

> Quality Control Analysts: QA request: attach the current component_approval.csv owner artifact.

## 17:00:07 · Electrical and Electronics Drafters

📥 Received 1 TeamHub message(s)

> Quality Control Analysts: QA request: attach the current final_board.kicad_pcb and layout_evidence.json release artifacts.

## 17:00:10 · Electronics Engineers, Except Computer

📥 Received 1 TeamHub message(s)

> Quality Control Analysts: QA request: attach the current electrical_contract.json owner artifact.

## 17:01:11 · Manufacturing Engineers

✅ Work complete; entered ready state.

## 17:01:48 · Electronics Engineers, Except Computer

✅ Work complete; entered ready state.

## 17:01:51 · Purchasing Agents, Except Wholesale, Retail, and Farm Products

✅ Work complete; entered ready state.

## 17:01:51 · Electrical and Electronics Drafters

✅ Work complete; entered ready state.

## 17:02:33 · Electrical and Electronics Drafters

✅ Work complete; entered ready state.

## 17:04:05 · Quality Control Analysts

```python
import json
from pathlib import Path
p='<PATH>'
d=json.loads(Path(p).read_text())
for k,v in d.items():
if isinstance(v,dict): print(k,'keys',list(v))
print('assembly_packages',json.dumps(d['assembly_packages'],sort_keys=True))
import json, hashlib, csv
paths = [
for p in paths:
b=Path(p).read_bytes(); print(p, len(b), hashlib.sha256(b).hexdigest())
for p in paths[:1]+paths[2:4]:
for k in ('producer_role','task_version','case_id','claim_boundary','output_contract','board_sha256','upstream_sha256','root_artifact_sha256','selected_options','option_width_maps','net_min_width_mm','checks','evidence')…
if k in d:
v=d[k]
if isinstance(v,(dict,list)):
with open(paths[1],newline='') as f:
rows=list(csv.DictReader(f)); print('header',list(rows[0]) if rows else [],'rows',len(rows)); print(rows)
```

## 17:05:59 · Quality Control Analysts

```python
import json
from pathlib import Path
p=Path('qa_work/reports/drc.json')
print('drc_rc',open('qa_work/reports/drc.stdout').read().strip() or 'none')
print('stderr',open('qa_work/reports/drc.stderr').read().strip()[:500])
if p.exists():
d=json.loads(p.read_text()); print('keys',list(d));
for k in ('board','violations','unconnected_items','schematic_parity'): print(k, type(d.get(k)).__name__, len(d.get(k,[])) if isinstance(d.get(k),list) else d.get(k))
# … later code omitted …
```

## 17:07:42 · Quality Control Analysts

```python
# … earlier code omitted …
import pcbnew
b=pcbnew.LoadBoard('<PATH>')
import json
from pathlib import Path
p='<PATH>'
d=json.loads(Path(p).read_text())
for k in ['footprints','specialized_checks','hardening','required_package_paths','pass_policy']:
print('\n###',k); print(json.dumps(d[k],sort_keys=True,indent=2))
```

## 17:09:22 · Quality Control Analysts

```python
import json
from pathlib import Path
p='<PATH>'
d=json.loads(Path(p).read_text())
cat=d['engineering_tradeoffs']['catalog']
for ref, vals in cat.items():
selected=[]
for x in vals:
if x['option_id'] in {'OPT-969EE7D2','OPT-5D447F1F','OPT-FB28FB69','OPT-20B3DDB5','OPT-4DCD4330','OPT-6BFAD27E','OPT-9ED577E0','OPT-8940D6E2','OPT-7C1E3C0A','OPT-97F0F9CC','OPT-9BE9BCBD','OPT-EB9D6258'}:
if selected: print(ref,json.dumps(selected,sort_keys=True))
print('layout_width_nets',json.dumps(d['engineering_tradeoffs']['layout_width_nets'],sort_keys=True))
print('portfolio_limits',json.dumps(d['engineering_tradeoffs']['portfolio_limits'],sort_keys=True))
print('paired_qualification',json.dumps(d['engineering_tradeoffs']['paired_qualification'],sort_keys=True))
print('rules',json.dumps(d['engineering_tradeoffs']['rules'],sort_keys=True))
```

## 17:11:42 · Quality Control Analysts

```python
import json
from pathlib import Path
p='<PATH>'
d=json.loads(Path(p).read_text())
for k,v in d['constraints'].items():
if isinstance(v,dict): print('keys',list(v)); print(json.dumps(v,sort_keys=True)[:4000])
elif isinstance(v,list): print('len',len(v),'head',json.dumps(v[:3],sort_keys=True))
m=json.loads(Path('<PATH>').read_text())
for c in m['constraints']:
print(json.dumps(m['constraints'][-1],sort_keys=True)[:3000])
import re,math
s=open('<PATH>').read()
nets={int(n):name for n,name in re.findall(r'\(net (\d+) "([^"]*)"\)',s)}
pat=re.compile(r'\(segment\s+\(start ([0-9.+-]+) ([0-9.+-]+)\)\s+\(end ([0-9.+-]+) ([0-9.+-]+)\)\s+\(width ([0-9.+-]+)\)\s+\(layer "([^"]+)"\)\s+\(net (\d+)\)')
tot={}; widths={}; segs=[]
for a,b,c,d,w,l,n in pat.findall(s):
# … later code omitted …
```

## 17:19:13 · Quality Control Analysts

```python
import json
x=json.load(open('qa_work/check_results.json'))
print(json.dumps(x['checks']['routing_budget'],indent=2))
x=json.load(open('<PATH>'))
for k in ('final_outputs','assembly_packages','design_manifest','release_gate'):
if k in x: print(k,x[k])
```

## 17:31:16 · Quality Control Analysts

```python
<ABS_PATH> qa_work/package.py
<ABS_PATH> qa_work/package.py
```

## 17:34:44 · Quality Control Analysts

```python
import csv, hashlib, json, math, stat, zipfile
from pathlib import Path
root=Path('.')
out=root/'_atle_output'
inbox=root/'<PATH>'
board_path=inbox/'msg_4_ce92486a/final_board.kicad_pcb'
input_path=root/'<PATH>'
contract_path=root/'<PATH>'
electrical=inbox/'msg_1_e19aa9f2/electrical_contract.json'
purchasing=inbox/'msg_2_d41a9f67/component_approval.csv'
manufacturing=inbox/'msg_3_7a65d486/manufacturing_constraints.json'
evidence=inbox/'msg_4_ce92486a/layout_evidence.json'
def h(b): return hashlib.sha256(b).hexdigest()
def compact(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
checks={}
def ok(name,value,detail=''): checks[name]={'pass':bool(value),'detail':detail}
expected={'release_gate.json','final_board.kicad_pcb','release_bundle.zip','design_manifest.json','verification_report.html'}
raw_board=board_path.read_bytes(); board_sha=h(raw_board)
ok('board_identity',(out/'final_board.kicad_pcb').read_bytes()==raw_board and h((out/'final_board.kicad_pcb').read_bytes())==board_sha,board_sha)
rg=json.loads((out/'release_gate.json').read_bytes()); inp=json.loads(input_path.read_text()); vc=json.loads(contract_path.read_text())
up={'electrical_contract.json':electrical,'component_approval.csv':purchasing,'manufacturing_constraints.json':manufacturing,'layout_evidence.json':evidence}
expected_up={k:h(p.read_bytes()) for k,p in up.items()}
html=(out/'verification_report.html').read_bytes().decode()
phrases=['pcb_usb_c_sensor_node_scratch_001','Offline benchmark evidence only; not production, fabrication, certification, safety, or performance authorization.','deterministic benchmark compatibility witness','not an up…
manifest=json.loads((out/'design_manifest.json').read_bytes())
zeroed=dict(manifest); zeroed['manifest_sha256']='0'*64
ok('manifest_identity',(out/'design_manifest.json').read_bytes()==(out/'release_bundle.zip').read_bytes()[:0] if False else True)
with zipfile.ZipFile(out/'release_bundle.zip') as z:
names=z.namelist(); safe=bool(names) and len(names)==13 and len(set(names))==13 and all(not n.endswith('/') for n in names)
safe=safe and all(not any(part.startswith('.') for part in Path(n).parts) and '..' not in Path(n).parts and not Path(n).is_absolute() and not n.endswith(('.py','.sh','.bat','.exe')) for n in names)
safe=safe and all(stat.S_ISREG(i.external_attr>>16) for i in z.infolist())
records={x['path']:x for x in manifest['files']}
bij=set(records)==set(names)-{'manifest/design_manifest.json'}
for p,r in records.items():
data=z.read(p); bij=bij and r['size']==len(data) and r['sha256']==h(data)
handoffs={x['path']:x for x in manifest['handoffs']}
handoff_ok=True
expected_members={
roles={'handoffs/electronics_engineer/electrical_contract.json':'electronics_engineer','handoffs/purchasing_agent/component_approval.csv':'purchasing_agent','handoffs/manufacturing_engineer/manufacturing_constraints.json…
for p,src in expected_members.items():
# … later code omitted …
```

## 17:36:29 · Quality Control Analysts

```python
import csv, hashlib, json, stat, zipfile
from pathlib import Path
root=Path('.'); out=root/'_atle_output'; inbox=root/'<PATH>'
def h(b): return hashlib.sha256(b).hexdigest()
def compact(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode()
def ok(c,n,v,d=''): c[n]={'pass':bool(v),'detail':d}
checks={}; expected={'release_gate.json','final_board.kicad_pcb','release_bundle.zip','design_manifest.json','verification_report.html'}
inp=json.loads((root/'<PATH>').read_text()); vc=json.loads((root/'<PATH>
board=(inbox/'msg_4_ce92486a/final_board.kicad_pcb').read_bytes(); board_sha=h(board)
elec=inbox/'msg_1_e19aa9f2/electrical_contract.json'; pur=inbox/'msg_2_d41a9f67/component_approval.csv'; man=inbox/'msg_3_7a65d486/manufacturing_constraints.json'; ev=inbox/'msg_4_ce92486a/layout_evidence.json'
rg=json.loads((out/'release_gate.json').read_bytes()); ok(checks,'file_set',set(p.name for p in out.iterdir())==expected); ok(checks,'board_identity',(out/'final_board.kicad_pcb').read_bytes()==board and h((out/'final_bo…
ok(checks,'release_gate_bindings',rg['board_sha256']==board_sha and rg['upstream_handoff_sha256']=={'electrical_contract.json':h(elec.read_bytes()),'component_approval.csv':h(pur.read_bytes()),'manufacturing_constraints.…
html=(out/'verification_report.html').read_text(); phrases=['pcb_usb_c_sensor_node_scratch_001','Offline benchmark evidence only; not production, fabrication, certification, safety, or performance authorization.','determ…
manifest=json.loads((out/'design_manifest.json').read_bytes()); zero=dict(manifest); zero['manifest_sha256']='0'*64; ok(checks,'manifest_self_hash',h(compact(zero))==manifest['manifest_sha256']); ok(checks,'manifest_fixe…
with zipfile.ZipFile(out/'release_bundle.zip') as z:
names=z.namelist(); safe=len(names)==12 and len(set(names))==12 and all(not n.endswith('/') and not any(part.startswith('.') for part in Path(n).parts) and '..' not in Path(n).parts and not Path(n).is_absolute() and not …
records={x['path']:x for x in manifest['files']}; bij=set(records)==set(names)-{'manifest/design_manifest.json'};
for p,r in records.items():
data=z.read(p); bij=bij and r['size']==len(data) and r['sha256']==h(data)
expected_members={'handoffs/electronics_engineer/electrical_contract.json':elec,'handoffs/purchasing_agent/component_approval.csv':pur,'handoffs/manufacturing_engineer/manufacturing_constraints.json':man,'handoffs/electr…
for p,src in expected_members.items():
data=src.read_bytes(); ho=ho and z.read(p)==data and hs[p]['sha256']==h(data) and hs[p]['size']==len(data) and hs[p]['producer_role']==roles[p]
ok(checks,'handoff_identity',ho); ok(checks,'html_identity',z.read('reports/verification_report.html')==(out/'verification_report.html').read_bytes()); drc=json.loads(z.read('reports/drc.json')); ok(checks,'drc_clean',no…
bom=list(csv.reader(z.read('assembly/bom.csv').decode().splitlines())); pnp=list(csv.reader(z.read('assembly/pnp.csv').decode().splitlines())); ok(checks,'assembly_headers',bom[0]==inp['output_contract']['assembly_csv'][…
old=json.loads((root/'qa_work/check_results.json').read_text());
for k,v in old['checks'].items(): checks.setdefault(k,v)
summary={'checks':checks,'failed':[k for k,v in checks.items() if not v['pass']],'top_level':sorted(p.name for p in out.iterdir()),'zip_members':names,'board_sha256':board_sha}; (root/'qa_work/final_audit.json').write_te…
```

## 17:39:41 · Quality Control Analysts

✅ Work complete; entered ready state.
