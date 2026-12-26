"""16 bản nhạc nền tự sáng tác, nhạc cụ tổng hợp từ công thức."""
from ban import *
TEN = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def hz(n):
    m = TEN[n[0]] + (n[1] == '#') - (n[1] == 'b'); return 440 * 2 ** ((m + 12 * (int(n[-1]) + 1) - 69) / 12)
def doc(s):
    """'E5/.5 -/1 | ...' -> [(phách, tần số, dài)]"""
    o, t = [], 0.
    for bar in s.split('|'):
        for w in bar.split(): n, d = w.split('/'); d = float(d); (o.append((t, hz(n), d)) if n != '-' else 0); t += d
    return o, t
HOP = {'': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 10), 'M7': (0, 4, 7, 11), 'm7': (0, 3, 7, 10), '5': (0, 7, 12)}
def hop(c, q=3):
    g = c[:2] if len(c) > 1 and c[1] in '#b' else c[:1]; return hz(g + str(q)), [2 ** (i / 12) for i in HOP[c[len(g):]]]
# ---- nhạc cụ: f, giây -> mono ----
def bao(d, a, r, giu=1.): n = int((d + r) * SR); e = np.ones(n) * giu; A = max(1, int(a * SR)); e[:A] = np.linspace(0, 1, A); r_ = int(r * SR); e[-r_:] *= np.linspace(1, 0, r_) ** 1.6; return e
def pizz(f, d): return dayBat(f, .55, .28, .32) * 1.1
def ghita(f, d): return dayBat(f, 1.8, .42, 1.8) * .8
def tranh(f, d): x = dayBat(f * 1., 1.6, .75, 1.3); return x * .8
def nguyet(f, d): return dayBat(f, .9, .55, .6) * .9
def piano(f, d):
    L = 2.6; t = T(L); y = sum(np.sin(PI2 * f * k * np.sqrt(1 + .0004 * k * k) * t + k) / k ** 1.25 * 10 ** (-3 * t / (3.4 / (1 + .28 * k) * (262 / f) ** .4)) for k in range(1, 13) if f * k < 16000); g = min(L, d + .5); e = np.ones(len(t)); i = int(g * SR); e[i:] = np.exp(-np.arange(len(t) - i) / (.10 * SR)); return (y + .10 * loc(R(3).standard_normal(len(t)), 300, 3000) * tat(L, .04)) * e * hinh(len(t), .003, .1) * .42
def kem(f, d):  # clarinet
    e = bao(d * .86, .03, .07); t = np.arange(len(e)) / SR; p = PI2 * f * t + .035 * np.sin(PI2 * 5.2 * t) * np.minimum(1, t * 3) * f / 60; return loc(sum(a * np.sin(p * k) for k, a in ((1, 1), (2, .06), (3, .42), (4, .05), (5, .22), (7, .13), (9, .07)) if f * k < 18000) + .02 * R(1).standard_normal(len(e)), 90, 6000, 1) * e * .42
def sao(f, d, luyen=True):  # sáo trúc
    e = bao(d * .93, .05, .10); n = len(e); t = np.arange(n) / SR; q = f * (1 + .011 * np.sin(PI2 * 5.4 * t) * np.clip(t * 2.4 - .35, 0, 1)); 
    if luyen: q = q * (1 - .055 * np.exp(-t * 34))
    p = pha(q); return (np.sin(p) + .30 * np.sin(2 * p) + .10 * np.sin(3 * p) + .35 * loc(R(int(f)).standard_normal(n), f * .9, f * 3.5, 1) * .35) * e * (1 - .12 * np.sin(PI2 * 5.4 * t)) * .42
def kenTrong(f, d):  # tuba, bassoon trầm
    e = bao(d * .72, .015, .09); t = np.arange(len(e)) / SR; return loc(sum(np.sin(PI2 * f * k * t) / k ** 1.05 for k in range(1, 12)), 40, 900 + f * 3, 1) * e * (.7 + .5 * np.exp(-t * 9)) * .55
