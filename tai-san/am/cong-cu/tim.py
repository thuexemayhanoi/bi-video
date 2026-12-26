"""Dò thông số cho tiếng khó: thử nhiều bộ số, tai máy (AST) chấm, giữ bộ giống thật nhất vào tham-so.json.
    python3 tim.py [tên ...]"""
import sys, json, pathlib, numpy as np
from ban import *; import nen as N
import os
F = pathlib.Path(__file__).with_name(os.environ.get("TS", "tham-so.json"))
u = lambda a, b: ('u', a, b); l = lambda a, b: ('l', a, b)
def xung(f, tat_, sd=0, on=.5, meo=.15):
    """chuỗi nổ của động cơ hoặc vật ma sát: mỗi chu kỳ một cú nổ tắt nhanh"""
    n = len(f); r = R(sd); p = pha(f * (1 + meo * .1 * np.interp(np.arange(n), np.arange(n // 600 + 2) * 600, r.standard_normal(n // 600 + 2)))) / PI2; k = np.floor(p); g = r.uniform(1 - meo * 2, 1 + meo, int(k[-1]) + 2)[k.astype(int)]; fr = p - k; e = np.exp(-fr / tat_); return g * e * ((1 - on) + on * r.standard_normal(n))
def cho_(p, sd=0): d = p['d']; q = duong(d, [(0, p['f'] * p['a']), (.25, p['f']), (1, p['f'] * p['b'])]) * R(sd).uniform(.95, 1.05); x = rang(q, 40, p['doc']) * (1 + p['nham'] * np.sin(PI2 * p['fn'] * T(d))) + R(sd).standard_normal(len(q)) * p['on']; return cong_huong(x, [(p['f1'], p['q'], 1), (p['f2'], p['q'] * 1.3, p['g2']), (p['f2'] * 1.9, p['q'] * 1.6, p['g3'])]) * hinh(len(q), p['vao'], d * .7) * .5
THU = {'f': l(220, 1100), 'a': u(.5, 1), 'b': u(.35, 1), 'd': u(.09, .3), 'doc': u(.2, 1.1), 'on': u(.1, 2.5), 'nham': u(0, .9), 'fn': l(25, 120), 'f1': l(350, 1500), 'f2': l(1000, 3200), 'g2': u(.3, 1.4), 'g3': u(.1, 1), 'q': u(1.5, 7), 'vao': u(.004, .03)}
def ga_(p):
    o = trong(2.7)
    for t, d, f1, f2 in [(0, .20, .52, .68), (.27, .17, .66, .76), (.48, .36, .80, 1.), (.90, 1.2, 1., .62)]:
        q = duong(d, [(0, f1), (.25, max(f2, f1)), (.72, max(f1, f2) * .97), (1, min(f1, f2) if d > 1 else f2)]) * p['f']; x = rang(q, 24, p['doc']) * (1 + p['nham'] * np.sin(PI2 * p['fn'] * T(d))) + p['on'] * R(int(t * 99)).standard_normal(len(q)); dat(o, cong_huong(x, [(p['f1'], p['q'], 1), (p['f2'], p['q'], p['g2']), (p['f2'] * 1.7, p['q'] * 1.4, p['g3'])]) * hinh(len(q), .025, .10), t, .5)
    return o
def ve_(p): t = T(4.); return np.vstack([(p['on'] * loc(R(c).standard_normal(len(t)), p['f'] * (1 - p['rong']), p['f'] * (1 + p['rong'])) * 2 + p['th'] * np.sin(PI2 * p['f'] * t + 2 * np.sin(PI2 * 3 * t))) * (1 - p['s'] + p['s'] * np.sin(PI2 * p['am'] * t) ** (2 if p['v'] > .5 else 1)) for c in (1, 2)]) * duong(4., [(0, 0), (.2, .7), (.5, 1), (.8, .8), (1, 0)]) * .5
def ngay_(p, d=1.3, sd=0): f = duong(d, [(0, p['f'] * .8), (.5, p['f']), (1, p['f'] * .75)]); x = xung(f, p['t'], sd, p['on'], .25) * 4 + R(sd).standard_normal(len(f)) * p['gio']; return cong_huong(x, [(p['f1'], p['q'], 1), (p['f2'], p['q'] * 1.4, p['g2']), (p['f2'] * 2.1, p['q'] * 1.8, p['g3'])]) * duong(d, [(0, 0), (.35, 1), (.8, .8), (1, 0)]) * .5
def ngay2(p): return np.concatenate([ngay_(p, p['d'], 1), np.zeros(int(.25 * SR)), loc(nhieu(.6, 4), p['f2'] * .8, 4200) * duong(.6, [(0, 0), (.4, 1), (1, 0)]) * p['tho'], np.zeros(int(.35 * SR)), ngay_(p, p['d'], 2), np.zeros(int(.25 * SR)), loc(nhieu(.6, 5), p['f2'] * .8, 4200) * duong(.6, [(0, 0), (.4, 1), (1, 0)]) * p['tho']])
def ket_(p, d=1.2, sd=3): r = R(sd); f = duong(d, [(0, p['lo']), (.3, p['hi'] * .7), (.55, p['lo'] * 1.3), (.8, p['hi']), (1, p['lo'])]); x = xung(f, p['t'], sd, p['on'], p['meo']) * 6; return cong_huong(x, [(p['f1'], p['q'], 1), (p['f2'], p['q'] * 1.3, p['g2']), (p['f3'], p['q'] * 1.5, p['g3'])]) * hinh(len(f), .05, .2) * .4
def cua_(p): o = trong(1.8); dat(o, moc(900, .1, [(1, 1, .04), (2.1, .8, .03)], 1, 1.4), 0, p['chot']); dat(o, moc(520, .12, [(1, 1, .06), (2.6, .8, .03)], 2, 1.2), .12, p['chot']); dat(o, ket_(p), .28, 1.); return vang(o, .5, p['v'])
def go__(p): o = trong(1.1); [dat(o, moc(p['f'] * R(i).uniform(.96, 1.04), .3, [(1, 1, p['t']), (p['k2'], p['g2'], p['t'] * .6), (p['k3'], p['g3'], p['t'] * .35)], i, 0) + loc(R(i).standard_normal(int(.3 * SR)), p['nl'], p['nh']) * tat(.3, p['tn'], .0005) * p['on'], i * .2, .8) for i in range(int(p['n']))]; return vang(o, .45, p['v'])
def xe_(p, buyt=False):
    d = 3.2; c = [(0, .55), (.12, 1.6), (.3, .85), (.5, .85), (.72, 2.1), (1, 1.1)] if not buyt else [(0, .9), (.35, 1.5), (.45, 1.0), (.8, 1.7), (1, 1.1)]; f = duong(d, [(a, b * p['f']) for a, b in c]); x = xung(f, p['t'], 3, p['on'], p['meo']) * 3; y = cong_huong(x, [(p['f1'], p['q'], 1), (p['f2'], p['q'], p['g2']), (p['f3'], p['q'], p['g3'])]) + p['ro'] * loc(nhieu(d, 4), 60, 700) + p['cao'] * loc(nhieu(d, 5), 900, 5000) * (.5 + .5 * np.exp(-(pha(f) / PI2 % 1) / .2)); return loc(y, 35, p['cat'], 1) * hinh(int(d * SR), .06, .4) * .4
def xeo_(p): d = 3.6; k = np.interp(T(d), np.arange(int(d / .03) + 2) * .03, R(4).uniform(1 - p['nh'], 1, int(d / .03) + 2)); o = trong(d); [dat(o, loc(nhieu(d, 6 + c), p['lo'], 14000)[None] * k * duong(d, [(0, .2), (.05, 1.), (.4, .8), (1, .5)]), 0, p['on'], (-.7, .7)[c]) for c in (0, 1)]; r = R(5); [dat(o, loc(R(i).standard_normal(1200), p['cl'], 9000) * np.exp(-np.arange(1200) / (SR * p['ct'])), r.uniform(0, d - .1), p['cr'] * r.uniform(.1, 1) ** 2, r.uniform(-.7, .7)) for i in range(int(p['n']))]; return o
def ran_(p): d = 3.; n = int(d * p['tl']); o = trong(d + .3); [dat(o, loc(nhieu(.25, i % 9), p['lo'], p['hi']) * tat(.25, p['t'], .0008) * 2 + p['th'] * np.sin(PI2 * p['f'] * T(.25)) * tat(.25, .08), i / p['tl'] + R(i).uniform(0, .004), (.25 + .75 * (i / n) ** 1.4) * R(i).uniform(.75, 1)) for i in range(n)]; return vang(o, .5, .12)
def sai_(p): o = trong(1.1); [dat(o, loc(np.sign(np.sin(pha(np.full(int(b * SR), p['f'] * k)))) * p['v'] + rang(np.full(int(b * SR), p['f'] * k * 1.01), 40, .6) * (1 - p['v']), 60, p['cat'], 1) * hinh(int(b * SR), .004, .03) * .3, a, 1.) for a, b, k in ((0, .24, 1), (.32, .55, p['k']))]; return o
def ech_(p, sd=0): d = p['d']; q = duong(d, [(0, p['f'] * .8), (.5, p['f']), (1, p['f'] * .9)]) * R(sd).uniform(.9, 1.1); return cong_huong(xung(q, p['t'], sd, p['on'], .1) * 4, [(p['f1'], p['q'], 1), (p['f2'], p['q'] * 1.4, p['g2'])]) * hinh(len(q), .02, .08) * .5
def echs(p): o = trong(3.4); r = R(2); [dat(o, ech_(p, i), r.uniform(0, 3), r.uniform(.4, 1), r.uniform(-.8, .8)) for i in range(int(p['n']))]; return o
def tay_(p, d=3.2):
    r = R(3); o = trong(d)
    for i in range(int(p['ng'])):
        f = r.uniform(p['lo'], p['hi']); b = r.uniform(.16, .27); t = r.uniform(0, .3); L_ = int(.05 * SR); pn = r.uniform(-.9, .9)
        while t < d - .1: dat(o, cong_huong(r.standard_normal(L_), [(f, p['q'], 1), (f * 2.2, p['q'], p['g2'])]) * np.exp(-np.arange(L_) / (SR * p['t'])), t, .4 * r.uniform(.5, 1), pn); t += b * r.uniform(.9, 1.1)
    return vang(o * np.interp(T(d), [0, .3, d * .75, d], [.4, 1, 1, 0]), .7, p['v'])
def khoc_(p):
    o = []
    for i in range(5): d = p['d'] * R(i).uniform(.8, 1.2); f = duong(d, [(0, p['f'] * .85), (.25, p['f'] * 1.12), (1, p['f'] * .72)]) * (1 - .03 * i); o += [giong(f, [(0, 'u'), (.4, 'ơ'), (1, 'u')], p['he'], p['doc'], p['hoi'], i, .02) * hinh(len(f), .03, d * .5) * (1 - .1 * i), np.zeros(int(p['nghi'] * SR))]
    a = loc(nhieu(.35, 3), 700, 5000) * duong(.35, [(0, 0), (.7, 1), (1, 0)]) * p['hit']; return np.concatenate([*o, a, np.zeros(2400), a * .7]) * .4
def ngap_(p): d = p['d']; f = duong(d, [(0, p['f'] * .7), (.3, p['f'] * 1.15), (.65, p['f'] * .95), (1, p['f'] * .55)]); return (giong(f, [(0, 'ơ'), (.35, 'a'), (.7, 'o'), (1, 'm')], p['he'], p['doc'], p['hoi'], 3, .01) * .35 + p['gio'] * loc(nhieu(d, 5), 400, 3600)) * hinh(len(f), .3 * d, .35 * d)
def meo_(p): d = p['d']; q = duong(d, [(0, p['f'] * .62), (.28, p['f']), (.6, p['f'] * .92), (1, p['f'] * .55)]); return giong(q, [(0, 'i'), (.25, 'e'), (.55, 'a'), (1, 'u')], p['he'], p['doc'], p['hoi'], 4, p['rung']) * hinh(len(q), .05, .2) * .4
def qua_(p, sd=0): d = p['d']; q = duong(d, [(0, p['f'] * .85), (.25, p['f']), (1, p['f'] * .8)]) * R(sd).uniform(.95, 1.05); x = xung(q, p['t'], sd, p['on'], .2) * 3 + rang(q, 16, p['doc']) * p['th']; return cong_huong(x * (1 + p['nham'] * np.sin(PI2 * p['fn'] * T(d))), [(p['f1'], p['q'], 1), (p['f2'], p['q'] * 1.2, p['g2']), (p['f2'] * 1.7, p['q'] * 1.5, .5)]) * hinh(len(q), .02, .08) * .4
def buoc_(p, sd=0): r = R(sd); f = p['f'] * r.uniform(.9, 1.1); a = moc(f, .3, [(1, 1, p['t']), (2.2, p['g2'], p['t'] * .6), (4.6, p['g3'], p['t'] * .3)], sd, 0); b = loc(r.standard_normal(len(a)), p['nl'], p['nh']); y = a + b * tat(.3, p['tn'], .001) * p['on']; k = int(p['ga'] * SR); z = np.zeros(len(y) + k); z[:len(y)] += y; z[k:k + len(y)] += (a * .4 + b * tat(.3, p['tn'] * .7, .001) * p['on'] * .8) * .7; return z * .5
def buocs(p): o = trong(2.6); [dat(o, buoc_(p, i), i * .46, 1 - .15 * (i % 2)) for i in range(5)]; return vang(o, .4, p['v'])
def da_(p): o = trong(3.4); r = R(2); [dat(o, cong_huong(R(i).standard_normal(900), [(r.uniform(p['lo'], p['hi']), p['q'], 1)]) * np.exp(-np.arange(900) / (SR * p['t'])), r.uniform(0, 3.3), r.uniform(.2, 1) ** 1.5, r.uniform(-.9, .9)) for i in range(int(p['n']))]; dat(o, np.vstack([loc(nhieu(3.4, 6 + c), p['nl'], 11000) for c in (0, 1)]), 0, p['on']); return o * hinh(o.shape[1], .1, .3)
def no_(p):
    o = trong(3.4)
    for t, k, pn in ((.1, 1., -.2), (1.4, .85, .35)): dat(o, np.sin(pha(p['f'] * (1 + 1.6 * np.exp(-T(1.2) * 18)))) * tat(1.2, p['tb'], .001) * p['tr'], t, k, pn); dat(o, loc(nhieu(1.2, int(t * 9)), 60, p['cat']) * tat(1.2, p['t'], .0008) * 3, t, k, pn); r = R(int(t * 7)); [dat(o, loc(R(i).standard_normal(700), 1500, 11000) * np.exp(-np.arange(700) / 90), t + .25 + r.uniform(0, 1.2), p['lt'] * r.uniform(.2, 1), r.uniform(-.9, .9)) for i in range(int(p['n']))]
    return vang(o, 1.8, p['v'])
def o_(p): r = R(int(p['s'])); return vang(sum_([(N.loi(['o00', 'o02', 'o04', 'o06', 'o08', 'o10', 'o01', 'o03', 'o05', 'o07'][i % 10], int(p['c']) + int(r.integers(-3, 4))) * 2.5, r.uniform(0, p['l']), r.uniform(.5, 1), r.uniform(-.9, .9)) for i in range(int(p['n']))], 1.8), .8, p['v'])
def cuoi_(p): r = R(int(p['s'])); return vang(sum_([(N.loi(f'cuoi{int(r.integers(0, 12)):02d}', int(p['c']) + int(r.integers(-2, 4))) * 2.5, r.uniform(0, p['l']), r.uniform(.4, 1), r.uniform(-.9, .9)) for i in range(int(p['n']))], 3.6), .8, p['v'])
def sum_(L, d): o = trong(d); [dat(o, *a) for a in L]; return o
dcu = {'f': l(16, 70), 't': l(.03, .5), 'on': u(.1, 1), 'meo': u(.02, .4), 'f1': l(60, 260), 'f2': l(200, 900), 'f3': l(700, 3200), 'g2': u(.2, 1.4), 'g3': u(.05, 1), 'q': u(1, 5), 'ro': u(0, 1.5), 'cao': u(0, .8), 'cat': l(900, 9000)}
bc = {'f': l(60, 260), 't': l(.03, .16), 'g2': u(.1, 1), 'g3': u(0, .7), 'nl': l(80, 1200), 'nh': l(1500, 9000), 'tn': l(.01, .12), 'on': u(.2, 2.5), 'ga': u(.03, .12), 'v': u(0, .4)}
def tts(p, ks, d, lan=1, nghi=.1):
    """giọng người giả tiếng: đổi cao độ, thêm độ khàn, nhiễu hơi và khuôn cộng hưởng"""
    x = N.loi(f"{ks}{int(p['g'])}", int(round(p['c']))) * 4; t = np.arange(len(x)) / SR; e = np.sqrt(np.maximum(sosfilt(butter(1, 25, fs=SR, output='sos'), x ** 2), 0)); y = x * (1 + p['nham'] * np.sin(PI2 * p['fn'] * t)) + p['on'] * R(3).standard_normal(len(x)) * e; y = np.tanh(y * p['ep']) / p['ep'] ** .5; y = y + p['g1'] * cong_huong(y, [(p['f1'], p['q'], 1), (p['f2'], p['q'], .7)]); y = y[:int(p['cat'] * SR)] if p['cat'] * SR < len(y) else y; y = y * hinh(len(y), .004, min(.12, len(y) / SR / 3)); o = trong(d)
    for i in range(lan): dat(o, y, i * (len(y) / SR + nghi), 1 - .05 * i)
    return o
def ga2_(p):
    o = trong(2.8); t = 0
    for i, (d, a, b, c) in enumerate(((p['d1'], .45, .62, .60), (p['d2'], .62, .78, .72), (p['d3'], .80, 1., .96), (p['d4'], .95, 1., p['cuoi']))):
        n = int(d * SR); j = np.interp(np.arange(n), np.arange(n // 300 + 2) * 300, R(i).standard_normal(n // 300 + 2)); q = duong(d, [(0, a), (.18, b), (.7, b), (1, c)])[:n] * p['f'] * (1 + p['run'] * j); x = rang(q, 16, p['doc']) * (1 + p['nham'] * np.sin(pha(q / 2))) + p['on'] * R(i + 9).standard_normal(n) * np.abs(np.sin(pha(q) / 2)); dat(o, cong_huong(x, [(p['f1'], p['q'], 1), (p['f2'], p['q'], p['g2']), (p['f3'], p['q'] * 1.3, p['g3'])]) * hinh(n, .012, min(.14, d * .4)), t, .5); t += d + p['nghi']
    return vang(o, .7, p['v'])
def gm_(p, sd=0):
    o = trong(2.6); r = R(3); t = 0.
    for i in range(9):
        dai_ = i in (4, 8); d = p['d'] * (3. if dai_ else 1); n = int(d * SR); q = duong(d, [(0, .75), (.3, 1.15 if dai_ else 1), (1, .7)])[:n] * p['f'] * r.uniform(.92, 1.08) * (1.3 if dai_ else 1); x = rang(q, 14, p['doc']) + p['on'] * r.standard_normal(n); dat(o, cong_huong(x, [(p['f1'], p['q'], 1), (p['f2'], p['q'] * 1.3, p['g2'])]) * hinh(n, .006, d * .5), t, .5); t += d + p['nghi'] * r.uniform(.6, 1.5)
    return o
def cua2_(p):
    o = trong(1.9); dat(o, moc(p['fc'], .12, [(1, 1, .04), (2.1, .8, .03), (3.7, .5, .02)], 1, 1.4), 0, p['chot']); dat(o, moc(p['fc'] * .6, .16, [(1, 1, .06), (2.6, .8, .03)], 2, 1.2), .10, p['chot']); t = .26; r = R(4); e = 1.3
    while t < .26 + e:
        k = (t - .26) / e; v = p['r1'] * (p['r2'] / p['r1']) ** (np.sin(k * 5.2) * .5 + .5); f = p['f'] * (1 + p['quet'] * np.sin(k * 4.)) * r.uniform(1 - p['meo'], 1 + p['meo']); dat(o, moc(f, .06, [(1, 1, p['t']), (p['k2'], .8, p['t'] * .8), (p['k3'], .5, p['t'] * .6)], int(t * 999), p['on']), t, .5 * np.sin(np.pi * min(1, k * 1.05 + .05)) ** .5 * r.uniform(.6, 1)); t += 1 / v * r.uniform(1 - p['meo'], 1 + p['meo'])
    return vang(o, .6, p['v'])
def ech2_(p, sd=0): 
    r = R(sd); d = p['d']; n = int(d * p['tl']); o = np.zeros(int((d + .08) * SR)); c = int(.05 * SR)
    for i in range(n): x = moc(p['f'] * (1 + p['len'] * i / n) * r.uniform(.98, 1.02), .05, [(1, 1, p['t']), (p['k2'], p['g2'], p['t'] * .8), (p['k2'] * 1.9, p['g2'] * .5, p['t'] * .6)], i, p['on']); a = int(i / p['tl'] * SR); o[a:a + len(x)] += x[:len(o) - a] * np.sin(np.pi * (i + .7) / (n + .4)) ** .6
    return o * .5
def ech2s(p): o = trong(3.6); [dat(o, ech2_(p, i), t, g, pn) for i, (t, g, pn) in enumerate([(j * p['nhip'], .9, -.3) for j in range(int(3.2 / p['nhip']))] + [(j * p['nhip'] * 1.13 + .21, .6, .5) for j in range(int(2.8 / p['nhip']))])]; return o
def khoc3(p):
    o = trong(3.6); t = 0.
    for i in range(int(p['n'])):
        d = p['d'] * R(i).uniform(.75, 1.2); f = duong(d, [(0, p['f'] * .8), (.3, p['f'] * 1.1), (.75, p['f']), (1, p['f'] * .7)]) * (1 - .02 * i); y = giong(f, [(0, 'u'), (.35, 'a' if p['a'] > .5 else 'ơ'), (.8, 'a' if p['a'] > .5 else 'ơ'), (1, 'u')], p['he'], p['doc'], p['hoi'], i, .02) * (1 + p['nham'] * np.sin(PI2 * p['fn'] * T(d))) * hinh(len(f), .04, d * .35); dat(o, y, t, .4); t += d + .03; h = p['nghi']; dat(o, loc(nhieu(h, i), 900, 6000) * duong(h, [(0, 0), (.7, 1), (1, 0)]), t, p['hit']); t += h + .02
        if t > 3.: break
    return vang(o, .5, .1)
def sam_(p):
    d = 3.6; r = R(3); n = int(d * SR); t = T(d); x = loc(nhieu(d, 1, 'nau'), p['lo'], p['hi']) * 3; e = np.zeros(n)
    for i in range(int(p['n'])): a = .12 + r.uniform(0, p['trai']); e += r.uniform(.3, 1) * (t > a) * np.exp(-np.maximum(t - a, 0) * 6.9 / r.uniform(.4, p['t'])) * (1 - np.exp(-np.maximum(t - a, 0) / p['len']))
    k = np.interp(t, np.arange(0, d + .2, p['run']), r.uniform(1 - p['sau'], 1 + p['sau'], int(d / p['run']) + 9)[:len(np.arange(0, d + .2, p['run']))]); o = trong(d); dat(o, x * e * k, 0, .8); dat(o, loc(nhieu(.5, 2), p['nl'], 9000) * tat(.5, p['nt'], .001) * 3, .1, p['no']); dat(o, loc(nhieu(d, 5), 800, 7000), 0, p['mua']); return vang(o, 1.8, p['v']) * np.interp(np.arange(n), [0, n - SR // 2, n], [1, 1, 0]) if False else vang(o, 1.8, p['v'])
def tim_(p):
    o = trong(3.4); cuT = 60 / p['nhip']; i = 0
    while i * cuT < 3.1:
        for f, dt, g in ((p['f'], 0, 1.), (p['f'] * p['k'], p['cach'], p['g2'])): x = np.sin(pha(duong(.3, [(0, f * p['tut']), (.25, f), (1, f * .9)]))) * tat(.3, p['t'], p['a']) + p['on'] * loc(nhieu(.3, int(f)), 30, p['cat']) * tat(.3, p['t'] * .8, p['a']); dat(o, loc(x, 20, p['cat']), i * cuT + dt, g)
        i += 1
    dat(o, loc(nhieu(3.4, 3), 60, 500), 0, p['nen']); return o
def sot_(p, d=2.4):
    r = R(5); n = int(d * SR); x = np.zeros(n + SR); m = int(p['n'] * d); dv = np.interp(r.uniform(0, 1, m), np.linspace(0, 1, 9), np.sort(r.uniform(0, 1, 9)) * .97)
    for i in range(m): L = int(SR * p['t'] * r.uniform(.4, 2)); a = int(dv[i] * n); x[a:a + L] += r.standard_normal(L) * np.exp(-np.arange(L) / (L * .28)) * r.uniform(0, 1) ** p['luy'] * 3
    x = x[:n]; k = np.interp(np.arange(n), np.linspace(0, n, 12), r.uniform(.15, 1, 12) ** p['luy']); return loc(x + p['on'] * r.standard_normal(n) * k, p['lo'], p['hi'], 1) * k * hinh(n, .02, .2)
def chi_(p):
    o = trong(3.); r = R(4); t = .02
    while t < 2.8:
        d = p['d'] * r.uniform(.5, 1.6); n = int(d * SR); x = r.standard_normal(n); h = np.repeat(r.uniform(0, 1, n // int(p['hat']) + 1), int(p['hat']))[:n]; dat(o, cong_huong(x * (1 - p['sau'] + p['sau'] * h), [(p['f'] * r.uniform(.85, 1.2), p['q'], 1), (p['f'] * 2.3, p['q'], p['g2'])]) * np.sin(np.pi * np.linspace(0, 1, n)) ** p['mu'], t, r.uniform(.4, 1)); dat(o, N.go_(int(t * 99), p['fg'], .03), t, p['go']); t += d + p['nghi'] * r.uniform(.3, 2)
    return o
def xu_(p):
    o = trong(2.); r = R(2); t = .02; b = p['b']; g = 1.; M = [(1, 1, p['t']), (p['k2'], p['g2'], p['t'] * .9), (p['k3'], p['g3'], p['t'] * .7), (p['k4'], p['g3'] * .8, p['t'] * .5)]
    while b > .012 and t < 1.8: dat(o, moc(p['f'] * r.uniform(.995, 1.005), min(.7, p['t'] * 2 + .05), M, int(t * 999), p['on']), t, g * r.uniform(.6, 1)); t += b; b *= p['giam']; g *= p['mem']
    return vang(o, .5, p['v'])
def sap_(p): o = trong(1.3); dat(o, trongDa(p['f'], .6, p['c'], p['tut']), 0, 1.); dat(o, loc(nhieu(.5, 3), p['nl'], p['nh']) * tat(.5, p['nt'], .0008) * 3, 0, p['no']); dat(o, moc(p['f2'], .4, [(1, 1, p['t2']), (2.3, .8, p['t2'] * .6), (4.7, .5, p['t2'] * .4)], 1, 1.), p['tre'], p['go']); return vang(o, p['tv'], p['v'])
def trau_(p):
    o = trong(3.2); 
    for t, d, k in ((0, p['d'], 1.), (p['d'] + .35, p['d'] * .6, p['k'])): f = duong(d, [(0, p['f'] * p['dau']), (.3, p['f']), (.7, p['f'] * .97), (1, p['f'] * p['cuoi'])]) * k; n = len(f); m = duong(d, [(0, .25), (.35, 1), (.8, 1), (1, .3)]); x = rang(f, 40, p['doc']) * (1 + p['nham'] * np.sin(pha(f / 2))) + p['on'] * R(3).standard_normal(n); dat(o, cong_huong(x, [(p['f1'] * (.6 + .4 * m), p['q'], 1), (p['f2'], p['q'] * 1.2, p['g2']), (p['f3'], p['q'] * 1.5, p['g3'])]) * hinh(n, .12, d * .3) * (.5 + .5 * m), t, .5)
    return vang(o, 1., p['v'])
def chuot_(p):
    o = trong(2.4); r = R(6); t = .03
    while t < 2.2:
        for _ in range(int(r.integers(1, 4))): d = p['d'] * r.uniform(.6, 1.4); f = duong(d, [(0, .8), (.4, 1.15), (1, .85)]) * p['f'] * r.uniform(.9, 1.1); dat(o, (song(f, (1, p['h2'], p['h2'] * .4)) + p['on'] * loc(r.standard_normal(len(f)), 2000, 12000)) * (1 + p['nham'] * np.sin(PI2 * p['fn'] * T(d))) * hinh(len(f), .004, d * .4), t, .5 * r.uniform(.5, 1), r.uniform(-.7, .7)); t += d + p['g']
        t += p['nghi'] * r.uniform(.4, 1.6)
    x = sot_({'n': 60, 't': .006, 'luy': 2., 'on': .02, 'lo': 1200, 'hi': 7000}, 2.4); dat(o, x, 0, p['cao']); return o
def bao_(p):
    d = 4.5; r = R(8); q = lambda s, a, b: np.interp(T(d), np.linspace(0, d, 10), np.exp(R(s).uniform(np.log(a), np.log(b), 10))); o = np.vstack([cong_huong(nhieu(d, 13 + c), [(q(c, p['a1'], p['a1'] * p['r1']), p['q1'], 1.8), (q(c + 5, p['a2'], p['a2'] * p['r2']), p['q2'], p['g2'])]) for c in (0, 1)]); k = np.interp(T(d), np.linspace(0, d, 8), r.uniform(1 - p['sau'], 1, 8)); return (o * k + loc(nhieu(d, 3, 'nau'), 30, 260) * p['tram']) * np.interp(T(d), [0, .5, 4., 4.5], [0, 1, 1, 0])
def nut_(p):
    o = trong(2.2); r = R(9); dat(o, loc(nhieu(.4, 9), p['nl'], 12000) * tat(.4, p['nt'], .0008) * 3, .05, p['no'])
    for i in range(int(p['n'])): f = np.exp(r.uniform(np.log(p['f']), np.log(p['f'] * p['rong']))); dat(o, moc(f, .5, [(1, 1, p['t']), (1.52, .7, p['t'] * .8), (2.6, .5, p['t'] * .6)], i, p['on']), .05 + r.uniform(0, 1) ** p['mu'] * p['trai'], .5 * r.uniform(.2, 1), r.uniform(-.8, .8))
    return vang(o, .5, p['v'])
def nhai_(p):
    o = trong(2.4); r = R(5); t = .05
    while t < 2.2:
        n = int(p['d'] * SR); x = np.zeros(n)
        for _ in range(int(p['n'])): L = int(SR * p['t'] * r.uniform(.4, 1.6)); a = int(r.uniform(0, 1) ** 1.3 * max(1, n - L)); x[a:a + L] += (r.standard_normal(L) * np.exp(-np.arange(L) / (L * .3)))[:n - a] * r.uniform(.2, 1)
        dat(o, cong_huong(x, [(p['f1'], p['q'], 1), (p['f2'], p['q'], p['g2'])]) * hinh(n, .005, .04), t, r.uniform(.6, 1)); t += p['nhip'] * r.uniform(.9, 1.1)
    return o
def cua3_(p):
    o = trong(2.2); dat(o, moc(p['fc'], .12, [(1, 1, .04), (2.1, .8, .03), (3.7, .5, .02)], 1, 1.4), .02, p['chot']); dat(o, moc(p['fc'] * .6, .16, [(1, 1, .06), (2.6, .8, .03)], 2, 1.2), .14, p['chot']); r = R(4); d = p['d']; n = int(d * SR); k = np.linspace(0, 1, 8); f = np.interp(np.linspace(0, 1, n), k, p['f'] * np.exp(r.uniform(-p['bien'], p['bien'], 8))); f = f * (1 + p['run'] * np.interp(np.arange(n), np.arange(0, n + 400, 400), r.standard_normal(n // 400 + 2))); dut = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, 24), r.uniform(0, 1, 24) ** p['dut']); x = rang(f, 18, p['doc']) * (1 + p['nham'] * np.sin(pha(f / 2))) + p['on'] * r.standard_normal(n) * dut; dat(o, cong_huong(x, [(p['f1'], p['q'], 1), (p['f2'], p['q'], p['g2']), (p['f3'], p['q'], p['g3'])]) * dut * hinh(n, .05, .15), .28, .5); return vang(o, .6, p['v'])
def tau_(p, d=8.):
    o = trong(d); r = R(3); cuT = p['cu']; t = .1
    dat(o, loc(nhieu(d, 2), p['lo'], p['hi']) * (1 + p['nhap'] * np.sin(PI2 * T(d) / cuT)), 0, p['on']); dat(o, loc(nhieu(d, 5, 'nau'), 30, 200) * 2, 0, p['tr'])
    while t < d - .5:
        for a, g in ((0, 1), (p['g1'], .8), (p['g1'] + p['g2'], .95), (p['g1'] * 2 + p['g2'], .75)): dat(o, moc(p['f'] * r.uniform(.95, 1.05), .14, [(1, 1, p['t']), (2.3, .7, p['t'] * .7), (5.1, p['cao'], p['t'] * .4)], int(t * 99 + a * 999), p['cung']), t + a, g * p['go'])
        t += cuT
    return vang(o, .6, p['v'])
def cong_(p, d=8.):
    o = trong(d); r = R(6); x = trong(d)
    for i in range(int(p['n'])): dat(x, giot(np.exp(r.uniform(np.log(p['f']), np.log(p['f'] * p['r']))), r.uniform(.03, p['t']), r.uniform(1.2, p['len'])), r.uniform(0, d - .4), r.uniform(.2, 1), r.uniform(-.6, .6))
    dat(o, vang(x, p['tv'], p['v']), 0, 1.); y = trong(d)
    for i in range(int(p['m'])): dat(y, giot(r.uniform(350, 1400), r.uniform(.02, .07), r.uniform(1.2, 2.2)), r.uniform(0, d - .2), r.uniform(.2, 1), r.uniform(-.8, .8))
    dat(o, y, 0, p['suoi']); dat(o, loc(nhieu(d, 4), 300, 3500), 0, p['on']); return o
SAP = {'f': l(35, 160), 'c': u(.1, 2), 'tut': u(1.2, 2.6), 'nl': l(60, 900), 'nh': l(1200, 9000), 'nt': l(.03, .4), 'no': u(.1, 1.6), 'f2': l(150, 900), 't2': l(.02, .2), 'tre': u(0, .05), 'go': u(0, 1.2), 'tv': u(.3, 1.4), 'v': u(0, .5)}
SOT = {'n': l(40, 900), 't': l(.001, .03), 'luy': u(.6, 4), 'on': l(.005, .5), 'lo': l(300, 4000), 'hi': l(4500, 16000)}
TT = {'g': u(0, 5.99), 'c': u(-6, 14), 'nham': u(0, 1), 'fn': l(20, 140), 'on': u(0, 3), 'ep': l(.5, 12), 'g1': u(0, 2), 'f1': l(350, 1500), 'f2': l(1000, 3600), 'q': u(1.5, 7), 'cat': u(.12, 1.8)}
B = { # tên: (hàm, không gian thông số, nhãn đích)
 'chó': (lambda p: sum_([(cho_(p, i), t, g) for i, (t, g) in enumerate(((0, 1), (.32, .95), (.95, 1.)))], 1.5), THU, 'Bark|Dog|Bow-wow'),
 'chó2': (lambda p: tts(p, 'gau', 2.2, 3, .14), {**TT, 'cat': u(.12, .5)}, 'Bark|Dog|Bow-wow'), 'cáo2': (lambda p: tts(p, 'gau', 2.0, 3, .2), {**TT, 'c': u(6, 20), 'cat': u(.1, .5)}, 'Yip|Canidae, dogs, wolves|Wild animals|Howl'), 'gà2': (lambda p: tts(p, 'ooo', 2.4), {**TT, 'cat': u(1.1, 2.4)}, 'Crowing, cock-a-doodle-doo|Chicken, rooster'), 'khóc2': (lambda p: tts(p, 'hu', 3.2, 2, .12), {**TT, 'on': u(0, 1), 'ep': l(.5, 3), 'cat': u(.8, 2.)}, 'Crying, sobbing|Whimper|Baby cry, infant cry|Wail, moan'), 'ngáp2': (lambda p: tts(p, 'oap', 2.0), {**TT, 'c': u(-6, 6), 'ep': l(.5, 3), 'cat': u(.8, 2.)}, 'Yawn|Sigh|Groan'),
 'gà3': (ga2_, {'f': l(600, 1300), 'd1': u(.10, .3), 'd2': u(.08, .25), 'd3': u(.2, .5), 'd4': u(.5, 1.2), 'nghi': u(.01, .09), 'cuoi': u(.4, .9), 'run': l(.002, .06), 'nham': u(0, .8), 'doc': u(-.2, 1.2), 'on': u(0, 2), 'f1': l(700, 1900), 'f2': l(1600, 3300), 'f3': l(2800, 6000), 'g2': u(.2, 1.5), 'g3': u(.1, 1.2), 'q': u(1, 6), 'v': u(0, .4)}, 'Crowing, cock-a-doodle-doo|Chicken, rooster'),
 'gà mái': (gm_, {'f': l(300, 1100), 'd': u(.04, .13), 'nghi': u(.05, .25), 'doc': u(.1, 1.1), 'on': u(0, 2), 'f1': l(700, 1700), 'f2': l(1700, 3600), 'g2': u(.3, 1.4), 'q': u(1.5, 7)}, 'Cluck|Chicken, rooster|Fowl'),
 'cửa2': (cua2_, {'fc': l(300, 1500), 'chot': u(.2, 1.), 'r1': l(9, 45), 'r2': l(25, 160), 'f': l(280, 1700), 'quet': u(-.3, .3), 'meo': u(.01, .3), 't': l(.006, .05), 'k2': u(1.4, 2.8), 'k3': u(2.8, 5.5), 'on': u(0, 1.), 'v': u(.05, .4)}, 'Creak|Door|Squeak|Cupboard open or close|Sliding door'),
 'ếch2': (ech2s, {'f': l(400, 2200), 'tl': l(18, 120), 'd': u(.12, .5), 'len': u(-.2, .5), 't': l(.006, .06), 'k2': u(1.6, 3.2), 'g2': u(.1, 1), 'on': u(0, .6), 'nhip': u(.35, .9)}, 'Frog|Croak'),
 'khóc3': (khoc3, {'f': l(280, 750), 'd': u(.25, .95), 'n': u(3, 8), 'a': u(0, 1), 'he': u(1.1, 2.1), 'doc': u(.1, 1.3), 'hoi': l(.01, .5), 'nham': u(0, .6), 'fn': l(15, 90), 'nghi': u(.1, .3), 'hit': u(0, .8)}, 'Crying, sobbing|Whimper|Baby cry, infant cry|Wail, moan'),
 'sấm': (sam_, {'lo': l(20, 70), 'hi': l(120, 1500), 'n': u(2, 9), 'trai': u(.2, 1.8), 't': u(.8, 3.5), 'len': l(.004, .1), 'run': l(.02, .2), 'sau': u(0, .9), 'nl': l(300, 2500), 'nt': l(.04, .5), 'no': u(0, 1.2), 'mua': u(0, .12), 'v': u(0, .4)}, 'Thunder|Thunderstorm'),
 'tim': (tim_, {'f': l(32, 95), 'k': u(.8, 1.5), 'nhip': u(62, 105), 'cach': u(.2, .36), 'g2': u(.4, 1), 'tut': u(1, 2), 't': l(.06, .3), 'a': l(.003, .03), 'on': u(0, 3), 'cat': l(90, 900), 'nen': u(0, .15)}, 'Heart sounds, heartbeat'),
 'giấy': (sot_, SOT, 'Crumpling, crinkling|Rustle|Tearing'), 'lá': (lambda p: sot_(p, 3.), SOT, 'Rustling leaves|Rustle'),
 'chì': (chi_, {'d': l(.05, .35), 'nghi': l(.01, .2), 'hat': l(8, 200), 'sau': u(0, 1), 'f': l(900, 6500), 'q': u(.6, 3), 'g2': u(0, 1.2), 'mu': u(.3, 1.6), 'fg': l(300, 1600), 'go': u(0, .6)}, 'Writing'),
 'xu': (xu_, {'f': l(1800, 7500), 'b': u(.12, .4), 'giam': u(.6, .93), 'mem': u(.7, .97), 't': l(.03, .5), 'k2': u(1.2, 2.), 'k3': u(1.9, 3.2), 'k4': u(2.8, 4.5), 'g2': u(.2, 1.2), 'g3': u(.1, 1), 'on': u(0, 1.), 'v': u(0, .4)}, 'Coin (dropping)|Chink, clink'),
 'sầm': (sap_, SAP, 'Slam|Door|Bang'), 'bịch': (sap_, SAP, 'Thump, thud|Thunk'),
 'trâu': (trau_, {'f': l(85, 260), 'd': u(1.1, 1.9), 'k': u(.9, 1.5), 'dau': u(.55, 1), 'cuoi': u(.5, 1), 'doc': u(.1, 1.2), 'nham': u(0, .9), 'on': u(0, .8), 'f1': l(280, 900), 'f2': l(750, 1900), 'f3': l(1900, 3800), 'g2': u(.1, 1.2), 'g3': u(0, .9), 'q': u(2, 9), 'v': u(0, .4)}, 'Moo|Cattle, bovinae'),
 'chuột': (chuot_, {'d': l(.02, .16), 'f': l(1500, 7500), 'h2': u(0, .8), 'on': u(0, .6), 'nham': u(0, .9), 'fn': l(30, 250), 'g': l(.01, .12), 'nghi': u(.05, .5), 'cao': u(0, .8)}, 'Mouse|Rodents, rats, mice|Squeak'),
 'bão': (bao_, {'a1': l(150, 700), 'r1': u(1.3, 4), 'q1': u(.6, 6), 'a2': l(500, 1900), 'r2': u(1.2, 3), 'q2': u(1.5, 12), 'g2': u(0, 1), 'sau': u(.1, .9), 'tram': u(0, 4)}, 'Wind|Wind noise (microphone)|Howl'),
 'nứt': (nut_, {'nl': l(300, 4000), 'nt': l(.03, .4), 'no': u(.1, 1.4), 'n': u(8, 60), 'f': l(1200, 4500), 'rong': u(1.5, 4), 't': l(.03, .5), 'on': u(0, 1.4), 'mu': u(.8, 2.6), 'trai': u(.3, 1.4), 'v': u(0, .35)}, 'Shatter|Glass|Breaking|Smash, crash'),
 'nhai': (nhai_, {'d': u(.06, .25), 'nhip': u(.2, .5), 'n': l(4, 60), 't': l(.001, .02), 'f1': l(400, 2500), 'f2': l(1800, 7000), 'q': u(.6, 5), 'g2': u(.1, 1.4)}, 'Chewing, mastication|Biting|Crunch'),
 'cửa3': (cua3_, {'fc': l(300, 1500), 'chot': u(.1, .9), 'd': u(.7, 1.6), 'f': l(120, 1300), 'bien': u(.05, .6), 'run': l(.002, .1), 'dut': u(.1, 2.5), 'doc': u(-.2, 1.2), 'nham': u(0, .9), 'on': u(0, 1.5), 'f1': l(400, 1400), 'f2': l(1100, 3000), 'f3': l(2500, 6000), 'q': u(1.5, 9), 'g2': u(.2, 1.5), 'g3': u(.1, 1.2), 'v': u(0, .4)}, 'Creak|Door|Squeak|Sliding door|Cupboard open or close'),
 'tàu': (tau_, {'cu': u(.9, 2.2), 'lo': l(60, 400), 'hi': l(700, 5000), 'nhap': u(0, .6), 'on': u(.05, .8), 'tr': u(0, 1.2), 'g1': u(.08, .2), 'g2': u(.12, .5), 'f': l(120, 900), 't': l(.02, .15), 'cao': u(0, 1), 'cung': u(.3, 2.5), 'go': u(.1, 1), 'v': u(0, .4)}, 'Clickety-clack|Train|Railroad car, train wagon|Rail transport'),
 'cống': (cong_, {'n': l(8, 90), 'f': l(300, 1200), 'r': u(1.5, 4), 't': u(.05, .15), 'len': u(1.4, 2.6), 'tv': u(1., 3.), 'v': u(.1, .7), 'm': l(30, 500), 'suoi': u(0, .6), 'on': l(.002, .2)}, 'Drip|Trickle, dribble|Water|Stream|Gurgling|Echo'),
 'cáo': (lambda p: sum_([(cho_(p, i), t, g) for i, (t, g) in enumerate(((0, 1), (.42, .95), (.85, 1.)))], 1.5), {**THU, 'f': l(500, 1500)}, 'Yip|Canidae, dogs, wolves|Wild animals|Howl'),
 'gà': (ga_, {'f': l(550, 1300), 'doc': u(.2, 1), 'on': u(0, 1.2), 'nham': u(0, .8), 'fn': l(25, 110), 'f1': l(700, 1700), 'f2': l(1500, 3400), 'g2': u(.3, 1.4), 'g3': u(.1, 1), 'q': u(1.5, 6)}, 'Crowing, cock-a-doodle-doo|Chicken, rooster'),
 've': (ve_, {'f': l(3200, 7500), 'rong': l(.02, .4), 'on': u(.1, 1), 'th': u(0, 1), 's': u(.2, .95), 'am': l(15, 260), 'v': u(0, 1)}, 'Insect|Cricket'),
 'ngáy': (ngay2, {'f': l(18, 90), 't': l(.03, .4), 'on': u(.2, 1), 'gio': u(0, 1.5), 'f1': l(150, 600), 'f2': l(500, 1700), 'g2': u(.2, 1.4), 'g3': u(.1, 1), 'q': u(1.5, 7), 'd': u(.7, 1.5), 'tho': u(0, .8)}, 'Snoring'),
 'cửa': (cua_, {'lo': l(18, 120), 'hi': l(70, 420), 't': l(.01, .3), 'on': u(0, .8), 'meo': u(.02, .5), 'f1': l(300, 1100), 'f2': l(800, 2400), 'f3': l(1800, 5000), 'g2': u(.3, 1.6), 'g3': u(.2, 1.4), 'q': u(3, 16), 'chot': u(.1, .9), 'v': u(0, .4)}, 'Creak|Door|Squeak|Cupboard open or close'),
 'gõ': (go__, {'f': l(90, 420), 't': l(.02, .12), 'k2': u(1.6, 2.8), 'g2': u(.1, 1), 'k3': u(3, 6), 'g3': u(0, .7), 'nl': l(100, 1500), 'nh': l(1800, 9000), 'tn': l(.006, .06), 'on': u(.1, 2.5), 'n': u(3, 5.9), 'v': u(0, .4)}, 'Knock|Door|Tap'),
 'xe máy': (xe_, dcu, 'Motorcycle|Engine|Accelerating, revving, vroom|Engine starting|Light engine (high frequency)'),
 'xe buýt': (lambda p: xe_(p, True), {**dcu, 'f': l(12, 40)}, 'Bus|Truck|Heavy engine (low frequency)|Medium engine (mid frequency)|Engine|Idling'),
 'xèo': (xeo_, {'lo': l(900, 6000), 'nh': u(.1, .95), 'on': u(.2, 1.2), 'cl': l(700, 4000), 'ct': l(.001, .01), 'cr': u(.3, 3), 'n': l(40, 500)}, 'Sizzle|Frying (food)'),
 'trống cuộn': (ran_, {'tl': l(14, 34), 'lo': l(500, 2500), 'hi': l(4000, 14000), 't': l(.03, .25), 'th': u(.1, 1.2), 'f': l(130, 280)}, 'Drum roll|Snare drum'),
 'sai': (sai_, {'f': l(80, 260), 'k': u(.7, 1), 'v': u(0, 1), 'cat': l(1500, 12000)}, 'Buzzer|Beep, bleep|Alarm'),
 'ếch': (echs, {'f': l(30, 260), 't': l(.05, .5), 'on': u(0, .6), 'f1': l(350, 1300), 'f2': l(1100, 3000), 'g2': u(.2, 1.4), 'q': u(3, 12), 'd': u(.1, .5), 'n': u(8, 20)}, 'Frog|Croak'),
 'vỗ tay': (tay_, {'ng': u(10, 46), 'lo': l(500, 1100), 'hi': l(1300, 3200), 'q': u(.7, 3), 'g2': u(0, 1), 't': l(.002, .02), 'v': u(0, .5)}, 'Applause|Clapping'),
 'khóc': (khoc_, {'f': l(240, 620), 'd': u(.16, .55), 'nghi': u(.03, .16), 'he': u(1., 1.6), 'doc': u(.7, 1.6), 'hoi': l(.01, .4), 'hit': u(0, .9)}, 'Crying, sobbing|Whimper|Baby cry, infant cry|Wail, moan'),
 'ngáp': (ngap_, {'f': l(130, 420), 'd': u(1., 2.2), 'he': u(1., 1.45), 'doc': u(.8, 1.8), 'hoi': l(.01, .6), 'gio': u(0, 1.)}, 'Yawn|Sigh|Groan'),
 'mèo': (meo_, {'f': l(420, 1100), 'd': u(.45, 1.2), 'he': u(1.1, 2.), 'doc': u(.4, 1.6), 'hoi': l(.005, .2), 'rung': u(0, .03)}, 'Meow|Cat'),
 'quạ': (lambda p: sum_([(qua_(p, i), t, 1.) for i, t in enumerate((0, .5, 1.05))], 1.7), {'f': l(250, 900), 'd': u(.2, .5), 't': l(.05, .6), 'on': u(.1, 1), 'th': u(0, 1), 'doc': u(.1, .8), 'nham': u(0, 1), 'fn': l(40, 130), 'f1': l(800, 1800), 'f2': l(1500, 3200), 'g2': u(.4, 1.5), 'q': u(1.5, 6)}, 'Crow|Caw'),
 'bước gỗ': (buocs, bc, 'Walk, footsteps'), 'bước đất': (buocs, {**bc, 'f': l(45, 130), 'nl': l(80, 700), 'nh': l(1000, 7000)}, 'Walk, footsteps|Run'),
 'mưa đá': (da_, {'lo': l(400, 2000), 'hi': l(2200, 7000), 'q': u(.8, 6), 't': l(.001, .012), 'n': l(120, 900), 'on': u(.05, .8), 'nl': l(600, 4000)}, 'Rain|Raindrop|Rain on surface|Patter'),
 'pháo': (no_, {'f': l(35, 90), 'tb': l(.3, 1.4), 'tr': u(.4, 1.8), 'cat': l(900, 9000), 't': l(.15, 1.1), 'lt': u(.1, 1.2), 'n': u(20, 90), 'v': u(.1, .6)}, 'Fireworks|Firecracker|Explosion|Boom'),
 'ồ': (o_, {'n': u(6, 24), 'c': u(-2, 6), 'l': u(.02, .4), 'v': u(0, .4), 's': u(0, 40)}, 'Crowd|Gasp|Cheering|Human group actions|Shout|Children shouting'),
 'cười': (cuoi_, {'n': u(6, 26), 'c': u(-2, 6), 'l': u(.3, 2.2), 'v': u(0, .35), 's': u(0, 40)}, 'Laughter|Chuckle, chortle|Giggle|Belly laugh'),
}
_P = {}
def P(ten):
    if not _P: _P.update(json.loads(pathlib.Path(__file__).with_name('tham-so.json').read_text('utf8')))
    return _P[ten]['p']
def lay(ten, **k): return np.nan_to_num(np.atleast_2d(B[ten][0]({**P(ten), **k})))
def tao(r, S): return {k: float(r.uniform(a, b) if t == 'u' else np.exp(r.uniform(np.log(a), np.log(b)))) for k, (t, a, b) in S.items()}
def lan(r, p, S, k): return {n: float(np.clip(p[n] + r.normal() * k * (b - a), a, b) if t == 'u' else np.clip(p[n] * np.exp(r.normal() * k * np.log(b / a)), a, b)) for n, (t, a, b) in S.items()}
if __name__ == '__main__':
    import importlib.util, tempfile, soundfile as sf
    sp = importlib.util.spec_from_file_location('nghe', pathlib.Path(__file__).with_name('nghe-thu.py')); ng = importlib.util.module_from_spec(sp); sp.loader.exec_module(ng); ID = {a for a, _ in ng.nghe_x(np.random.randn(SR) * .1, SR, 527)}
    n1, n2 = 260, 200
    for ten in sys.argv[1:] or B:
        f, S, d = B[ten]; d = [x for x in d.split('|') if x in ID]; r = R(7); best = None; tf = f'/tmp/tim_{ten.replace(" ", "_")}.wav'
        for i in range(n1 + n2):
            p = tao(r, S) if i < n1 or best is None else lan(r, best[1], S, .16 if i < n1 + n2 // 2 else .07)
            try: x = np.nan_to_num(np.atleast_2d(f(p)))
            except Exception as e: continue
            L = dict(ng.nghe_x(chuan(x) * .8, SR, 527)); s = max(L[a] for a in d) + .3 * sum(sorted(L[a] for a in d)[-3:]) - .3 * L['Music'] - .15 * L['Sound effect']
            if best is None or s > best[0]: best = (s, p, sorted(L.items(), key=lambda a: -a[1])[:4])
        K = json.loads(F.read_text('utf8')) if F.exists() else {}; K[ten] = {'diem': round(best[0], 3), 'p': {a: round(b, 5) for a, b in best[1].items()}, 'nghe': best[2]}; F.write_text(json.dumps(K, ensure_ascii=False, indent=0), 'utf8'); print(ten, round(best[0], 2), best[2], flush=True)
