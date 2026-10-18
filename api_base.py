"""Перенаправление запросов к api.warframe.market на локальный прокси."""
import os

import requests

MARKET_URL = "https://api.warframe.market"
API_BASE = os.environ.get("WFM_API_BASE", "http://127.0.0.1:8765")


def to_proxy(url: str) -> str:
    """Подменяет адрес маркета на адрес прокси (остальные URL не трогает)."""
    return url.replace(MARKET_URL, API_BASE, 1)


class ProxySession(requests.Session):
    print("api_base loaded:", __file__)
    """requests.Session, которая сама шлёт все запросы к маркету через прокси."""

    def request(self, method, url, *args, **kwargs):
        kwargs.setdefault("timeout", 30)
        return super().request(method, to_proxy(url), *args, **kwargs)
