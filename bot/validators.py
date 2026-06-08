"""Input validation utilities"""
from typing import Optional


def validate_side(side: str) -> str:
    if not side:
        raise ValueError("side is required")
    s = side.upper()
    if s not in ("BUY", "SELL"):
        raise ValueError("side must be BUY or SELL")
    return s


def validate_order_type(order_type: str) -> str:
    if not order_type:
        raise ValueError("order type is required")
    t = order_type.upper()
    if t not in ("MARKET", "LIMIT"):
        raise ValueError("order type must be MARKET or LIMIT")
    return t


def validate_quantity(q) -> float:
    try:
        v = float(q)
    except Exception:
        raise ValueError("quantity must be a number")
    if v <= 0:
        raise ValueError("quantity must be positive")
    return v


def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("price is required for LIMIT orders")
        try:
            p = float(price)
        except Exception:
            raise ValueError("price must be a number")
        if p <= 0:
            raise ValueError("price must be positive")
        return p
    return None
