"""Đọc lời phim dài: người kể bằng giọng MC Bi đã khóa, vai khác bằng giọng trong giong-vai.json.
    VIENEU_DIR=<thư mục có vieneu_tts.py> ~/.vieneu-tts/venv/bin/python xuong/dai/doc.py <thư mục tạm> [--phan 2/5]
--phan: chỉ đọc một phần các khối, để nhiều máy cùng đọc; chạy lại không có --phan thì ghép thành giong.flac, giong.json. Khối nào không đổi chữ thì dùng lại."""
import sys, json, hashlib, pathlib, importlib.util, subprocess, tempfile, time
G = pathlib.Path(__file__).resolve().parents[2]; s = importlib.util.spec_from_file_location('dg', G / 'cong-cu/doc-giong-mc.py'); dg = importlib.util.module_from_spec(s); s.loader.exec_module(dg); np, sf, vt, tp, aq, SR = dg.np, dg.sf, dg.vt, dg.tp, dg.aq, dg.SR
V = json.loads((G / 'xuong/dai/giong-vai.json').read_text('utf8'))['vai']; A = sys.argv[1:]; phan = list(map(int, A.pop(A.index('--phan') + 1).split('/'))) if '--phan' in A else None; d = pathlib.Path([a for a in A if a[:2] != '--'][0])
kho = d / 'cum'; kho.mkdir(parents=True, exist_ok=True); L = json.loads((d / 'loi.json').read_text('utf8')); khoa = hashlib.md5(json.dumps(dg.C, sort_keys=True).encode()).hexdigest()[:8]; t0 = time.time(); _may = {}
def may():
    if not _may:
        m = vt.Engine(dg.N['precision']); _may.update(m=m, lex=tp.Lexicon.load(None), mc=dg.pha_giong(m.tts), mau=m.speaker_embedding(sf.read(dg.BI / 'mau-goc-mc.flac', dtype='float32')[0]), asr=vt.make_asr(type('A', (), dict(asr=True, asr_model=None, threads=0))))
    return _may
def loc(x, af):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', af, '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-'], input=np.asarray(x, np.float32).tobytes(), capture_output=True, check=True).stdout; return np.frombuffer(p, np.float32).copy()
HIEU = {'robot': 'afftfilt=real=\'hypot(re,im)*sin(0)\':imag=\'hypot(re,im)*cos(0)\':win_size=512:overlap=0.75,highpass=f=180,lowpass=f=6500,volume=2.2', 'vang': 'aecho=0.8:0.6:70|130:0.22|0.12,equalizer=f=140:t=q:w=1:g=3', 'nhay': 'chorus=0.7:0.9:22|31:0.35|0.28:0.9|1.3:1.6|2.1,equalizer=f=180:t=q:w=1:g=3', 'xa': 'highpass=f=350,lowpass=f=3200,aecho=0.8:0.5:60:0.2'}
def doc_vai(ten, chu):
    M = may(); g = V[ten]; m, lex, asr = M['m'], M['lex'], M['asr']; noi = tp.to_spoken(chu, lex); ch = m.norm(noi); tot = None; giong = M['mc'] if g['giong'] == 'MC' else m.tts.get_preset_voice(g['giong'])
    for i, seed in enumerate((11, 29, 47, 83, 101)):
        np.random.seed(seed); x = np.asarray(m.tts.infer(noi, voice=giong, apply_watermark=False, temperature=.85, **({'phoneme_dict': lex.phoneme} if lex.phoneme else {})), np.float32); x = dg.rut_nghi(x); sai = aq.cer(ch, m.norm(tp.to_spoken(asr.transcribe(x, SR), lex))); toc = tp.count_syllables(ch) / (len(x) / SR); diem = sai + max(0, 2.6 - toc) * .3 + max(0, toc - 6.6) * .3
        if tot is None or diem < tot[0]: tot = (diem, x, dict(seed=seed, sai_loi=round(sai, 2), dat=bool(sai <= .16)))
        if sai <= .06: break
    r = g['cao']; toc = tp.count_syllables(ch) / (len(tot[1]) / SR); nhanh = min(max(g['nhanh'], 4.0 / toc), 1.45, max(1., 6.0 / toc))
    x = loc(np.concatenate([tot[1] / (np.abs(tot[1]).max() + 1e-6) * .6, np.zeros(SR // 8, np.float32)]), f'rubberband=pitch={r}:tempo={nhanh}:formant=shifted:pitchq=quality,highpass=f=75' + (',' + HIEU[g['hieu']] if g.get('hieu') else '') + ',acompressor=threshold=-22dB:ratio=2.4:attack=10:release=130:makeup=2')
    k = np.flatnonzero(np.abs(x) > .012); x = x[:min(len(x), k[-1] + SR // 12)] if len(k) else x; return x, tot[2]
def ruc(x):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=np.concatenate([x, x, x]).astype(np.float32).tobytes(), capture_output=True).stderr.decode(); return float(p.split('I:')[-1].split('LUFS')[0])
M, P, t = [], [], 0.
for i, o in enumerate(L):
    if phan and i % phan[1] != phan[0] - 1: continue
    chu, vai = o['chu'], o['vai']; h = hashlib.md5((khoa + (json.dumps({k: v for k, v in V[vai].items() if k in ('giong', 'cao', 'nhanh', 'hieu')}, sort_keys=True, ensure_ascii=False) if vai else '') + chu).encode()).hexdigest()[:14]; f = kho / f'{h}.npy'
    if f.exists(): x = np.load(f); kq = json.loads((kho / f'{h}.json').read_text('utf8'))
    else:
        if vai: x, kq = doc_vai(vai, chu)
        else: q = may(); x, kq = dg.doc_cau(q['m'], q['mc'], q['mau'], q['asr'], q['lex'], tp.to_spoken(chu, q['lex']))
        if vai or phan is not None or 1:   # đưa mọi khối về cùng độ lớn, khỏi câu to câu nhỏ
            v = ruc(x); x = x * 10 ** ((-19 - v) / 20) if v > -60 else x; x = np.clip(x, -.98, .98)
        np.save(f, x.astype(np.float32)); (kho / f'{h}.json').write_text(json.dumps(kq), 'utf8')
    if not kq['dat']: print('  nghe lại:', vai or 'MC', chu[:70], kq, flush=True)
    M.append(dict(bat_dau=round(t, 3), ket_thuc=round(t + len(x) / SR, 3), chu=chu, vai=vai, **kq)); P += [x, np.zeros(int(.3 * SR), np.float32)]; t += len(x) / SR + .3
if phan: print(f'phần {phan}: {len(M)} khối, {t:.0f} giây lời, {time.time() - t0:.0f} giây đọc'); sys.exit()
with tempfile.TemporaryDirectory() as tam: dg.lam_am(np.concatenate(P), str(d / 'giong.wav'), tam)
y, _ = sf.read(d / 'giong.wav', dtype='float32'); sf.write(d / 'giong.flac', y, SR, subtype='PCM_16'); (d / 'giong.wav').unlink(); (d / 'giong.json').write_text(json.dumps(M, ensure_ascii=False, indent=1), 'utf8')
print(f'{d.name}: {t:.0f} giây lời, {sum(m["dat"] for m in M)}/{len(M)} khối đạt, {time.time() - t0:.0f} giây', flush=True)
