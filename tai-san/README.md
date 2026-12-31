# Kho tài sản "Bi Đến Rồi"

1.013 tài sản cho 200 tập, làm hoàn toàn bằng mã: 845 món hình (three.js) và 168 tiếng (numpy). Không dùng mô hình, ảnh hay âm thanh lấy từ nơi khác; nhân vật là khối tự thiết kế, không phải nhân vật Roblox.

| Nhóm | Mã | Số món | Bảng ảnh |
|---|---|---:|---|
| Nhân vật | NV001–079 | 79 | [xem](bang/NV-1.jpg) |
| Con vật, sinh vật | SV001–024 | 24 | [xem](bang/SV-1.jpg) |
| Bối cảnh | BC001–086 | 86 | [xem](bang/BC-1.jpg) |
| Đồ trong bối cảnh | DO001–199 | 199 | [1](bang/DO-1.jpg) · [2](bang/DO-2.jpg) |
| Đạo cụ riêng | DC001–230 | 230 | [1](bang/DC-1.jpg) · [2](bang/DC-2.jpg) |
| Hiệu ứng hình | HU001–047 | 47 | [xem](bang/HU-1.jpg) |
| Bộ ghép dùng chung (khung thân, biểu cảm, tóc, trang phục, phụ kiện, động tác, vật liệu, trời, đèn, máy quay, chữ) | BK001–180 | 180 | [1](bang/BK-1.jpg) · [2](bang/BK-2.jpg) |
| Âm thanh (49 nền, 47 hiệu ứng, 24 con vật, 16 nhạc, 32 tiếng động) | AT001–168 | 168 | [tệp](am/tep) |

Tên đầy đủ của từng mã: [danh-muc.json](danh-muc.json).

## Kho phim dài: thêm 1.856 món cho 100 phim 16:9

Danh sách và điểm từng món: [danh-muc-dai.json](danh-muc-dai.json), [qa-dai.csv](qa-dai.csv), hoặc trang "Tài sản mới" trong [file Excel](../phim-dai/BI_DEN_ROI_100_PHIM_DAI.xlsx). Tên không trùng với kho cũ.

| Nhóm | Mã | Số món | QA trung bình | Bảng ảnh |
|---|---|---:|---:|---|
| Nhân vật | NV080–311 | 232 | 8,5 | [1](bang/dai-NV-1.jpg) · [2](bang/dai-NV-2.jpg) |
| Con vật, sinh vật | SV025–070 | 46 | 8,3 | [1](bang/dai-SV-1.jpg) |
| Trang phục | TP001–058 | 58 | 8,5 | [1](bang/dai-TP-1.jpg) |
| Đạo cụ | DC232–606 | 375 | 8,3 | [1](bang/dai-DC-1.jpg) · [2](bang/dai-DC-2.jpg) · [3](bang/dai-DC-3.jpg) · [4](bang/dai-DC-4.jpg) |
| Bối cảnh | BC087–355 | 269 | 8,5 | [1](bang/dai-BC-1.jpg) · [2](bang/dai-BC-2.jpg) · [3](bang/dai-BC-3.jpg) |
| Năng lực (skill) | NL001–103 | 103 | 8,2 | [1](bang/dai-NL-1.jpg) |
| Hiệu ứng | HU048–253 | 206 | 8,4 | [1](bang/dai-HU-1.jpg) · [2](bang/dai-HU-2.jpg) |
| Động tác, máy quay, khung chữ | BK181–325 | 145 | 8,2 | [1](bang/dai-BK-1.jpg) · [2](bang/dai-BK-2.jpg) |
| Tiếng | AT169–473 | 305 | 8,0 | [tệp](am/dai) |
| Nhạc | NH001–117 | 117 | 8,0 | [tệp](am/dai) |

AT394–473 (80 tiếng) và NH110–117 (8 bài nhạc tình huống) là phần bổ sung khi làm lô 2.

Điểm hình do Claude chấm bằng mắt trên ảnh mẫu. Điểm tiếng và nhạc là điểm máy, tối đa 8, vì **chưa có người nghe**. Máy đo độ lớn, đỉnh, lặng đầu, cân hai tai, mối nối vòng, độ giống nhau giữa các bản, và cho một mô hình nghe thử xem có nhận ra đúng loại tiếng không.

