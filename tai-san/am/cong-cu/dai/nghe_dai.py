"""Tai máy: CED-tiny (AudioSet) nghe 225 tiếng, ghi tai-san/am/dai/nghe-am.json. Tiếng nào phải giống thật mà máy không nhận ra đúng loại thì lam_dai.py trừ 0,5 điểm.
    python3 dai/nghe_dai.py [mã ...]      (cần sherpa-onnx, huggingface_hub)"""
import sys, json, pathlib, importlib.util as iu
O = pathlib.Path(__file__).resolve().parent; C = sys.argv[1:]; sys.argv = ['x']; s = iu.spec_from_file_location('ng', O.parent / 'nghe-thu.py'); N = iu.module_from_spec(s); s.loader.exec_module(N)
DA = O.parent.parent / 'dai'; D = json.loads((DA / 'do-am.json').read_text('utf8')); g = DA / 'nghe-am.json'; o = json.loads(g.read_text('utf8')) if g.exists() else {}
for k in sorted(D):
    if k[0] == 'A' and (not C or k in C): o[k] = N.nghe(DA / f'{k}.ogg', 8)
g.write_text(json.dumps(o, ensure_ascii=False), 'utf8')
