#!/bin/sh
# Kiểm phim dài: kiem.sh <phim.mp4> [bảng.jpg]: thông số, độ to, khung đen, đứng hình, khoảng lặng, bảng khung mỗi 5 giây
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of csv=p=0 "$1" | tr '\n' ' '; echo
ffmpeg -hide_banner -nostats -i "$1" -vf "scale=320:-1,blackdetect=d=0.2:pix_th=0.05,freezedetect=n=0.0004:d=2.5" -af "silencedetect=n=-45dB:d=1.5,ebur128=peak=true" -f null - 2>&1 | grep -E "black_start|freeze_start|freeze_duration|silence_start|^ +I: |^ +Peak:" | tail -20
[ -n "$2" ] && ffmpeg -v error -y -i "$1" -vf "fps=1/5,scale=240:-1,tile=12x16:padding=2" -frames:v 1 "$2"; exit 0
