"""Run with python3 server.py. Standard library only."""
import json
import os
from getpass import getpass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
HOST = '127.0.0.1:8765'
MODEL = os.getenv('OPENROUTER_MODEL', 'deepseek/deepseek-v4.1-flash')
FILES = {'/': ('index.html', 'text/html'), '/style.css': ('style.css', 'text/css'),
         '/app.js': ('app.js', 'text/javascript'), '/lab.js': ('lab.js', 'text/javascript')}


def chat(messages, key):
    if not key:
        roles = ', '.join(m['role'] for m in messages)
        return f'Practice receipt · Roles received in order: {roles}. No model was called.'
    request = Request('https://openrouter.ai/api/v1/chat/completions',
                      data=json.dumps({'model': MODEL, 'messages': messages, 'max_tokens': 1024}).encode(),
                      headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'})
    with urlopen(request, timeout=60) as response:
        result = json.load(response)
    reply = result['choices'][0]['message']['content']
    if not isinstance(reply, str) or not reply.strip():
        raise ValueError()
    return reply


class Handler(BaseHTTPRequestHandler):
    def send(self, data, mime='application/json', status=200):
        if mime == 'application/json':
            data = json.dumps(data).encode()
        self.send_response(status)
        self.send_header('Content-Type', mime + '; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Security-Policy', "default-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.headers.get('Host') != HOST:
            return self.send_error(403)
        if self.path == '/mode':
            return self.send({'model': MODEL if self.server.key else 'Practice · offline'})
        if self.path not in FILES:
            return self.send_error(404)
        name, mime = FILES[self.path]
        self.send((ROOT / name).read_bytes(), mime)

    def do_POST(self):
        if (self.path != '/chat' or self.headers.get('Host') != HOST or
                self.headers.get('Origin') != 'http://' + HOST or
                self.headers.get_content_type() != 'application/json'):
            return self.send_error(403)
        try:
            size = int(self.headers.get('Content-Length', 0))
            if not 0 < size <= 64000:
                raise ValueError()
            messages = json.loads(self.rfile.read(size))
            if not isinstance(messages, list) or not messages:
                raise ValueError()
            for m in messages:
                if (not isinstance(m, dict) or set(m) != {'role', 'content'} or
                        m['role'] not in ('system', 'user', 'assistant') or
                        not isinstance(m['content'], str) or not m['content'].strip()):
                    raise ValueError()
            if messages[-1]['role'] != 'user':
                raise ValueError()
        except (ValueError, RecursionError):
            return self.send({'error': 'Check the message roles and content, or start a shorter chat.'}, status=400)
        try:
            reply = chat(messages, self.server.key)
        except HTTPError as e:
            hint = {401: 'Restart with a valid key.', 402: 'Check your class credits.',
                    429: 'Wait a minute and retry.'}.get(e.code, 'Check the model and try again.')
            return self.send({'error': f'OpenRouter {e.code}. {hint}'}, status=502)
        except (OSError, ValueError, KeyError, TypeError, IndexError):
            return self.send({'error': 'No text reply. Check the network or try a shorter question.'}, status=502)
        self.send({'reply': reply})


if __name__ == '__main__':
    with ThreadingHTTPServer(('127.0.0.1', 8765), Handler) as server:
        server.key = getpass('OpenRouter key (Enter for offline practice): ').strip()
        print(f'Open http://{HOST}/ in your browser. Stop with Ctrl+C.')
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
