"""Order placement logic and helpers"""
import logging
from .client import BinanceFuturesClient

logger = logging.getLogger(__name__)


def place_order(client: BinanceFuturesClient, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    logger.info("Placing order %s %s %s qty=%s price=%s", side, order_type, symbol, quantity, price)
    resp = client.place_order(symbol=symbol, side=side, order_type=order_type, quantity=quantity, price=price)
    # normalize response
    out = {
        "orderId": resp.get("orderId"),
        "status": resp.get("status"),
        "executedQty": resp.get("executedQty"),
        "avgPrice": resp.get("avgPrice") or resp.get("avgPrice", None),
        "raw": resp,
    }
    logger.info("Order result %s", out)
    return out
