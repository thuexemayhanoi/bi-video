"""Tai máy: hai mô hình nhận dạng tiếng độc lập, chỉ chạy CPU: CED-tiny (Apache-2.0, qua sherpa-onnx) và AST (BSD-3, bản ONNX nén). Cả hai biết 527 loại tiếng của AudioSet.
    python3 nghe-thu.py [mã ...]      ghi nhãn vào tai-san/am/nghe-am.json"""
import sys, json, pathlib, numpy as np, soundfile as sf, sherpa_onnx as so
from huggingface_hub import hf_hub_download
from scipy.signal import resample_poly
KHO = 'k2-fsa/sherpa-onnx-ced-tiny-audio-tagging-2024-04-19'; GOC = pathlib.Path(__file__).resolve().parent.parent
CSV = hf_hub_download(KHO, 'class_labels_indices.csv')
may = so.AudioTagging(so.AudioTaggingConfig(model=so.AudioTaggingModelConfig(ced=hf_hub_download(KHO, 'model.onnx'), num_threads=1), labels=CSV, top_k=527))
def nghe_x(x, sr=48000, k=6):
    x = np.asarray(x, np.float32); x = x.mean(0) if x.ndim > 1 else x; x = resample_poly(x, 1, sr // 16000).astype(np.float32); x = x - x.mean(); x = x / (np.abs(x).max() + 1e-9) * .6
    if len(x) < 16000: x = np.pad(x, (0, 16000 - len(x)))
    D = {}; M = [x[i:i + 160000] for i in range(0, len(x), 160000)]; M = [m for m in M if len(m) >= 16000 or len(M) == 1]
    for m in M:
        s = may.create_stream(); s.accept_waveform(16000, m)
        for e in may.compute(s, 527): D[e.name] = D.get(e.name, 0) + e.prob / len(M)
    return [(a, round(float(b), 3)) for a, b in sorted(D.items(), key=lambda t: -t[1])[:k]]
def nghe(f, k=6): x, sr = sf.read(f, dtype='float32'); return nghe_x(x.T, sr, k)
def ast():
    import onnxruntime as ort, kaldi_native_fbank as kf
    K = 'onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX'; o = ort.SessionOptions(); o.intra_op_num_threads = 2; m = ort.InferenceSession(hf_hub_download(K, 'onnx/model_quantized.onnx'), o); L = json.load(open(hf_hub_download(K, 'config.json')))['id2label']
    def f(tep, k=6):
        x, sr = sf.read(tep, dtype='float32'); x = resample_poly(x.mean(1) if x.ndim > 1 else x, 1, sr // 16000).astype(np.float32); x = x[:163840]; x = (x - x.mean()) / (np.abs(x).max() + 1e-9) * .6
        c = kf.FbankOptions(); c.frame_opts.dither = 0; c.frame_opts.window_type = 'hanning'; c.frame_opts.samp_freq = 16000; c.mel_opts.num_bins = 128; c.use_energy = False; c.htk_compat = True; b = kf.OnlineFbank(c); b.accept_waveform(16000, x.tolist()); b.input_finished()
        F = np.zeros((1024, 128), np.float32); n = min(1024, b.num_frames_ready)
        for i in range(n): F[i] = b.get_frame(i)
        z = m.run(None, {m.get_inputs()[0].name: ((F + 4.2677393) / 9.1379948)[None]})[0][0]; q = 1 / (1 + np.exp(-z)); return [(L[str(i)], round(float(q[i]), 3)) for i in np.argsort(-q)[:k]]
    return f
if __name__ == '__main__':
    D = json.loads((GOC / 'do-am.json').read_text('utf8')); g = GOC / 'nghe-am.json'; R = json.loads(g.read_text('utf8')) if g.exists() else {}; tai2 = ast()
    for m in D:
        if len(sys.argv) > 1 and m['ma'] not in sys.argv[1:]: continue
        f = GOC / 'tep' / f"{m['ma']}.ogg"; R[m['ma']] = {'ced': nghe(f), 'ast': tai2(str(f))}
    g.write_text(json.dumps(R, ensure_ascii=False), 'utf8')
