#!/bin/zsh
# 건축 AI 전환 발표덱 · 내부용 01-03 AI 관련 국비사업 로컬 발표 서버(구간 요청 지원 서버_구간요청.py): 이 파일을 더블클릭해서 덱을 엶 → 공식 영상(YouTube 임베드)이 장 진입 때 자동 재생(무음·반복)
# (덱 HTML을 파일로 바로 열면 YouTube가 임베드 재생을 막음 → 썸네일 + 안내만 표시 · 로컬 발췌 클립 mp4는 파일로 열어도 자동 재생)
cd "$(dirname "$0")"
PORT=8043
F=$(python3 -c 'import urllib.parse;print(urllib.parse.quote("01-03_발표덱_건축AI전환_AI관련_국비사업_261222.html"))')
(sleep 1; open "http://127.0.0.1:$PORT/$F") &
echo "발표 서버: http://127.0.0.1:$PORT/  (끝내려면 이 창에서 Ctrl+C)"
python3 서버_구간요청.py $PORT "$(pwd)"
