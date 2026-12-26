"""Đọc kịch bản bằng giọng MC Bi đã khóa trong tai-san/giong-bi/giong-mc.json.

    python cong-cu/doc-giong-mc.py kichban.txt ra.wav      (hoặc ra.mp3)

Cần: FFmpeg, numpy, praat-parselmouth, và VieNeu-TTS v3 Turbo.
VIENEU_PY  = python trong venv của VieNeu (mặc định ~/.vieneu-tts/venv/bin/python)
VIENEU_CLI = đường dẫn file vieneu_tts.py
"""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, parselmouth
from parselmouth.praat import call

CH = json.loads((Path(__file__).parent.parent / 'tai-san/giong-bi/giong-mc.json').read_text('utf8'))
G, C = CH['nguon'], CH['chinh']


def doc(kichban, tam):
    py = os.environ.get('VIENEU_PY', str(Path.home() / '.vieneu-tts/venv/bin/python'))
    subprocess.run([py, os.environ['VIENEU_CLI'], 'script', kichban, '-o', tam, '--voice', G['giong_goc'],
                    '--seed', str(G['seed']), '--precision', G['precision'], '--formats', 'wav'],
                   check=True, stdout=subprocess.DEVNULL)
    return str(Path(tam) / 'narration.wav')


def rut_nghi(x, sr):
    """Nghỉ trên 0,14 s được rút: nghỉ ngắn còn một nửa, nghỉ vừa còn nghi_ngan, nghỉ hết câu còn nghi_dai."""
    h = int(sr * .01); n = len(x) // h
    e = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
    im = e < np.percentile(e, 95) - 34
    ra, i = [], 0
    while i < n:
        j = i
        while j < n and im[j] == im[i]: j += 1
        doan, dai = x[i * h:j * h], (j - i) * .01
        if im[i] and dai > .14:
            giu = min(dai, C['nghi_ngan_giay'] if dai < .42 else C['nghi_dai_giay']) if i > 0 and j < n else .05
            m = int(giu * sr / 2)
            doan = doan[:m] * np.linspace(1, 0, m) ** .5 if dai <= giu else np.concatenate([doan[:m], doan[-m:]])
        ra.append(doan); i = j
    return np.concatenate(ra)


def main(kichban, ra):
    chu = re.sub(r'(?m)^\s*(//|#).*$|\[[^\]]*\]|^@[^:\n]*:', ' ', Path(kichban).read_text('utf8'))
    so_chu = len(re.findall(r'\w+', chu))
    with tempfile.TemporaryDirectory() as tam:
        s = parselmouth.Sound(doc(kichban, tam)); sr = int(s.sampling_frequency)
        s = parselmouth.Sound(rut_nghi(s.values[0], sr), sr)
        k = max(.72, min(1.1, so_chu / C['chu_moi_giay'] / s.duration))   # giữ nhịp, không ép quá 1,39 lần
        s.scale_peak(.7)
        s = call(s, 'Change gender', 85, 480, C['formant'], C['f0_hz'], C['mo_rong_ngu_dieu'], k)
        s.scale_peak(.9); t = str(Path(tam) / 'chinh.wav'); s.save(t, 'WAV')
        loc = ('highpass=f=85,equalizer=f=280:t=q:w=1:g=-1.5,equalizer=f=3600:t=q:w=1.1:g=2.2,highshelf=f=9000:g=1.5,'
               'acompressor=threshold=-20dB:ratio=2.6:attack=6:release=90:makeup=2,alimiter=limit=0.89,'
               f"loudnorm=I={C['lufs']}:TP=-1.5:LRA=7")
        ma = ['-c:a', 'libmp3lame', '-b:a', '192k'] if ra.endswith('.mp3') else []
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', t, '-af', loc, '-ar', '48000', *ma, ra], check=True)
    print(f'{ra}: {so_chu} chữ, {s.duration:.1f} giây, {so_chu / s.duration:.1f} chữ/giây')


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(*sys.argv[1:])
