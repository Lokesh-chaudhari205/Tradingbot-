"""CLI entry point for placing orders on Binance Futures Testnet"""
import argparse
import logging
from bot.logging_config import setup_logging
from bot.client import BinanceFuturesClient
from bot.validators import validate_side, validate_order_type, validate_quantity, validate_price
from bot.orders import place_order


def main():
    setup_logging()
    logger = logging.getLogger("run_cli")

    parser = argparse.ArgumentParser(description="Place orders on Binance Futures Testnet (USDT-M)")
    parser.add_argument("--symbol", required=True, help="symbol, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="quantity to buy/sell")
    parser.add_argument("--price", required=False, help="price for LIMIT orders")
    parser.add_argument("--api-key", required=False, help="Binance API key (overrides .env)")
    parser.add_argument("--api-secret", required=False, help="Binance API secret (overrides .env)")

    args = parser.parse_args()

    try:
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
    except Exception as e:
        logger.error("Input validation error: %s", e)
        print(f"Input error: {e}")
        return

    client = BinanceFuturesClient(api_key=args.api_key, api_secret=args.api_secret)

    try:
        summary = {
            "symbol": args.symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "price": price,
        }
        print("Order request:", summary)
        res = place_order(client, symbol=args.symbol, side=side, order_type=order_type, quantity=quantity, price=price)
        print("Order response:")
        print(res)
        print("Success")
    except Exception as e:
        logger.exception("Order failed")
        print("Order failed:", e)


if __name__ == "__main__":
    main()
