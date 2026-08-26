#!/usr/bin/env python3
"""Tiny loopback-only bridge between the CBos web shell and local apps."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import json
import os
import subprocess
import threading

ROOT = Path('/opt/cbos')
COMMANDS = {
    'terminal': ['xfce4-terminal'],
    'network': ['nm-connection-editor'],
    'update': ['xfce4-terminal', '--hold', '-e', 'cbos-update'],
    'install': ['cbos-install'],
}

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_POST(self):
        origin = self.headers.get('Origin', '')
        if (self.client_address[0] not in ('127.0.0.1', '::1')
                or origin != 'http://127.0.0.1:8765'
                or not self.path.startswith('/api/launch/')):
            self.send_error(403); return
        name = self.path.rsplit('/', 1)[-1]
        command = COMMANDS.get(name)
        if not command:
            self.send_error(404); return
        subprocess.Popen(command, start_new_session=True)
        payload = json.dumps({'ok': True, 'tool': name}).encode()
        self.send_response(200); self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(payload))); self.end_headers(); self.wfile.write(payload)

    def end_headers(self):
        self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('X-Frame-Options', 'DENY')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()

    def log_message(self, fmt, *args):
        pass

def first_run_download():
    marker = Path.home() / '.config/cbos/first-run-complete'
    if marker.exists(): return
    release = Path('/etc/cbos-release').read_text()
    if 'OWNER/REPO' in release: return
    result = subprocess.run(['cbos-update'], check=False)
    if result.returncode == 0:
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.touch()

if __name__ == '__main__':
    threading.Thread(target=first_run_download, daemon=True).start()
    ThreadingHTTPServer(('127.0.0.1', 8765), Handler).serve_forever()
