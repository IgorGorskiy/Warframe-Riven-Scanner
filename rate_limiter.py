# ---------------------------------------------------------------------------
# RateLimiter
# ---------------------------------------------------------------------------

import time
#import requests
from curl_cffi import requests
#import winsound
from log_printer import LogPrinter, Log
from api_base import Proxy

HEADERS = {"User-Agent": "curl/8.5.0"}

def play_sound():
    try:
        #winsound.Beep(600, 300)
        print("sound")
    except Exception:
        pass

class RateLimiter:
    """Ограничитель частоты запросов: выдерживает минимальный интервал между вызовами."""

    def __init__(self, interval_sec: float, proxy = False) -> None:
        self.proxy = proxy
        self.cooldown = interval_sec
        self.last_call: float = 0.0
        self.running = True

    def wait(self) -> None:
        while time.time() - self.last_call < self.cooldown and self.running:
            time.sleep(0.1)

    def set_interval(self, interval_sec: float) -> None:
        self.cooldown = interval_sec

    def get_response(
        self,
        url: str,
        cooldown: float,
        headers: dict = HEADERS,
        timeout: int = 10,
    ) -> requests.Response:
        start_time = time.perf_counter()
        self.cooldown = cooldown
        self.wait()
        #r = requests.get(url, headers=headers, timeout=timeout)
        headers["User-Agent"] = "curl/8.5.0"
        if self.proxy:
            r = requests.get(Proxy.to_proxy(url), headers=headers, timeout=timeout)
        else:
            r = requests.get(url, headers=headers, timeout=timeout)
        Log.log_write(f"[REQUESTER]: {url}")
        self.last_call = time.time()
        if r.status_code != 200:
            play_sound()
            play_sound()
            print("HTTP error: ", r.status_code, r.text[:400])
            self.set_interval(15)
            self.last_call = time.time()
            self.wait()
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        Log.log_write(f"Реквест выполнился за {execution_time:.4f} секунд")
        return r