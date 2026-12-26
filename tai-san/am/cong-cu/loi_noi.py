"""Giọng người cho tiếng đám đông và nhân vật lạ: đọc bằng VieNeu-TTS (Apache-2.0) với các giọng dựng sẵn; am.py đổi cao độ và chồng lớp sau.
    VIENEU_DIR=<thư mục script của skill vieneu-tts> ~/.vieneu-tts/venv/bin/python loi_noi.py loi"""
import os, sys, pathlib, numpy as np, soundfile as sf
sys.path.insert(0, os.environ['VIENEU_DIR'])
import vieneu_tts as vt
O = pathlib.Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True)
NAM = ['Hải Đăng', 'Quang Sơn', 'Phạm Tuyên', 'Xuân Vĩnh', 'Quốc Tuấn', 'Adam', 'Thái Sơn']; NU = ['Trúc Ly', 'Ngọc Huyền', 'Đoan Trang', 'Ngọc Trân', 'Mỹ Duyên', 'Quỳnh Anh', 'Kim Thanh']
CA = [v for p in zip(NAM, NU) for v in p]; C = {}
CHO = ['Rau tươi đây, mua giúp em mớ rau đi chị ơi.', 'Cá này bao nhiêu một cân hả bác?', 'Bớt cho cháu một chút được không ạ?', 'Hôm nay đông khách quá nhỉ.', 'Cam ngọt lắm, ăn thử một miếng đi anh.', 'Để tôi cân thêm cho hai lạng nữa nhé.', 'Bà ơi, cháu gửi tiền này.', 'Chiều nay nhà mình ăn gì đấy?', 'Trời hôm nay mát thật đấy bác nhỉ.', 'Đi nhanh lên kẻo muộn mất rồi.', 'Mai nhớ sang nhà tôi chơi nhé.', 'Ừ, để tôi hỏi lại nhà tôi xem sao.', 'Con mèo nhà bác dạo này béo thế.', 'Cho tôi hai bát ít bún nhiều rau nhé.']
for i, v in enumerate(CA): C[f'cho{i:02d}'] = (v, CHO[i])
for i, v in enumerate(CA[:12]): C[f'cuoi{i:02d}'] = (v, ['[cười] Ha ha ha ha ha!', 'Hi hi hi hi, [cười] ha ha ha!', '[cười] Hê hê hê hê!'][i % 3])
for i, v in enumerate(CA[:12]): C[f'o{i:02d}'] = (v, ['Ồ!', 'Ôi!', 'Ồ ồ!', 'Ơ!'][i % 4])
for i, v in enumerate(CA[:8]): C[f'covu{i:02d}'] = (v, ['Cố lên! Cố lên!', 'Hay quá! Hoan hô!'][i % 2])
for i, v in enumerate(NU[:6] + NAM[:3]): C[f'lop{i:02d}'] = (v, ['Chúng em chào cô ạ!', 'Thưa cô, em biết ạ!', 'Cậu cho tớ mượn cục tẩy với.'][i % 3])
C |= {'ngap': ('Hải Đăng', '[thở dài] Oáp... oáp...'), 'ngap2': ('Trúc Ly', 'Hơ ơ ơ... oáp.'), 'khoc': ('Ngọc Huyền', 'Hu hu hu hu... hức... hu hu hu.'), 'khoc2': ('Đoan Trang', 'Hức hức... hu hu... hức.'),
      'da': ('Thiền Tâm Đức', 'Hừm... ai gọi ta đó?'), 'cay': ('Thanh Bình', 'Ô hô... ngồi nghỉ dưới bóng ta đi cháu.'), 'trang': ('Thiện Minh', 'Chào Bi. Khuya rồi, ngủ đi thôi.'), 'oc': ('Mỹ Duyên', 'Úm ba la, biến hình!'), 'rua': ('Thiền Tâm Đức', 'Ừm... từ từ... rồi cũng tới.'), 'vet': ('Quỳnh Anh', 'Chào Bi! Chào Bi! Ăn chuối!')}
for i, v in enumerate(['Hải Đăng', 'Quang Sơn', 'Ngọc Huyền', 'Adam', 'Xuân Vĩnh', 'Đoan Trang']):
    C |= {f'gau{i}': (v, ['Gâu!', 'Âu! Âu!', 'Oẳng!'][i % 3]), f'ooo{i}': (v, ['Ò ó o o o!', 'Ò ó o ò!'][i % 2]), f'hu{i}': (v, ['Hu hu hu hu hu.', 'Oa oa oa oa.', 'Hức hức hức.'][i % 3]), f'oap{i}': (v, ['Oáp...', 'Ha a a a...', 'Ơ ơ... phù.'][i % 3]), f'woa{i}': (v, ['Ồ ồ ồ!', 'Oa!', 'Wow!'][i % 3])}
if __name__ == '__main__':
    may = vt.Engine('int8')
    tts = may.tts
    for i, (k, (v, t)) in enumerate(C.items()):
        f = O / f'{k}.ogg'
        if f.exists(): continue
        np.random.seed(100 + i); x = np.asarray(tts.infer(t, voice=tts.get_preset_voice(v), apply_watermark=False, temperature=.9), np.float32); sf.write(f, x, 48000, format='OGG', subtype='VORBIS'); print(k, round(len(x) / 48000, 2), flush=True)
