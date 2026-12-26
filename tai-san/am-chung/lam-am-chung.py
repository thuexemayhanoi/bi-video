"""Kết xuất bộ âm thanh dùng chung ra tep/*.ogg và đo chất lượng.   python3 lam-am-chung.py [mã ...]"""
import sys, json, pathlib, importlib.util, soundfile as sf
from multiprocessing import Pool
G = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(G))
from lofi import *; import nhac18, hieu40
_s = importlib.util.spec_from_file_location('lam_am', G.parent / 'am/cong-cu/lam-am.py'); LA = importlib.util.module_from_spec(_s); _s.loader.exec_module(LA)
RA = G / 'tep'
def lam(ma):
    nh = ma.startswith('NC')
    if nh: ten, dung, f = nhac18.TEN[ma]; nhom, vong, muc = 'Nhạc', ma not in ('NC16', 'NC17', 'NC18'), -18.
    else: ten, nhom, dung, f = hieu40.HU[ma]; vong, muc = False, -16.
    x = np.atleast_2d(f()); x = np.vstack([x, x]) if len(x) == 1 else x
    if not vong:
        e = np.abs(x).max(0); i = np.nonzero(e > e.max() * 10 ** (-52 / 20))[0]; x = x[:, max(0, i[0] - 48):i[-1] + 1200].copy(); k = min(2400, x.shape[1] // 5); x[:, -k:] *= np.linspace(1, 0, k)
    x = LA.master(x, muc, vong=vong); LA.ghi(RA / f'{ma}.ogg', x, {'ten': ten}); y, _ = sf.read(RA / f'{ma}.ogg'); y = y.T
    r = {'ma': ma, 'ten': ten, 'nhom': nhom, 'dung': dung, 'giay': round(y.shape[1] / SR, 2), 'lufs': round(LA.kweight(y), 1), 'dinh': round(LA.dinhThat(y), 1), 'vong': vong, 'kb': (RA / f'{ma}.ogg').stat().st_size // 1024}
    if nh: r['nhip'] = 88; r['o_nhip'] = nhac18.BPM and round(y.shape[1] / SR / O, 2)
    if vong: D = np.abs(np.diff(np.concatenate([y[:, -2400:], y[:, :2400]], 1), axis=1)).max(0); r['vap'] = round(float(D[2399] / (np.percentile(D, 99) + 1e-9)), 2)
    r['tan_sang'] = round(float(10 * np.log10((loc(y.mean(0), 3000) ** 2).mean() / ((y.mean(0) ** 2).mean() + 1e-12) + 1e-9)), 1); return r
if __name__ == '__main__':
    RA.mkdir(exist_ok=True); L = sys.argv[1:] or list(nhac18.TEN) + list(hieu40.HU); f = G / 'danh-muc.json'; cu = {m['ma']: m for m in json.loads(f.read_text('utf8'))} if f.exists() else {}
    with Pool(2, maxtasksperchild=1) as p:
        for m in p.imap_unordered(lam, L): cu[m['ma']] = m
    f.write_text('[\n' + ',\n'.join(json.dumps(cu[k], ensure_ascii=False) for k in sorted(cu, key=lambda k: (k[0] != 'N', k))) + '\n]\n', 'utf8'); print(len(cu), 'tiếng', sum(m['kb'] for m in cu.values()), 'KB')
