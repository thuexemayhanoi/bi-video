"""Verify source Git hashes and inspect WAV headers; no model, network, or rendering."""
import hashlib, json, wave
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
entries=[json.loads(line) for p in sorted((ROOT/'tai-san/giong-bi/manifest').glob('*.jsonl')) for line in p.read_text(encoding='utf-8').splitlines()]
assert len(entries)==629, len(entries)
errors=[]; fmt=Counter(); durations=[]; v2=0
for e in entries:
 p=ROOT/e['dest']; raw=p.read_bytes()
 if len(raw)!=e['size'] or hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!=e['sha']: errors.append(e['dest'])
 if p.suffix.lower()=='.wav':
  with wave.open(str(p)) as w:
   assert w.getnframes()>0
   fmt[(w.getframerate(),w.getsampwidth(),w.getnchannels())]+=1
   durations.append(w.getnframes()/w.getframerate())
   v2+=('v2' in p.parts)
assert not errors, errors
assert fmt=={(48000,3,1):441} and v2==250,(fmt,v2)
profiles=[]
for d in sorted((ROOT/'tai-san/GIONG').iterdir()):
 if not d.is_dir():continue
 v=json.loads((d/'v2/voice.json').read_text());s=json.loads((d/'v2/status.json').read_text())
 assert s['trang_thai']=='Đạt' and s['diem_qa']>=70
 profiles.append({'id':v['ma'],'role':v['nhan_vat'],'voice':v['giong_goc'],'qa_source':s['diem_qa'],'license':s['giay_phep'],'reference':str((d/'v2/voice.json').relative_to(ROOT))})
assert len(profiles)==25
out={'source_commit':'c88ba68d633520b609d64dd347e620274c74669d','verified_files':len(entries),'wav':441,'v2_wav':v2,'wav_format':'48 kHz PCM24 mono','duration_seconds':round(sum(durations),2),'profiles':profiles,'qa_scope':'Git SHA and WAV technical checks; source V2 QA machine-based, no new human listening. V3 reference only.'}
(ROOT/'tai-san/giong-bi/QA-IMPORT.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS', len(entries),'files;',len(profiles),'roles;',sum(fmt.values()),'WAV; total',out['duration_seconds'],'seconds')
