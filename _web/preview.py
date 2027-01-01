"""Local preview of published assets with byte ranges for the chapter player."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
from io import BytesIO
import re

allowed={'/'+p.name for p in Path('.').glob('*.html')}
allowed.update('/'+p.as_posix() for p in Path('docs').rglob('*')
               if p.is_file() and p.suffix in {'.mp4','.vtt','.m4a','.txt','.png','.srt'})
allowed.update({'/robots.txt','/sitemap.xml','/','/site.css','/preferences.js','/community.js','/release-tools.js','/boot-menu.jpg','/sunrise.jpg','/overview.vtt'})

class Handler(SimpleHTTPRequestHandler):
    def send_head(self):
        name=urlsplit(self.path).path
        if name not in allowed:
            data=Path('404.html').read_bytes()
            self.send_response(404)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Content-Length',str(len(data)))
            self.end_headers()
            return BytesIO(data)
        match=re.fullmatch(r'bytes=(\d+)-(\d*)',self.headers.get('Range',''))
        if match and name.endswith(('.mp4','.m4a')):
            path=Path(name[1:])
            size=path.stat().st_size
            start=int(match[1])
            end=min(int(match[2] or size-1),size-1)
            if start>end:
                self.send_error(416)
                return
            self.send_response(206)
            self.send_header('Content-Type','audio/mp4' if name.endswith('.m4a') else 'video/mp4')
            self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
            self.send_header('Accept-Ranges','bytes')
            self.send_header('Content-Length',str(end-start+1))
            self.end_headers()
            with path.open('rb') as stream:
                stream.seek(start)
                return BytesIO(stream.read(end-start+1))
        return super().send_head()

    def log_message(self,*args):
        pass

if __name__=='__main__':
    ThreadingHTTPServer(('127.0.0.1',8054),Handler).serve_forever()
