"""Sinh tiếng AT169–393 và nhạc NH001–109 của kho phim dài ra tai-san/am/dai/*.ogg, đo và chấm điểm máy.
    python3 dai/lam_dai.py [AT|NH|mã ...]        đo ghi vào tai-san/am/dai/do-am.json
Điểm máy tối đa 8 vì chưa có người nghe: trừ khi sai độ lớn, vượt đỉnh, lặng đầu, lệch tai, vấp chỗ nối vòng, quá ngắn, hoặc giống tiếng khác."""
import sys, json, pathlib, time, traceback
O = pathlib.Path(__file__).resolve().parent; sys.path[:0] = [str(O), str(O.parent)]
from multiprocessing import Pool
import numpy as np, soundfile as sf
from ban import *; import nen, importlib.util as iu
_s = iu.spec_from_file_location('lam_am', O.parent / 'lam-am.py'); LA = iu.module_from_spec(_s); _s.loader.exec_module(LA)
GOC = O.parent.parent; RA = GOC / 'dai'; RA.mkdir(exist_ok=True); DM = [d for d in json.loads((GOC.parent / 'danh-muc-dai.json').read_text('utf8')) if d['ma'][:2] in ('AT', 'NH')]
_f = RA / 'nghe-am.json'; TAI = json.loads(_f.read_text('utf8')) if _f.exists() else {}
def dau_van(y):
    """dấu vân tiếng: phổ 24 dải theo 12 đoạn thời gian, để tìm hai tiếng giống nhau"""
    m = y.mean(0); m = resample_poly(m, 1, 3); n = 1024; k = max(1, (len(m) - n) // 512 + 1); m = np.pad(m, (0, max(0, n - len(m)))); S = np.array([np.abs(np.fft.rfft(m[i * 512:i * 512 + n] * np.hanning(n))) ** 2 for i in range(k)]); f = np.fft.rfftfreq(n, 1 / 16000); E = np.geomspace(60, 7800, 25)
    B = np.array([S[:, (f >= a) & (f < b)].sum(1) if ((f >= a) & (f < b)).any() else S[:, np.argmin(abs(f - a))] for a, b in zip(E, E[1:])]).T; B = np.log10(B + 1e-9); q = np.array_split(B, 12) if len(B) >= 12 else [B[min(len(B) - 1, i * len(B) // 12)][None] for i in range(12)]; V = np.array([a.mean(0) for a in q]); V -= V.mean(); return (V / (V.std() + 1e-9)).astype(np.float32).ravel()
def lam(d):
    t0 = time.time(); vong = False
    try:
        if d['ma'][:2] == 'AT':
            import hieu_dai as H, hieu_lo2 as H2; H.NEN_DAI.update(H2.NEN); H.H.update(H2.H)
            if d['ten'] in H.NEN_DAI: s = nen.Nen(int(d['ma'][2:])); H.NEN_DAI[d['ten']](s); v = H.VANG_DAI.get(d['ten']); x = s.xong(*v) if v else s.x; muc, vong = -27., True
            else: x = H.H[d['ten']](); muc = -16.
        else:
            import nhac_dai as M; x, vong = M.bai(d['ma']); muc = -18.
        x = np.atleast_2d(np.nan_to_num(x)); x = np.vstack([x, x]) if x.shape[0] == 1 else x
        if not vong: e = np.max(np.abs(x), 0); i = np.nonzero(e > np.max(e) * 10 ** (-46 / 20))[0]; a, b = max(0, i[0] - 240), min(x.shape[1], i[-1] + 2400); x = x[:, a:b].copy(); f = min(2400, x.shape[1] // 4); x[:, -f:] *= np.linspace(1, 0, f); x[:, :48] *= np.linspace(0, 1, 48)
        f = RA / f"{d['ma']}.ogg"; x = LA.master(x, muc, vong=vong)
        for _ in range(8):  # tiếng gõ ngắn: nén đỉnh mềm từng chút tới khi đủ độ lớn
            if LA.kweight(x) > muc - 1.2: break
            p = np.max(np.abs(x)) + 1e-9; x = LA.master(np.tanh(x / p * 1.7) * p, muc, vong=vong)
        ghi(f, x, d); y, _ = sf.read(f); y = y.T
        if LA.dinhThat(y) > -1.2: x = x * 10 ** ((-1.6 - LA.dinhThat(y)) / 20); ghi(f, x, d); y, _ = sf.read(f); y = y.T
        m = {'ma': d['ma'], 'ten': d['ten'], 'giay': round(y.shape[1] / SR, 2), 'muc': muc, 'lufs': round(LA.kweight(y), 1), 'dinh': round(LA.dinhThat(y), 1), 'kb': f.stat().st_size // 1024, 'vong': vong, 'lang_dau_ms': int(np.argmax(np.max(np.abs(y), 0) > .008) / 48), 'can_doi': round(float(10 * np.log10((y[0] ** 2).mean() / (y[1] ** 2).mean() + 1e-12)), 1)}
        if vong: j = np.concatenate([y[:, -2400:], y[:, :2400]], 1); D = np.abs(np.diff(j, axis=1)).max(0); m['vap'] = round(float(D[2399] / (np.percentile(D, 99) + 1e-9)), 2); m['lech_noi_db'] = round(float(10 * np.log10((y[:, -4800:] ** 2).mean() / (y[:, :4800] ** 2).mean())), 1)
        m['van'] = dau_van(y).tolist(); m['ms'] = int((time.time() - t0) * 1000); return m
    except Exception: return {'ma': d['ma'], 'ten': d['ten'], 'loi': traceback.format_exc()[-700:]}
def ghi(f, x, d):
    """nhạc dài ghi gọn hơn (~90 kbps) cho nhẹ kho"""
    if d['ma'][0] == 'A': return LA.ghi(f, x, d)
    with sf.SoundFile(f, 'w', SR, 2, 'VORBIS', format='OGG', compression_level=.68) as o: o.title = d['ten']; o.artist = 'Bi Đến Rồi'; o.comment = 'Nhac tu soan, may tong hop bang ma'; y = x.T.astype(np.float32); [o.write(y[i:i + SR]) for i in range(0, len(y), SR)]
NGUOI = 'speech|conversation|crowd|chant|shout|cheer|laugh|chuckle|echo|child|narration|singing|mantra|chatter|yell|babbling'
CHO = {k: v for ks, v in (('169 177 181 182 185 188 193 217 234 240 241 247 249 252 256 262 263 265 276 285 287 288 292 304 306 307 311 317 334 335 337 342 343 349 350 355 356 359 360 363 365 377 380 381 384 385 386 388 390 391', NGUOI),
 ('171 202 253', 'wind|whoosh|waves|noise'), ('172 211 244 277 316 392', 'water|ocean|waves|rain|stream|liquid|splash|drip|gurgl|trickle'), ('191', 'snor'), ('207 228 229 232 235', 'engine|vehicle|motor|idling|car|propeller|machine'), ('246', 'vacuum|noise|engine|motor'), ('251', 'duck|quack'), ('215 224 317', 'chicken|cluck|fowl|quack|animal|rooster|speech'), ('227', 'cricket|insect|owl|frog|wind|ocean'),
 ('260', 'crunch|crackl|chew|firecracker|bite'), ('272 273 278', 'thunder|rain|crackl|sizz|explosion'), ('275 376', 'rain|drop|water|bird|dog|animal|whimper'), ('305', 'siren|groan|alarm'), ('310', 'bird|chirp|bat|mouse|squeak|insect'), ('312', 'insect|cicada|cricket|buzz|rain'), ('318 393', 'mosquito|fly|insect'), ('364', 'frog|croak|speech'), ('375', 'dog|bark|bow|animal'), ('331 332', 'howl|dog|whimper|animal|wolf|theremin'), ('389', 'whistle|alarm|buzzer'), ('183 326', 'explosion|boom|burst|gun|firework|eruption|fusillade'), ('344', 'sneeze|wind|speech'), ('359', 'cough|speech')) for k in ks.split()}
def cham(m, giong):
    s, L = 8., []
    def tru(k, ly): nonlocal s; s -= k; L.append(ly)
    e = abs(m['lufs'] - m['muc'])
    if e > 4: tru(1.5, f'độ lớn lệch {e:.1f} dB')
    elif e > 2: tru(.5, f'độ lớn lệch {e:.1f} dB')
    if m['dinh'] > -1: tru(1, 'đỉnh vượt -1 dB')
    if not m['vong'] and m['lang_dau_ms'] > 150: tru(.5, f"lặng đầu {m['lang_dau_ms']} ms")
    if abs(m['can_doi']) > 4: tru(.5, 'lệch hai tai')
    if m['giay'] < .3: tru(1, 'quá ngắn')
    if m['vong'] and (m['vap'] > 1.6): tru(1, 'vấp chỗ nối')
    if m['vong'] and m['ma'][0] == 'A' and abs(m['lech_noi_db']) > 6: tru(.5, 'to nhỏ lệch chỗ nối')
    q = CHO.get(m['ma'][2:]) if m['ma'][0] == 'A' else None
    if q and m['ma'] in TAI and not any(w in a.lower() for a, _ in TAI[m['ma']] for w in q.split('|')): tru(.5, 'máy nghe chưa nhận đúng loại')
    if giong[0] > (.97 if m['ma'][0] == 'A' else .955): tru(1.5, f'giống {giong[1]} ({giong[0]:.3f})')
    return s, L
if __name__ == '__main__':
    C = sys.argv[1:]; L = [d for d in DM if not C or d['ma'] in C or d['ma'][:2] in C]; f = RA / 'do-am.json'; cu = json.loads(f.read_text('utf8')) if f.exists() else {}; vf = pathlib.Path('/tmp/van-dai.json'); van = json.loads(vf.read_text()) if vf.exists() else {}; loi = 0
    with Pool(2) as p:
        for m in p.imap_unordered(lam, L, chunksize=1):
            if 'loi' in m: loi += 1; print('LỖI', m['ma'], m['ten'], m['loi'].strip().split('\n')[-1], '|', m['loi'].strip().split('\n')[-3][-150:], flush=True)
            else: van[m['ma']] = m.pop('van'); cu[m['ma']] = m
    vf.write_text(json.dumps(van)); K = sorted(cu); V = {k: np.array(van[k]) for k in K if k in van}
    for h in ('AT', 'NH'):
        Q = [k for k in K if k[:2] == h and k in V]
        if not Q: continue
        A = np.array([V[k] for k in Q]); G = A @ A.T / A.shape[1]; np.fill_diagonal(G, -1)
        for i, k in enumerate(Q): j = int(G[i].argmax()); g = (float(G[i, j]), Q[j]); s, ly = cham(cu[k], g); cu[k].update(diem=s, ly_do=ly, giong_nhat=[g[1], round(g[0], 3)], nghe='máy đo, chưa có người nghe')
    f.write_text(json.dumps(cu, ensure_ascii=False, indent=0), 'utf8'); print(len(L), 'tiếng', loi, 'lỗi; tổng', len(cu), 'KB', sum(m['kb'] for m in cu.values()))
    for k in K:
        if cu[k].get('ly_do'): print(k, cu[k]['ten'], cu[k]['diem'], cu[k]['ly_do'])
