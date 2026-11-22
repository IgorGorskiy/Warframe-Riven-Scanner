"""Перенаправление запросов к api.warframe.market на локальный прокси."""
import os

import requests

MARKET_URL = "https://api.warframe.market"


class Proxy:
    proxy_address = "http://127.0.0.1:8765"

    def set_address(new_address):
        Proxy.proxy_address = new_address

    def to_proxy(url: str) -> str:
        """Подменяет адрес маркета на адрес прокси (остальные URL не трогает)."""
        api_base = os.environ.get("WFM_API_BASE", Proxy.proxy_address)
        return url.replace(MARKET_URL, api_base, 1)


class ProxySession(requests.Session):
    print("api_base loaded:", __file__)
    """requests.Session, которая сама шлёт все запросы к маркету через прокси."""

    def request(self, method, url, *args, **kwargs):
        kwargs.setdefault("timeout", 30)
        return super().request(method, Proxy.to_proxy(url), *args, **kwargs)
