"""Nhạc cụ và khung bài lofi của kênh: mọi bài 88 nhịp/phút, Sol trưởng hoặc Mi thứ, nên nối bài nào sang bài nào ở đầu ô nhịp cũng êm."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'am/cong-cu'))
from ban import *; import nhac as N; from nhac import hz, doc, Bai, pizz, ghita, tranh, nguyet, piano, kem, sao, day_, ma, nem, ukulele, mar, xy, glo
BPM, LAC = 88, .16; O = 4 * 60 / BPM   # O: một ô nhịp, giây
def rhodes(f, d):
    """đàn phím điện mềm"""
    L = min(d + 1.0, 4.5); t = T(L); m = np.exp(-t * 3.2); y = np.sin(PI2 * f * t + (1.1 * m + .16) * np.sin(PI2 * f * t)) + .22 * m ** 2 * np.sin(PI2 * f * 7 * t + .3) * (f < 700) + .20 * np.sin(PI2 * 2 * f * t) * m
    return loc(y * np.exp(-t * 1.05) * np.interp(t, [0, .006, d, L], [0, 1, 1, 0]), 60, 5200, 1) * .30
def tram(f, d): L = d + .12; t = T(L); return (np.sin(PI2 * f * t) + .18 * np.sin(PI2 * 2 * f * t) + .05 * np.sin(PI2 * 3 * f * t)) * np.interp(t, [0, .015, d * .8, L], [0, 1, .75, 0]) * .55
def hop_nhac(f, d): y = gloc(f, 1.5) * .40; z = gloc(f * 2, .6) * .05; y[:len(z)] += z; return y
def but(f, d): return dayBat(f, .5, .35, .28) * .8
def mem(f, d): return kem(f, d) * .8
HOP = {'GM7': 'G3 B3 D4 F#4 G2', 'G': 'G3 B3 D4 G4 G2', 'G/B': 'G3 D4 G4 B4 B1', 'Em7': 'E3 G3 B3 D4 E2', 'Em': 'E3 G3 B3 E4 E2', 'Am7': 'A3 C4 E4 G4 A2', 'D7': 'D3 C4 E4 F#4 D2', 'CM7': 'G3 B3 C4 E4 C2', 'Bm7': 'F#3 A3 B3 D4 B1', 'B7': 'F#3 A3 B3 D#4 B1', 'Cm6': 'G3 A3 C4 Eb4 C2', 'F#0': 'A3 C4 E4 F#4 F#2'}
TRONG = {'nhe': {'k': 'x.........o.....', 'c': '....x.......x...', 'h': 'o.x.o.x.o.x.o.x.'}, 'vua': {'k': 'x.....o...x.....', 'c': '....x.......x..o', 'h': 'x.o.x.o.x.o.x.oo'}, 'day': {'k': 'x..o..x...x..o..', 'c': '....x.......x.o.', 'h': 'xoxoxoxoxoxoxoxo'}, 'nen': {'k': 'x.......x.......'}, 'don': {'k': 'x...x...x...x...', 'c': '..o...o...o...oo', 'h': 'x.x.x.x.x.x.x.x.'}, 'go': {'w': 'x...o.x.....x...', 'h': '..o...o...o...o.'}, 'dan': {'T': 'x.....o...x.....', 't': '......x.....x.x.', 'w': 'x...x...x...x...'}}
def am_trong(k, i):
    if k == 'k': return trongDa(56, .24, .25, 1.7) * .62
    if k == 'c': x = loc(nhieu(.14, i % 6), 900, 5200) * tat(.14, .08) * .42; y = moc(1750, .06, [(1, 1, .025), (2.3, .5, .02)], 2, 1.2) * .30; x[:len(y)] += y; return x
    if k == 'h': return loc(nhieu(.05, i % 7), 6500, 13000) * tat(.05, .03) * .24
    if k == 'w': return moc(980 if i % 2 else 720, .1, [(1, 1, .05), (2.5, .5, .03)], 1, .4) * .26
    return trongDa(96 if k == 't' else 72, .5, .35, 1.5, i % 3) * .55
class LoFi(Bai):
    def __init__(s, o=16, vong=True, duoi=0.): super().__init__(BPM, o, LAC, vong, duoi); s.o = o
    def hop(s, H, tu=0, g=.27, nc=rhodes, kieu='em', bas=.42):
        for i, c in enumerate(H):
            *L, b = HOP[c].split(); t = tu + i * 4
            if kieu == 'em': [s.not_(nc, hz(n), t + o, d, g * a, p) for o, d, a in ((0, 1.6, 1.), (1.5, 1.3, .62), (2.5, 1.3, .5)) for n, p in zip(L, (-.35, .3, -.1, .15))]
            elif kieu == 'dai': [s.not_(nc, hz(n), t, 3.8, g, p) for n, p in zip(L, (-.35, .3, -.1, .15))]
            elif kieu == 'rai': [s.not_(nc, hz((L + L[::-1])[k]) * (1 if k % 4 else 1), t + k * .5, .8, g * (1. if k == 0 else .8), (k % 4 - 1.5) * .2) for k in range(8)]
            elif kieu == 'nhun': [s.not_(nc, hz(n), t + o, .4, g * .9, p) for o in (1, 3) for n, p in zip(L, (-.35, .3, -.1, .15))]
            elif kieu == 'quat': [s.not_(nc, hz(n), t + o, .4, g * (.9 if o % 1 == 0 else .6), .25 - .15 * j, j * .012) for o in (0, 1, 1.5, 2.5, 3, 3.5) for j, n in enumerate(L)]
            if bas:
                f = hz(b)
                if kieu == 'nhun': s.not_(tram, f, t, .7, bas, 0); s.not_(tram, f * 1.5 if f < 90 else f * .75, t + 2, .7, bas * .85, 0)
                else: s.not_(tram, f, t, 1.4, bas, 0); s.not_(tram, f, t + 1.75, .4, bas * .6, 0); s.not_(tram, f * 1.5 if f < 90 else f * .75, t + 2.5, 1.1, bas * .75, 0)
    def nhip(s, ten, tu=0, bar=8, g=1.):
        for k, p in TRONG[ten].items():
            for b in range(bar * 16):
                c = p[b % 16]
                if c != '.': dat(s.x, am_trong(k, b), s.g(tu + b / 4) + R(b).uniform(0, .006), g * {'x': 1., 'o': .5}[c] * R(b + 9).uniform(.88, 1), {'h': .35, 'c': -.05, 'w': .3, 't': -.2, 'T': .15}.get(k, 0), s.vong)
    def ra(s, bang=1.):
        """màu băng cũ: rung cao độ rất nhẹ, bớt chói"""
        x = s.xong(1.5, .18); n = x.shape[1]; i = np.arange(n); k = round(.55 * n / SR); q = i + bang * (26 * np.sin(PI2 * k * i / n) + 5 * np.sin(PI2 * round(5.1 * n / SR) * i / n)); x = np.vstack([np.interp(q % n if s.vong else q, np.arange(n + 1), np.append(c, c[0] if s.vong else 0)) for c in x]); return np.vstack([locv(c, s.vong) for c in x])
def locv(c, vong):
    if not vong: return loc(c, 45, 9000, 1)
    F = np.fft.rfft(c); f = np.maximum(np.fft.rfftfreq(len(c), 1 / SR), 1); return np.fft.irfft(F / np.sqrt(1 + (42 / f) ** 2) / np.sqrt(1 + (f / 9000) ** 2), len(c))
