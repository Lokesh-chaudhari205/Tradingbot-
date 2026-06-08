# Trading Bot (Binance Futures Testnet)

Small Python app to place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

Setup

- Copy `.env.example` to `.env` and set `BINANCE_API_KEY` and `BINANCE_API_SECRET`.
- Install dependencies:

```bash
pip install -r requirements.txt
```

Run examples

Market order:

```bash
python run_cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Limit order:

```bash
python run_cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
```

Assumptions

- Uses Binance Futures Testnet base URL by default.
- Requires API keys set in environment or `.env`.
- This repo includes sample logs under `logs/` for one MARKET and one LIMIT order.

Files

- bot/client.py: Binance REST wrapper
- bot/orders.py: order logic
- bot/validators.py: CLI input validation
- bot/logging_config.py: logging setup
- run_cli.py: CLI entrypoint
- requirements.txt: dependencies