def ken(f, d):  # kèn đồng
    e = bao(d * .85, .028, .08); t = np.arange(len(e)) / SR; b = 1 - np.exp(-t * 22); x = sum(np.sin(PI2 * f * k * t * (1 + .0015 * np.sin(PI2 * 5 * t)) + k * .2) * k ** -.75 * b ** (k * .28) for k in range(1, 18) if f * k < 15000); return loc(x, 120, 5200, 1) * e * .22
def day_(f, d):  # dàn dây
    e = bao(d, .16, .30); t = np.arange(len(e)) / SR; x = sum(rang(f * c * (1 + .003 * np.sin(PI2 * (5 + i * .3) * t + i)), 16, 1.15) for i, c in enumerate((.9965, 1.0, 1.0042))); return loc(x, 100, 3200, 1) * e * .11
def dayNgat(f, d): e = bao(.09, .012, .10); t = np.arange(len(e)) / SR; return loc(rang(f * np.ones(len(e)), 20, 1.) + rang(f * 1.004 * np.ones(len(e)), 20, 1.), 90, 3600, 1) * e * .22
def ma(f, d):  # tiếng ngân kiểu đàn theremin
    e = bao(d, .12, .25); t = np.arange(len(e)) / SR; p = pha(f * (1 + .018 * np.sin(PI2 * 5.6 * t) * np.clip(t * 2, 0, 1))); return (np.sin(p) + .12 * np.sin(2 * p)) * e * .30
