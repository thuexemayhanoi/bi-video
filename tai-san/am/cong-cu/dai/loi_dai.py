"""Câu thoại ngắn cho 225 tiếng của phim dài: đọc bằng VieNeu-TTS (Apache-2.0), giọng dựng sẵn, không nhân bản giọng ai. hieu_dai.py đổi cao độ, lọc, chồng lớp.
    VIENEU_DIR=<thư mục script của skill vieneu-tts> ~/.vieneu-tts/venv/bin/python dai/loi_dai.py dai/loi"""
import os, sys, pathlib, numpy as np, soundfile as sf
sys.path.insert(0, os.environ['VIENEU_DIR'])
import vieneu_tts as vt
O = pathlib.Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True)
NAM = ['Hải Đăng', 'Quang Sơn', 'Phạm Tuyên', 'Xuân Vĩnh', 'Quốc Tuấn', 'Adam', 'Thái Sơn']; NU = ['Ngọc Huyền', 'Đoan Trang', 'Ngọc Trân', 'Mỹ Duyên', 'Quỳnh Anh', 'Kim Thanh']
CA = [v for p in zip(NAM, NU) for v in p]; C = {}
def nhom(k, V, T): C.update({f'{k}{i}': (v, T[i % len(T)]) for i, v in enumerate(V)})
nhom('da', CA[:8], ['Dạ!', 'Dạ ạ!', 'Dạ có ạ!']); nhom('co', CA[:4], ['Có!', 'Có ạ!']); nhom('phu', CA[:8], ['Phù... may quá.', 'Phù...', 'Ôi giời, hú hồn.'])
nhom('hobi', CA[:9], ['Bi ơi! Bi ơi!', 'Cố lên Bi ơi!', 'Bi! Bi! Bi! Bi!']); nhom('xi', CA[:8], ['Ai mới là Bi thật?', 'Tớ là Bi đây mà.', 'Dép của tớ đâu rồi?', 'Nhà mình ở vũ trụ nào ấy nhỉ?'])
nhom('thoi', CA[:6], ['Tâu bệ hạ, có việc gấp!', 'Cho tôi hỏi đường ra bến xe buýt với!', 'Lính đâu, gươm đâu?', 'Ô, thế kỷ này nóng nhỉ!', 'Khủng long nhà ai thả rông thế?', 'Ai làm rơi cái rìu đá đây?'])
nhom('cai', CA[:6], ['Tớ phải đứng giữa chứ!', 'Áo choàng của tớ đâu?', 'Khoan, ai mang theo nước không?', 'Tại cậu đến muộn đấy!', 'Trật tự nghe đội trưởng nói!', 'Tớ buồn đi vệ sinh.'])
nhom('chen', CA[:6], ['Tránh ra cho tôi qua với!', 'Từ từ, ai giẫm phải chân tôi!', 'Xếp hàng đi chứ!', 'Bác ơi, cái đuôi của bác!', 'Tôi đến trước mà!', 'Cho tôi hai mớ rau!'])
nhom('khoc', CA[:6], ['Hu hu hu! Hết bún rồi!', 'Oa oa oa! Thương quá!', 'Hức hức... hu hu!']); nhom('tau', CA[:6], ['Muôn tâu bệ hạ!', 'Muôn tâu!']); nhom('reo', CA[:7], ['Hoan hô! Hoan hô!', 'Cố lên kẻ xấu ơi! Ơ, nhầm!', 'Hay quá!'])
nhom('tham', CA[:5], ['Nghe này... đừng nói với ai nhé...', 'Con ốc sên biết hết đấy...', 'Suỵt... nó đang nghe kìa...', 'Dưới giếng có tiếng gì ấy...']); nhom('ru', ['Kim Thanh', 'Quang Sơn', 'Phạm Tuyên', 'Hải Đăng', 'Ngọc Huyền'], ['À ơi... à ời... ngủ đi con, ngủ cho ngoan... à ơi...'])
nhom('khau', CA[:4], ['Lao động là vinh quang! Nghỉ trưa là quyền lợi!']); nhom('cuoil', CA[:10], ['[cười] Ha ha ha ha ha!', '[cười] Hí hí hí hí!', '[cười] Hô hô hô hô!']); nhom('oap', CA[:5], ['Oáp...', 'Ơ ơ... oáp.'])
C.update({'loa': ('Thanh Bình', 'A lô, a lô. Loa phường xin thông báo. A lô.'), 'than': ('Thái Sơn', 'Ta là Than. Cho ta mượn cái áo một lát.'), 'dangvui': ('Quỳnh Anh', 'Lỗi. Phát hiện người dân đang vui.'), 'hanhtinh': ('Mỹ Duyên', 'Bờ lú ba lá, bún bún, lú bà la bún?'),
 'tenten': ('Hải Đăng', 'Tèn tén ten! Ten tén tèn! Tén ten!'), 'tangtang': ('Hải Đăng', 'Tằng tăng, tằng tăng, tằng tắng tằng.'), 'khonglo': ('Quang Sơn', 'Con kiến nào vừa hắt hơi đấy nhỉ?'), 'mukin': ('Hải Đăng', 'A lô, có nghe rõ không? Con quên mang dép rồi.'),
 'demnguoc': ('Xuân Vĩnh', 'Năm. Bốn. Ba. Hai. Một. Phóng!'), 'bodam': ('Quốc Tuấn', 'Trạm mặt đất gọi Bi. Nghe rõ trả lời.'), 'metre': ('Kim Thanh', 'Bi ơi! Về ăn cơm mau lên! Có nghe thấy không?'), 'bikeu': ('Hải Đăng', 'Meo meo. Cạp cạp. Ụm bò. Be be be.'),
 'bisua': ('Hải Đăng', 'Gâu... gâu ạ. Em xin hết ạ.'), 'tuongdoc': ('Phạm Tuyên', 'Bài toán: Một khúc xương cộng một khúc xương, bằng hai khúc xương. Hết bài.'), 'suibot': ('Hải Đăng', 'Em chào cô ạ, em bị ướt vở rồi.'), 'ehem': ('Quốc Tuấn', 'E hèm! E hèm! A lô.'),
 'lichsu': ('Ngọc Huyền', 'Dạ thưa quý khách, quý khách sắp muộn rồi ạ. Xin cảm ơn.'), 'but': ('Thiền Tâm Đức', 'Vì sao con khóc? Phí tư vấn hai điều rưỡi nhé.'), 'thaybe': ('Xuân Vĩnh', 'Các em trật tự! Thầy ở dưới này! Trật tự!'), 'toa': ('Thiện Minh', 'Tòa tuyên án... oáp... phạt nghỉ thêm ba ngày.'),
 'gatin': ('Quang Sơn', 'Cục ta cục tác! Kính chào quý vị và các bạn, đây là bản tin chuồng gà.'), 'muoixl': ('Mỹ Duyên', 'Em xin lỗi, em lỡ đốt anh rồi ạ.'), 'dien': ('Adam', 'Diễn!'), 'cat': ('Adam', 'Cắt!'), 'com': ('Thái Sơn', 'Cơm! Cơm! Cơm!'),
 'hattam': ('Thái Sơn', 'Kỳ cọ, kỳ cọ, cái lưng ta to như quả núi... la la la...'), 'nha': ('Thiện Minh', 'Bi ơi, đóng cửa vào kẻo gió lùa, ta lạnh gạch.'), 'nghi': ('Phạm Tuyên', 'Không biết tối nay có bún không nhỉ...'), 'tuongtram': ('Thanh Bình', 'Chào buổi sáng. Cậu lại quên đổ nước cho tôi.'),
 'dau1': ('Quang Sơn', 'Đi bên trái!'), 'dau2': ('Adam', 'Đi bên phải chứ!'), 'dau3': ('Đoan Trang', 'Đi ăn đã!'), 'cuoiac': ('Thái Sơn', '[cười] Ha ha ha ha ha! Khụ, khụ khụ. Nước, nước!'), 'phuthuy': ('Kim Thanh', 'Ta nguyền cho ngươi... ơ... ờ... thôi, ta về đây.'), 'coc': ('Quốc Tuấn', 'Phù... may quá... vẫn là cóc.'),
 'bigia': ('Thiện Minh', '[cười] Khà khà khà khà khà.'), 'sach': ('Kim Thanh', 'Chậc chậc. Đọc sách mà ngủ gật thế à.'), 'mit': ('Mỹ Duyên', '[cười] Hi hi hi hi hi! Hi hi hi hi!'), 'cuday': ('Quang Sơn', 'Cụ dậy rồi! Cụ dậy rồi bà con ơi!'), 'megoi': ('Kim Thanh', 'Bi ơi... Bi ơi... dậy đi con...'),
 'maychu': ('Ngọc Trân', 'Thông báo. Máy chủ sẽ bảo trì sau mười phút. Xin đừng tắt mặt trời.'), 'tuonglenh': ('Phạm Tuyên', 'Ngồi! Đứng! Bắt tay! Giỏi lắm!'), 'muoichua': ('Quỳnh Anh', 'Ơ cái thằng này, chân gì mà hôi thế!'), 'radio': ('Ngọc Trân', 'Và sau đây là bài hát theo yêu cầu của bạn đọc ở xóm Đình.'), 'nacgam': ('Thái Sơn', 'Gừ... gừ...'), 'hatxi': ('Thái Sơn', 'Ắt... ắt... ắt xì!'), 'tat': ('Hải Đăng', 'Ai tắt tiếng rồi à?')})
if __name__ == '__main__':
    may = vt.Engine('int8'); tts = may.tts
    for i, (k, (v, t)) in enumerate(C.items()):
        f = O / f'{k}.ogg'
        if f.exists(): continue
        np.random.seed(500 + i); x = np.asarray(tts.infer(t, voice=tts.get_preset_voice(v), apply_watermark=False, temperature=.85), np.float32); sf.write(f, x, 48000, format='OGG', subtype='VORBIS'); print(k, round(len(x) / 48000, 2), flush=True)
