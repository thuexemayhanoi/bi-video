"""Fetch only the exact authorized voice assets pinned in the manifest, verify Git SHA."""
import concurrent.futures,hashlib,json,pathlib,time,urllib.request
ROOT=pathlib.Path(__file__).resolve().parents[1]
COMMIT='c88ba68d633520b609d64dd347e620274c74669d'
BASE='https://raw.githubusercontent.com/thuexemayhanoi/xalo2097/'+COMMIT+'/'
ENTRIES=[json.loads(line) for p in sorted((ROOT/'tai-san/giong-bi/manifest').glob('*.jsonl')) for line in p.read_text(encoding='utf-8').splitlines()]
assert len(ENTRIES)==629
def fetch(e):
 assert e['src'].startswith(('tai-san/GIONG/','nguon-co-san/nguoi-va-giong/voice_director/'))
 assert e['dest'].startswith(('tai-san/GIONG/','cong-cu/voice_director/'))
 p=(ROOT/e['dest']).resolve()
 assert p.is_relative_to(ROOT) and not p.is_symlink()
 p.parent.mkdir(parents=True,exist_ok=True)
 for i in range(3):
  try:
   raw=p.read_bytes() if p.exists() else urllib.request.urlopen(BASE+e['src'],timeout=45).read()
   assert len(raw)==e['size'] and hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==e['sha'],e['dest']
   if not p.exists(): p.write_bytes(raw)
   return
  except Exception:
   if i==2: raise
   time.sleep(i+1)
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
 list(pool.map(fetch,ENTRIES))
print('Verified all',len(ENTRIES),'pinned files')