def nem(f, d): e = bao(d, .7, 1.1); t = np.arange(len(e)) / SR; return (np.sin(PI2 * f * t) + .5 * np.sin(PI2 * f * 1.003 * t + 1) + .22 * np.sin(PI2 * 2 * f * t)) * e * .16
def ukulele(f, d): return dayBat(f, .8, .5, .55) * .75
mar, xy, glo = (lambda f, d: marimba(f) * .7), (lambda f, d: xylo(f) * .55), (lambda f, d: gloc(f, 1.6) * .42)
class Bai:
    def __init__(s, bpm, bar, sw=0., vong=True, duoi=0.): s.b = 60 / bpm; s.sw = sw; s.vong = vong; s.bar = bar; s.x = trong(bar * 4 * s.b + (0 if vong else duoi)); s.kho = {}
    def g(s, t):  # phách -> giây, có thể lắc kiểu swing
        k = t % 1; return (t - k + (k * (1 + s.sw) if k <= .5 else .5 * (1 + s.sw) + (k - .5) * (1 - s.sw))) * s.b
    def not_(s, nc, f, t, d, g=.3, pan=0., tre=.0):
        k = (nc, round(f, 2), round(d * s.b, 3)); 
        if k not in s.kho: s.kho[k] = nc(f, d * s.b)
        r = R(int(t * 977 + f)); dat(s.x, s.kho[k], s.g(t) + tre + r.uniform(0, .006), g * r.uniform(.88, 1.0), pan, s.vong)
    def dieu(s, nc, m, tu=0, g=.3, pan=0., dich=0, dai=1.):
        L, n = doc(m); [s.not_(nc, f * 2 ** (dich / 12), tu + t, d * dai, g, pan) for t, f, d in L]; return tu + n
    def dem(s, kieu, H, tu, g=.2, bas=kenTrong, hoa=pizz, q=3):
        for i, c in enumerate(H):
            f, L = hop(c, q); t = tu + i * 4
            if kieu == 'ump':
                for k, (h, a) in enumerate(((.5, 1), (.375, 0), (.5, 0), (.75, 0))): 
                    if k in (0, 2): s.not_(bas, f / 2 * (1 if k == 0 else .75), t + k, .8, g * 1.5, -.1)
                    else: [s.not_(hoa, f * x, t + k, .5, g * .75, .25 + .1 * j) for j, x in enumerate(L)]
            elif kieu == 'rai':
                for k in range(8): s.not_(hoa, f * [L[0], L[2], 2 * L[0], L[1] * 2, L[2], 2 * L[0], 2 * L[1], L[2]][k], t + k * .5, .5, g * (1.15 if k == 0 else .85), (k % 4 - 1.5) * .18)
                if bas: s.not_(bas, f / 2, t, 3.4, g * 1.1)
            elif kieu == 'quat':
                for k in (0, 1, 1.5, 2.5, 3): [s.not_(hoa, f * x * 2 ** (j // 3), t + k, .5, g * .55, .2 - .1 * j, j * .012) for j, x in enumerate((*L, 2 * L[0]))]
                for k in (0, 2): s.not_(bas, f / 2 * (1 if k == 0 else .75), t + k, 1.2, g * 1.35)
            elif kieu == 'nen': [s.not_(hoa, f * x, t, 4, g, (-.4, .4, 0, .2)[j]) for j, x in enumerate(L)]
            elif kieu == 'chay':
                for k in range(8): s.not_(hoa, f / 2 * (L[2] if k % 4 == 3 else 2 if k % 4 == 2 else 1), t + k * .5, .4, g * (1.2 if k % 4 == 0 else .85), -.2)
        return tu + 4 * len(H)
    def go(s, P, tu, bar, g=.3):
        """trống: P = {'k': 'x...x...', ...} 16 ô một nhịp"""
        am = {'k': lambda i: trongDa(62, .28, .5, 1.8), 's': lambda i: snare(.18, i % 5), 'h': lambda i: hat_(.05, i % 7), 'l': lambda i: lac(.08, i % 7), 'w': lambda i: moc(980, .1, [(1, 1, .05), (2.5, .5, .03)], 1, .4), 'W': lambda i: moc(720, .1, [(1, 1, .06), (2.5, .5, .03)], 1, .4), 't': lambda i: trongDa(98, .5, .5, 1.5, i % 3), 'T': lambda i: trongDa(74, .7, .5, 1.5, i % 3), 'c': lambda i: loc(nhieu(1.3, 5), 3500, 15000) * tat(1.3, 1., .001) * 1.6, 'v': lambda i: loc(nhieu(.12, i % 5), 800, 3200) * tat(.12, .08, .001) * 2.6, 'x': lambda i: moc(2500, .5, [(1, 1, .3), (1.48, .8, .25), (2.2, .6, .2)], 1, .4) * .7, 'm': lambda i: moc(560, .16, [(1, 1, .08), (2.1, .4, .04)], 1, .5)}
        for k, p in P.items():
            p = p.replace(' ', '').replace('|', ''); n = len(p)
            for b in range(bar * 16 if n == 16 else bar * 16):
                c = p[b % n]
                if c != '.': dat(s.x, am[k](b), s.g(tu + b / 4) + R(b).uniform(0, .004), g * {'x': 1., 'o': .55, 'X': 1.3}[c] * {'k': 1.1, 'h': .35, 'l': .4, 'c': .45, 'x': .35, 'w': .55, 'W': .6, 'v': .5, 'm': .6}.get(k, .8), {'h': .35, 'l': -.35, 'w': .3, 'W': -.3, 't': -.15, 'T': .15, 'x': .4}.get(k, 0), s.vong)
    def xong(s, t60=1.1, uot=.18): return vang(s.x, t60, uot, 7, vong=s.vong)
def n1():
    b = Bai(132, 16, .10); m = 'G4/.5 C5/.5 E5/.5 G5/.5 E5/1 C5/1 | D5/.5 E5/.5 F5/.5 D5/.5 E5/1 C5/1 | A4/.5 C5/.5 F5/.5 A5/.5 G5/1 F5/1 | D5/.5 E5/.5 F5/.5 A5/.5 G5/2 | C6/.5 B5/.5 C6/.5 G5/.5 E5/1 G5/1 | A5/.5 G5/.5 A5/.5 E5/.5 C5/1 E5/1 | F5/.5 A5/.5 G5/.5 F5/.5 E5/.5 D5/.5 C5/.5 D5/.5 | E5/1 D5/1 C5/1 -/1'
    H = ['C', 'C', 'F', 'G', 'C', 'Am', 'F', 'G']
    for i in (0, 32): b.dem('quat', H, i, .20, kenTrong, ukulele)
    b.dieu(mar, m, 0, .42, -.15); b.dieu(kem, m, 32, .34, .1); b.dieu(xy, m, 32, .22, -.3, 12); b.go({'k': 'x.......x.......', 's': '....x.......x..o', 'l': 'x.o.x.o.x.o.x.o.', 'v': '............x...'}, 0, 16, .30); return b.xong()
def n2():
    b = Bai(112, 16, .28); m = 'C5/.5 F5/.5 -/.5 F5/.5 E5/.5 F5/.5 -/1 | D5/.5 G5/.5 -/.5 G5/.5 F#5/.5 G5/.5 -/1 | A5/.5 Bb5/.5 A5/.5 G5/.5 F5/.5 E5/.5 D5/.5 C5/.5 | F5/1 C5/1 F4/1 -/1 | A5/.5 -/.5 A5/.5 -/.5 G5/.5 F5/.5 D5/1 | Bb5/.5 -/.5 Bb5/.5 -/.5 A5/.5 G5/.5 E5/1 | C6/.5 A5/.5 F5/.5 D5/.5 E5/.5 G5/.5 C5/.5 E5/.5 | F5/1 -/.5 C5/.5 F5/1 -/1'
    H = ['F', 'Gm', 'C', 'F', 'F', 'Gm', 'C', 'F']; [b.dem('ump', H, i, .24) for i in (0, 32)]; b.dieu(kem, m, 0, .38, .1); b.dieu(xy, m, 32, .34, -.1); b.dieu(kem, m, 32, .22, .25, -12); b.go({'w': 'x...o.x.....x...', 'W': '....x.......o.x.', 'h': '..x...x...x...x.'}, 0, 16, .34); return b.xong(.8)
def n3():
    b = Bai(96, 12, .16); m = 'A4/.5 -/.5 C5/.5 -/.5 E5/.5 D#5/.5 E5/1 | -/1 A4/.5 C5/.5 B4/1 G#4/1 | D5/.5 -/.5 F5/.5 -/.5 A5/.5 G#5/.5 A5/1 | -/1 G#5/.5 B5/.5 E5/2 | A5/.5 G5/.5 F5/.5 E5/.5 D5/.5 C5/.5 B4/.5 A4/.5 | C5/1 F5/1 E5/.5 D5/.5 C5/1 | B4/.5 C5/.5 D5/.5 E5/.5 F5/.5 E5/.5 D5/.5 B4/.5 | A4/1 E4/1 A4/1 -/1'
    H = ['Am', 'Am', 'Dm', 'E', 'Am', 'F', 'E', 'Am']; b.dem('ump', H, 0, .20); b.dem('ump', H[:4], 32, .20); b.dieu(pizz, m, 0, .52, -.1); b.dieu(kem, m, 0, .16, .25, -12); b.dieu(glo, '|'.join(m.split('|')[:4]), 32, .34, .2); b.dieu(kem, '|'.join(m.split('|')[:4]), 32, .24, -.1, -12); b.go({'w': 'x.....o...x.....', 'l': '....o.......o...'}, 0, 12, .28); return b.xong(1.4, .24)
def n4():
    b = Bai(84, 8); m = 'A4/1 D5/1 E5/.5 F#5/.5 A5/1 | B5/1.5 A5/.5 F#5/1 E5/1 | E5/.5 F#5/.5 A5/1 F#5/.5 E5/.5 D5/1 | E5/3 -/1 | B4/1 D5/1 F#5/1.5 E5/.5 | D5/.5 E5/.5 D5/.5 B4/.5 A4/2 | E5/1 F#5/.5 E5/.5 D5/1 B4/1 | D5/3 -/1'
    b.dem('rai', ['D', 'G', 'A', 'D', 'Bm', 'G', 'A', 'D'], 0, .26, ghita, ghita); b.dieu(sao, m, 0, .46, .05); b.dem('nen', ['D', 'G', 'A', 'D', 'Bm', 'G', 'A', 'D'], 0, .10, None, day_); [dat(b.x, chim(R(i).integers(0, 3), i), 1.2 + i * 3.1, .06, (-1) ** i * .7, True) for i in range(7)]; return b.xong(1.6, .26)
def n5():
    b = Bai(140, 16, .12); m = 'D5/.5 G5/.5 G5/.5 A5/.5 B5/.5 G5/.5 D5/1 | E5/.5 G5/.5 G5/.5 E5/.5 C5/1 E5/1 | F#5/.5 A5/.5 A5/.5 F#5/.5 D5/.5 E5/.5 F#5/1 | G5/.5 B5/.5 A5/.5 F#5/.5 G5/1 -/1 | B5/.5 B5/.5 G5/.5 E5/.5 B4/1 E5/1 | C6/.5 B5/.5 A5/.5 G5/.5 E5/1 G5/1 | A5/.5 G5/.5 F#5/.5 E5/.5 D5/.5 C5/.5 B4/.5 A4/.5 | G4/.5 B4/.5 D5/.5 F#5/.5 G5/1 -/1'
    H = ['G', 'C', 'D', 'G', 'Em', 'C', 'D', 'G']; [b.dem('ump', H, i, .23) for i in (0, 32)]; b.dieu(xy, m, 0, .40, -.1); b.dieu(kem, m, 32, .30, .1); b.dieu(xy, m, 32, .24, -.3); b.go({'k': 'x.......x.......', 's': '....o..o....o.oo', 'h': 'x.x.x.x.x.x.x.x.', 'w': '......x.......x.'}, 0, 16, .28); return b.xong(.8)
def n6():
    b = Bai(168, 16); m = 'A5/.5 E5/.5 C5/.5 E5/.5 A5/.5 E5/.5 C5/.5 E5/.5 | B5/.5 A5/.5 G#5/.5 A5/.5 E5/1 C5/1 | F5/.5 A5/.5 C6/.5 A5/.5 F5/.5 A5/.5 C6/1 | B5/.5 G5/.5 D5/.5 G5/.5 B5/1 G5/1 | A5/.5 B5/.5 C6/.5 B5/.5 A5/.5 G5/.5 E5/1 | D5/.5 F5/.5 A5/.5 F5/.5 D6/1 A5/1 | G#5/.5 B5/.5 E6/.5 B5/.5 G#5/.5 E5/.5 G#5/.5 B5/.5 | E6/1 -/.5 E5/.5 E5/1 -/1'
    H = ['Am', 'Am', 'F', 'G', 'Am', 'Dm', 'E', 'E']
    for i in (0, 32): b.dem('chay', H, i, .34, None, dayNgat); 
    b.dieu(pizz, m, 0, .46, -.1); b.dieu(xy, m, 32, .34, -.2); b.dieu(kem, m, 32, .24, .2)
    for i in range(16): f, L = hop(H[i % 8], 4); [b.not_(ken, f * x, i * 4 + 3, .5, .26, .2) for x in L] if i % 2 else 0
    b.go({'k': 'x...x...x...x...', 's': '..x...x...x...xo', 'h': 'xoxoxoxoxoxoxoxo'}, 0, 16, .32); return b.xong(.7, .14)
def n7():
    b = Bai(120, 16, 0, False, 1.6); H = ['Dm', 'Dm', 'Eb', 'Eb', 'Dm', 'F', 'E', 'A'] * 2; b.dem('chay', H, 0, .40, None, dayNgat, 3); m = 'D4/4 | D4/2 F4/2 | Eb4/4 | G4/2 Bb4/2 | A4/4 | C5/2 F5/2 | E5/4 | A5/4'; b.dieu(day_, m, 0, .34); b.dieu(day_, m, 32, .40, 0, 12); b.dieu(ken, m, 32, .26, 0, 0)
    b.go({'T': 'x...............'}, 0, 8, .5); b.go({'T': 'x.......x.......', 'm': '..x...x...x...x.'}, 32, 4, .5); b.go({'T': 'x...x...x...x...', 's': 'x.x.x.x.x.x.x.x.'}, 48, 4, .4); n = b.x.shape[1]; b.x *= np.interp(np.arange(n) / n, [0, .5, .93, 1], [.22, .5, 1.15, 1.]); b.x[:, int(32.0 * SR):] = 0; dat(b.x, trongDa(52, 1.4, .8, 1.6), 32.0 - .02, 1.1); f, L = hop('Dm', 3); [dat(b.x, ken(f * x, .8), 32.0, .4) for x in (.5, *L, 2)]; return b.xong(1.6, .22)
def n8():
    b = Bai(66, 8); m = 'E5/2 D5/1 C5/1 | A4/3 C5/1 | G5/2 E5/1 D5/1 | D5/3 -/1 | F5/2 E5/1 D5/1 | C5/2 E5/1 A4/1 | B4/2 C5/1 B4/1 | A4/4'; H = ['Am', 'F', 'C', 'G', 'Dm', 'Am', 'E', 'Am']; b.dem('rai', H, 0, .20, piano, piano); b.dieu(piano, m, 0, .62); b.dem('nen', H, 0, .16, None, day_); b.dieu(day_, m, 0, .18, .2); return b.xong(2.2, .32)
def n9():
    b = Bai(92, 12); m = 'E5/1.5 F5/.5 G5/1 C5/1 | D5/1.5 E5/.5 D5/1 B4/1 | C5/1.5 D5/.5 E5/1 A4/1 | C5/1 A4/1 F4/1 A4/1 | G5/1.5 A5/.5 G5/1 E5/1 | F5/1 E5/1 D5/1 G5/1 | A5/1 G5/1 F5/1 D5/1 | C5/3 -/1'; H = ['C', 'G', 'Am', 'F', 'C', 'G', 'F', 'C']; b.dem('rai', H + H[:4], 0, .26, ghita, ghita); b.dem('nen', H + H[:4], 0, .13, None, day_); b.dieu(piano, m, 0, .50, -.1); b.dieu(sao, '|'.join(m.split('|')[4:]), 32, .36, .15); b.go({'l': '..o...o...o...o.'}, 16, 8, .16); return b.xong(1.5, .24)
def n10():
    b = Bai(126, 8, 0, False, 1.8); m = 'G4/.5 G4/.5 C5/1.5 E5/.5 G5/1 | A5/1 F5/1 C5/1 F5/1 | G5/.5 F5/.5 E5/.5 D5/.5 G5/2 | E5/3 -/1 | C6/1 B5/.5 A5/.5 E5/2 | F5/1 A5/1 C6/1 A5/1 | B5/.5 A5/.5 G5/.5 A5/.5 B5/1 D6/1 | C6/3.8 -/.2'; H = ['C', 'F', 'G', 'C', 'Am', 'F', 'G', 'C']; b.dieu(ken, m, 0, .62, -.1); b.dieu(ken, m, 0, .34, .25, -12); b.dem('nen', H, 0, .22, None, ken, 3); b.dem('ump', H, 0, .22); b.dem('nen', H, 0, .14, None, day_, 4)
    b.go({'k': 'x...x...x...x...', 's': 'x..ox.x.x..ox.oo', 'T': 'x.......x.......'}, 0, 7, .32); b.go({'c': 'x...............'}, 0, 1, .8); b.go({'c': 'x...............', 'T': 'x...............', 'k': 'x...............'}, 28, 1, .9); b.dieu(glo, '|'.join(m.split('|')[4:]), 16, .2, .3); return b.xong(1.5, .24)
def n11():
    b = Bai(88, 10); m = 'E5/.5 B5/.5 G5/.5 B5/.5 F#5/.5 B5/.5 G5/.5 B5/.5 | E5/.5 B5/.5 G5/.5 B5/.5 A5/1 G5/1 | C5/.5 G5/.5 E5/.5 G5/.5 D#5/.5 G5/.5 E5/1 | D#5/.5 F#5/.5 B5/.5 A5/.5 F#5/2 | E5/.5 B5/.5 G5/.5 B5/.5 F#5/.5 B5/.5 E6/1 | C6/.5 B5/.5 A5/.5 E5/.5 C5/1 A5/1 | B5/.5 A5/.5 F#5/.5 D#5/.5 B4/.5 D#5/.5 F#5/1 | E5/3 -/1 | -/4 | E5/.5 G5/.5 B5/.5 G5/.5 D#5/2'
    b.dieu(glo, m, 0, .52, .1); b.dieu(ma, 'B4/4 | E5/2 D#5/2 | C5/4 | B4/4 | G5/4 | A5/2 E5/2 | F#5/4 | E5/4 | B4/2 C5/2 | B4/4', 0, .22, -.2); b.dem('nen', ['Em', 'Em', 'C', 'B', 'Em', 'Am', 'B', 'Em', 'Em', 'B'], 0, .16, None, nem, 3); [b.not_(pizz, hz(n), i * 4 + o, .5, .40, -.2) for i, n in enumerate(['E3', 'E3', 'C3', 'B2', 'E3', 'A2', 'B2', 'E3', 'E3', 'B2']) for o in (0, 1.5, 2)]; b.go({'W': 'x.......o.......'}, 0, 10, .22); return b.xong(2.4, .36)
def n12():
    b = Bai(72, 8); H = ['FM7', 'G', 'Em7', 'Am', 'FM7', 'G', 'C', 'C']; b.dem('nen', H, 0, .30, None, nem, 3); b.dem('nen', H, 0, .10, None, day_, 4)
    for i, c in enumerate(H):
        f, L = hop(c, 4); L = [*L, *(2 * x for x in L), *(4 * x for x in L)]
        for k in range(16): j = k if k < 8 else 15 - k; b.not_(ghita if k % 2 else glo, f * L[min(j, len(L) - 1)] * (1 if k % 2 else .5), i * 4 + k * .25, .5, .19 if k % 2 else .15, (k / 8 - 1) * .6)
    b.dieu(sao, 'A5/3 G5/1 | B5/2 D6/2 | G5/3 E5/1 | C6/4 | A5/2 C6/2 | D6/2 B5/2 | G5/3 E5/1 | C5/4', 0, .26); return b.xong(3.0, .42)
def n13():
    b = Bai(128, 16); m = 'C5/.5 D5/.5 F5/.5 G5/.5 A5/1 G5/.5 F5/.5 | D5/.5 F5/.5 G5/.5 A5/.5 C6/1 A5/1 | D6/.5 C6/.5 A5/.5 G5/.5 F5/.5 G5/.5 A5/1 | G5/.5 F5/.5 D5/.5 C5/.5 G5/2 | A5/.5 C6/.5 A5/.5 G5/.5 F5/1 A5/1 | D5/.5 F5/.5 D5/.5 C5/.5 D5/1 F5/1 | G5/.5 A5/.5 C6/.5 A5/.5 G5/.5 F5/.5 D5/.5 C5/.5 | F5/3 -/1'
    H = ['F', 'F', 'Dm', 'C', 'F', 'Bb', 'C', 'F']; [b.dem('quat', H, i, .15, kenTrong, nguyet) for i in (0, 32)]; b.dieu(tranh, m, 0, .56, -.1); b.dieu(sao, m, 32, .44, .1); b.dieu(tranh, m, 32, .34, -.3, 12); [b.not_(tranh, hz(n) * 2 ** o, t + k * .06, .5, .22, .3) for t in (14.6, 30.6, 46.6, 62.6) for k, (n, o) in enumerate([('C5', 0), ('D5', 0), ('F5', 0), ('G5', 0), ('A5', 0), ('C5', 1), ('D5', 1), ('F5', 1)])]
    b.go({'T': 'x..x..x.x...x...', 't': '......x...x.x.x.', 'x': 'x...x...x...x.x.', 'm': 'x.x.x.x.x.x.x.x.'}, 0, 16, .32); return b.xong(1.0, .2)
def n14():
    b = Bai(96, 12); m = 'D5/.5 E5/.5 G5/1 A5/.5 G5/.5 E5/1 | D5/.5 B4/.5 D5/1 E5/2 | G5/.5 A5/.5 B5/1 A5/.5 G5/.5 A5/1 | E5/.5 G5/.5 E5/.5 D5/.5 B4/2 | B5/1 A5/.5 G5/.5 E5/1 G5/1 | A5/.5 B5/.5 D6/1 B5/.5 A5/.5 G5/1 | E5/.5 G5/.5 A5/.5 G5/.5 E5/.5 D5/.5 B4/1 | D5/1 E5/.5 D5/.5 G4/2'; n = '|'.join(m.split('|')[4:])
    b.dieu(nguyet, m, 0, .62, -.1); b.dieu(sao, n, 32, .46, .1); b.dieu(nguyet, n, 32, .34, -.25, -12); [b.not_(tranh, f * o, t + .0, 1, .24, .3) for t0, c in enumerate(['G', 'Em', 'G', 'Em', 'Em', 'G', 'Em', 'G', 'Em', 'G', 'Em', 'G']) for f in [hop(c, 3)[0]] for t, o in ((t0 * 4, 1), (t0 * 4 + 1.5, 1.5), (t0 * 4 + 2.5, 2))]; b.go({'m': 'x...x.x.x...x...', 'T': 'x.........o.....', 't': '......o.....x.o.'}, 0, 12, .32); return b.xong(1.2, .22)
def n15():
    b = Bai(136, 16); m = 'A5/1 F#5/.5 A5/.5 D6/1 A5/1 | B5/.5 A5/.5 G5/.5 B5/.5 A5/2 | G5/.5 F#5/.5 E5/.5 G5/.5 F#5/1 E5/1 | D5/.5 E5/.5 F#5/.5 G5/.5 A5/2 | F#5/.5 G5/.5 A5/1 D6/1 C#6/1 | B5/.5 C#6/.5 D6/.5 B5/.5 A5/1 F#5/1 | G5/.5 A5/.5 B5/.5 G5/.5 F#5/.5 E5/.5 D5/.5 E5/.5 | D5/1 F#5/1 D5/1 -/1'; H = ['D', 'G', 'A', 'D', 'D', 'Bm', 'G', 'A']; [b.dem('ump', H, i, .24, kenTrong, kem) for i in (0, 32)]; b.dieu(ken, m, 0, .52, -.1); b.dieu(ken, m, 32, .46, -.1); b.dieu(xy, m, 32, .26, .3); b.dieu(kem, m, 32, .20, .25, -5)
    b.go({'k': 'x...x...x...x...', 's': '..x...x...x..xxo', 'T': 'x.....x.x.......', 'v': '....x.......x...', 'x': 'x.x.x.x.x.x.x.x.'}, 0, 16, .32); return b.xong(1.0, .2)
def n16():
    b = Bai(120, 8, .16, False, 1.6); m = 'E5/.5 -/.5 G5/.5 -/.5 E5/.5 D5/.5 C5/1 | F5/.5 -/.5 A5/.5 -/.5 F5/.5 E5/.5 D5/1 | G5/.5 F#5/.5 G5/.5 A5/.5 B5/.5 A5/.5 G5/.5 F5/.5 | E5/.5 G5/.5 C6/1 G5/1 -/1 | E5/.5 -/.5 G5/.5 -/.5 E5/.5 D5/.5 C5/1 | A5/.5 G5/.5 F5/.5 E5/.5 D5/1 B4/1 | C5/.5 D5/.5 E5/.5 F5/.5 G5/.5 A5/.5 B5/.5 G5/.5 | C6/.5 -/.5 G5/.5 G5/.5 C5/1 -/1'
    b.dem('ump', ['C', 'Dm', 'G', 'C', 'C', 'F', 'G'], 0, .25); b.dieu(kem, m, 0, .40, .1); b.dieu(pizz, m, 0, .44, -.2); f, L = hop('C', 3); [b.not_(ken, f * x, 28, .4, .34) for x in (.5, *L)]; [b.not_(ken, f * x, 30, .9, .42) for x in (.5, *L, 2)]; b.go({'w': 'x...o.x.....x...', 'h': '..x...x...x...x.'}, 0, 7, .3); b.go({'k': 'x...x.x.x.......', 'c': '........x.......', 's': 'x...x.x.x.......'}, 28, 1, .5); return b.xong(1.0, .2)
NHAC = {'vui nhộn mở đầu': n1, 'hài lon ton': n2, 'tò mò, bí ẩn nhẹ': n3, 'buổi sáng làng quê': n4, 'lớp học nghịch ngợm': n5, 'rượt đuổi': n6, 'căng thẳng tăng dần': n7, 'buồn sâu lắng': n8, 'ấm áp gia đình': n9, 'chiến thắng': n10, 'rùng rợn nhẹ': n11, 'giấc mơ': n12, 'ngày Tết': n13, 'dân gian thời xưa': n14, 'lễ hội': n15, 'kết phim dí dỏm': n16}
