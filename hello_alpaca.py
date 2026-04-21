import os
from alpaca.trading.client import TradingClient
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ALPACA_API_KEY")
SECRET_KEY = os.getenv("ALPACA_SECRET_KEY")

if not API_KEY or not SECRET_KEY:
    raise SystemExit(
        "Missing API keys. Copy .env.example to .env and fill in your "
        "Alpaca paper trading keys from https://app.alpaca.markets/paper/dashboard/overview"
    )

client = TradingClient(API_KEY, SECRET_KEY, paper=True)
account = client.get_account()

print("Hello, Alpaca! Paper trading connection is working.")
print(f"  Account status:  {account.status}")
print(f"  Cash:            ${account.cash}")
print(f"  Buying power:    ${account.buying_power}")
print(f"  Portfolio value: ${account.portfolio_value}")