Mã dựng nằm ở `kho/dai/`. `phim/may-phim.js` đã nối sẵn, nên phim gọi theo tên như kho cũ:

```js
const c=new Canh('Phố giăng kín mạng bún'); c.cam.aspect=16/9;     // bối cảnh mới
const n=c.nv('Bi Nhện, đồ ngủ kẻ ô',-.8,1,.2);                     // nhân vật mới
c.hieu('Sợi bún căng rồi đứt',t/d,{x:.2,z:1.6});                   // hiệu ứng, năng lực, cảnh diễn mới, u từ 0 đến 1
```

Âm thanh: `python3 tai-san/am/cong-cu/dai/lam_dai.py AT184` sinh lại một tiếng, `NH` sinh lại cả 109 bản nhạc. `nghe_dai.py` cho máy nghe lại.

## QA: đạt từ 7/10

Điểm từng món nằm ở [qa.csv](qa.csv) (mở bằng Excel). Món dưới 7 đã được làm lại, nên bảng hiện không còn món nào dưới 7.

- **Hình:** máy kiểm tra dựng không lỗi, không số hỏng, ảnh không trống; sau đó Claude nhìn bảng ảnh và cho điểm. Đây là điểm chấm bằng mắt trên ảnh tĩnh nhỏ, chưa phải điểm khi vào phim.
- **Tiếng:** 5 điểm đo kỹ thuật (độ lớn, đỉnh, khoảng lặng đầu, cân hai tai, mối nối vòng) và 5 điểm do hai mô hình nhận dạng tiếng chấm xem có nghe ra đúng loại không. **Chưa có người nghe.** Nhạc bị giới hạn 8 điểm vì máy không biết giai điệu hay hay dở.

## Dùng trong phim

```sh
cd tai-san/kho && npm install          # three.js và phông chữ
node cong-cu/chup.mjs ra NV001,BC010   # chụp vài món (chạy từ gốc repo)
```

```js
import {doVat} from './kho/kho.js';                    // doVat('Đèn pin')
import {VAI} from './kho/dan-vai.js';                  // VAI['Bi']() -> {g, J}
import {DONGTAC, vaiDien} from './kho/nhan-vat.js';    // 40 động tác, ghép nhân vật mới
import {canhQuay, MAY, CHU} from './kho/canh-quay.js'; // canhQuay('Phòng khách nhà Bi'), 12 kiểu máy, 4 mẫu chữ
import {HU} from './kho/hieu-ung.js';                  // HU['Mưa'].ve(u, S), u từ 0 đến 1
const S = {g: new THREE.Group(), p: null}; scene.add(S.g);  // hiệu ứng vẽ vào S.g; làm S mới cho mỗi khung
```

Tên truyền vào là tên trong danh mục. Nhân vật cao khoảng 1,6 đơn vị, mặt nhìn về +z.

Tiếng là OGG 48 kHz stereo. Tiếng nền và phần lớn nhạc lặp vòng được (`"vong": true` trong [am/do-am.json](am/do-am.json)). Độ lớn đặt sẵn: nền −27, nhạc −18, hiệu ứng và con vật −16, tiếng động chung −15 LUFS; vài tiếng quá ngắn và gắt (bước chân, giấy, đồng xu) nhỏ hơn 2–5 dB để không vỡ.

## Làm lại

```sh
node cong-cu/chup.mjs tai-san/anh-mau DC061     # chụp lại món vừa sửa
python3 tai-san/am/cong-cu/lam-am.py AT062      # sinh lại một tiếng
python3 tai-san/am/cong-cu/nghe-thu.py AT062    # cho máy nghe lại
python3 cong-cu/qa.py --bang                    # chấm lại và dựng bảng ảnh
```

## Nguồn và nhãn AI

Tiếng người trong đám đông, nhân vật lạ và một phần tiếng chó, cười là giọng AI dựng sẵn của VieNeu-TTS (Apache-2.0), đã đổi cao độ và chồng lớp; không nhân bản giọng ai. Khi đăng video cần ghi rõ có dùng âm thanh do AI tạo. three.js: MIT. Phông Baloo 2 và Be Vietnam Pro: SIL OFL.
