#!/usr/bin/env python3
"""Локальный прокси к api.warframe.market.

Запускается от пользователя wfm (трафик которого идёт мимо VPN):
    sudo -u wfm ~/wfm-project/.venv/bin/python ~/wfm-project/proxy.py

Слушает только 127.0.0.1, ходит только на api.warframe.market (пути /v1/ и /v2/).
Пробрасывает метод, тело и нужные заголовки (в т.ч. Authorization) туда и обратно.
"""
import json
import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import requests
import urllib3.util.connection as urllib3_cn

# только IPv4: по IPv6 трафик уходит мимо правил маршрутизации для wfm
urllib3_cn.allowed_gai_family = lambda: socket.AF_INET

HOST, PORT = "127.0.0.1", 8765
#UPSTREAM = "https://api.warframe.market"
UPSTREAM = "https://warframe.market"
ALLOWED_PREFIXES = ("/v1/", "/v2/")
TIMEOUT = 20

# заголовки клиента, которые пересылаем на маркет
FORWARD_REQ_HEADERS = {"authorization", "content-type", "accept", "platform", "language", "crossplay"}
# заголовки ответа, которые НЕ пересылаем клиенту (requests уже распаковал тело)
SKIP_RESP_HEADERS = {
    "content-encoding", "content-length", "transfer-encoding",
    "connection", "keep-alive", "set-cookie",
}
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64; rv:130.0) Gecko/20100101 Firefox/130.0"

session = requests.Session()
session.headers.update({"User-Agent": USER_AGENT})


class Proxy(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def _send_error_json(self, status: int, message: str) -> None:
        body = json.dumps({"proxy_error": message}).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _handle(self) -> None:
        #if not self.path.startswith(ALLOWED_PREFIXES):
        #    self._send_error_json(403, "path not allowed")
        #    return

        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else None
        headers = {k: v for k, v in self.headers.items() if k.lower() in FORWARD_REQ_HEADERS}
        if self.path.endswith("/auth/signin"):
            session.cookies.clear()

        try:
            r = session.request(
                self.command,
                UPSTREAM + self.path,
                headers=headers,
                data=body,
                timeout=TIMEOUT,
                allow_redirects=False,
            )
        except requests.RequestException as e:
            self._send_error_json(502, f"{type(e).__name__}: {e}")
            return
        has_auth = any(k.lower() == "authorization" for k in headers)
        print(f"[proxy] {self.command} {self.path} -> {r.status_code} (auth: {'yes' if has_auth else 'NO'})")

        content = r.content
        self.send_response(r.status_code)
        for k, v in r.headers.items():
            if k.lower() not in SKIP_RESP_HEADERS:
                self.send_header(k, v)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = _handle

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Proxy)
    server.daemon_threads = True
    print(f"Proxy: http://{HOST}:{PORT} -> {UPSTREAM}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass