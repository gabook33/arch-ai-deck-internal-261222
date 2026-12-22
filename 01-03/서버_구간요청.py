#!/usr/bin/env python3
# 구간(Range) 요청을 지원하는 간단한 정적 서버 — 아이패드 사파리 동영상 재생·탐색용
# 건축 AI 전환 발표덱 · 내부용 01-03 AI 관련 국비사업 전용: 인수 없이 실행하면 이 파일이 있는 폴더를 8043 포트로 엶
import os, sys, re, urllib.parse
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler

class H(SimpleHTTPRequestHandler):
    extensions_map = dict(SimpleHTTPRequestHandler.extensions_map, **{
        '.mp4': 'video/mp4', '.m4v': 'video/mp4', '.mov': 'video/quicktime',
        '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
        '.woff2': 'font/woff2', '.woff': 'font/woff', '.json': 'application/json',
        '.html': 'text/html; charset=utf-8', '.svg': 'image/svg+xml'})
    def send_head(self):
        rng = self.headers.get('Range')
        path = self.translate_path(self.path)
        if not rng or not os.path.isfile(path):
            return SimpleHTTPRequestHandler.send_head(self)
        m = re.match(r'bytes=(\d*)-(\d*)$', rng.strip())
        if not m:
            return SimpleHTTPRequestHandler.send_head(self)
        size = os.path.getsize(path)
        s, e = m.group(1), m.group(2)
        if s == '':
            n = int(e or 0); start = max(size - n, 0); end = size - 1
        else:
            start = int(s); end = int(e) if e else size - 1
        end = min(end, size - 1)
        if start > end or start >= size:
            self.send_response(416); self.send_header('Content-Range', 'bytes */%d' % size); self.end_headers(); return None
        f = open(path, 'rb'); f.seek(start)
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Range', 'bytes %d-%d/%d' % (start, end, size))
        self.send_header('Content-Length', str(end - start + 1))
        self.end_headers()
        self._range_left = end - start + 1
        return f
    def copyfile(self, src, dst):
        left = getattr(self, '_range_left', None)
        if left is None:
            return SimpleHTTPRequestHandler.copyfile(self, src, dst)
        try:
            while left > 0:
                b = src.read(min(65536, left))
                if not b: break
                dst.write(b); left -= len(b)
        except (BrokenPipeError, ConnectionResetError):
            pass
        self._range_left = None
    def end_headers(self):
        if 'Accept-Ranges' not in getattr(self, '_headers_buffer_str', ''):
            self.send_header('Accept-Ranges', 'bytes')
        SimpleHTTPRequestHandler.end_headers(self)

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8043
    d = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))
    os.chdir(d)
    print('서버 시작: http://127.0.0.1:%d/  (폴더: %s)' % (port, d))
    ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
