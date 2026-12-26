"""Sinh toàn bộ 168 tiếng ra tai-san/am/*.ogg và đo chất lượng.
    python3 lam-am.py [mã hoặc nhóm ...]      kết quả đo ghi vào tai-san/am/do-am.json"""
import sys, json, pathlib, subprocess, time, re, unicodedata, traceback
from multiprocessing import Pool
import numpy as np, soundfile as sf
from ban import *; import nen, hieu, nhac
GOC = pathlib.Path(__file__).resolve().parent.parent; DM = json.loads((GOC.parent / 'danh-muc.json').read_text('utf8')); RA = GOC / 'tep'; RA.mkdir(exist_ok=True)
def kweight(x):
    """độ lớn cảm nhận theo ITU-R BS.1770 (LUFS), khối 400 ms có cổng"""
    from scipy.signal import lfilter
    y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x); y = lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], y)
    n = int(.4 * SR); h = n // 4; y = np.pad(y, ((0, 0), (0, max(0, n - y.shape[1])))); P = np.array([(y[:, i:i + n] ** 2).mean(1).sum() for i in range(0, y.shape[1] - n + 1, h)]); L = -.691 + 10 * np.log10(P + 1e-12)
    P1 = P[L > -70]; 
    if not len(P1): return -99.
    g = -.691 + 10 * np.log10(P1.mean()) - 10; P2 = P[(L > -70) & (L > g)]; return float(-.691 + 10 * np.log10(P2.mean()))
def dinhThat(x): return float(20 * np.log10(max(np.max(np.abs(resample_poly(c, 4, 1))) for c in x) + 1e-9))
def master(x, muc, tran=-2., vong=False):
    x = np.nan_to_num(x); x = np.vstack([nen.locVong(c, 28, 2e5) if vong else loc(c, 28, None) for c in x]); r = ((x[0] ** 2).mean() + 1e-12) / ((x[1] ** 2).mean() + 1e-12); x = x * np.array([[r ** -.25], [r ** .25]])  # bỏ rung dưới 28 Hz, cân hai bên tai
    g = 10 ** ((muc - kweight(x)) / 20); x = x * g; p = 10 ** (tran / 20)
    for _ in range(3):
        d = dinhThat(x)
        if d <= tran: break
        # nén đỉnh mềm rồi hạ phần còn vượt
        k = p * .7; a = np.abs(x); x = np.where(a > k, np.sign(x) * (k + (p * .97 - k) * np.tanh((a - k) / (p * .97 - k))), x); d = dinhThat(x)
        if d > tran: x *= 10 ** ((tran - d) / 20)
    return x
def ghi(f, x, d):
    with sf.SoundFile(f, 'w', SR, x.shape[0], 'VORBIS', format='OGG') as o:
        o.title = d['ten']; o.artist = 'Bi Đến Rồi'; o.comment = 'Am thanh do may tao (tong hop bang ma, giong nguoi neu co la giong AI VieNeu-TTS)'; y = x.T.astype(np.float32); [o.write(y[i:i + SR]) for i in range(0, len(y), SR)]  # ghi từng giây: ghi cả bài một lúc làm libsndfile sập
def ten_(d): return d['ten'].split(': ', 1)[1]
def lam(d):
    t0 = time.time(); n, k = ten_(d), d['con']; vong = False
    try:
        if k == 'Tiếng nền': x = nen.trong(1); x = nen_(n, int(d['ma'][2:])); muc, vong = -27., True
        elif k == 'Tiếng hiệu ứng': x = hieu.HU[n](); muc = -16.
        elif k == 'Tiếng con vật': x = hieu.CV[n](); muc = -16.
        elif k == 'Nhạc nền': x = nhac.NHAC[n](); muc = -18.; vong = n not in ('căng thẳng tăng dần', 'chiến thắng', 'kết phim dí dỏm')
        else: x = hieu.CHUNG[n](); muc = -15.
        x = np.atleast_2d(x); x = np.vstack([x, x]) if x.shape[0] == 1 else x
        if not vong:
            e = np.max(np.abs(x), 0); i = np.nonzero(e > np.max(e) * 10 ** (-52 / 20))[0]; a, b = max(0, i[0] - 240), min(x.shape[1], i[-1] + 2400); x = x[:, a:b].copy(); f = min(2400, x.shape[1] // 4); x[:, -f:] *= np.linspace(1, 0, f); x[:, :48] *= np.linspace(0, 1, 48)
        x = master(x, muc, vong=vong); f = RA / f"{d['ma']}.ogg"; ghi(f, x, d)
        y, _ = sf.read(f); y = y.T; m = {'ma': d['ma'], 'ten': d['ten'], 'con': k, 'giay': round(y.shape[1] / SR, 2), 'lufs': round(kweight(y), 1), 'dinh': round(dinhThat(y), 1), 'kb': f.stat().st_size // 1024, 'vong': vong}
        m['lang_dau_ms'] = int(np.argmax(np.max(np.abs(y), 0) > .01) / 48); m['lech_1_chieu'] = round(float(np.abs(y.mean(1)).max()), 5); m['can_doi'] = round(float(10 * np.log10((y[0] ** 2).mean() / (y[1] ** 2).mean() + 1e-12)), 1)
        if vong:  # chỗ nối vòng có vấp không: so bước nhảy ở mối nối với bước nhảy thường
            j = np.concatenate([y[:, -2400:], y[:, :2400]], 1); D = np.abs(np.diff(j, axis=1)).max(0); m['vap'] = round(float(D[2399] / (np.percentile(D, 99) + 1e-9)), 2); a, b = (y[:, -4800:] ** 2).mean(), (y[:, :4800] ** 2).mean(); m['lech_noi_db'] = round(float(10 * np.log10(a / b)), 1)
        m['ms'] = int((time.time() - t0) * 1000); return m
    except Exception as e: return {'ma': d['ma'], 'ten': d['ten'], 'loi': traceback.format_exc()[-600:]}
def nen_(n, sd): return nen.NEN and lam_nen(n, sd)
def lam_nen(n, sd): s = nen.Nen(sd); nen.NEN[n](s); v = nen.VANG.get(n); return s.xong(*v) if v else s.x
if __name__ == '__main__':
    chon = sys.argv[1:]; L = [d for d in DM if d['ma'].startswith('AT') and (not chon or d['ma'] in chon or d['con'] in chon)]
    f = GOC / 'do-am.json'; cu = {m['ma']: m for m in json.loads(f.read_text('utf8'))} if f.exists() else {}
    with Pool(2) as p:
        for m in p.imap_unordered(lam, L, chunksize=2):
            if 'loi' in m: print('LỖI', m['ma'], m['ten'], m['loi'])
            else: cu[m['ma']] = m
    f.write_text(json.dumps([cu[k] for k in sorted(cu)], ensure_ascii=False, indent=0), 'utf8'); print(len(L), 'tiếng, tổng', len(cu), 'KB', sum(m['kb'] for m in cu.values()))
