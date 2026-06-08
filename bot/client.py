"""Binance Futures Testnet client wrapper using REST calls"""
import time
import hmac
import hashlib
import logging
from urllib.parse import urlencode
import requests
import os
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

BASE_URL = os.getenv("BINANCE_TESTNET_BASE", "https://testnet.binancefuture.com")


class BinanceFuturesClient:
    def __init__(self, api_key=None, api_secret=None):
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        if not self.api_key or not self.api_secret:
            logger.warning("API key/secret not provided — signed endpoints will fail until set")

    def _sign(self, data: dict) -> str:
        query = urlencode(data)
        signature = hmac.new(self.api_secret.encode(), query.encode(), hashlib.sha256).hexdigest()
        return signature

    def _post(self, path: str, params: dict):
        url = BASE_URL.rstrip("/") + path
        headers = {"X-MBX-APIKEY": self.api_key} if self.api_key else {}
        try:
            logger.info("POST %s %s", url, params)
            resp = requests.post(url, params=params, headers=headers, timeout=10)
            logger.info("Response %s %s", resp.status_code, resp.text)
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException:
            logger.exception("Network/API error during POST %s", url)
            raise

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        """Place an order on Binance Futures Testnet (USDT-M).

        side: BUY or SELL
        order_type: MARKET or LIMIT
        """
        path = "/fapi/v1/order"
        ts = int(time.time() * 1000)
        params = {
            "symbol": symbol,
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "timestamp": ts,
        }
        if order_type.upper() == "LIMIT":
            params.update({"price": price, "timeInForce": "GTC"})

        # sign
        if not self.api_secret:
            raise RuntimeError("API secret not configured for signing requests")
        params["signature"] = self._sign(params)

        return self._post(path, params)
