# Build a Crypto Portfolio Tracker in Python 📊

Track your crypto portfolio value in real-time using the CoinGecko API. Displays prices, 24h changes, and total portfolio value. No API key needed.

## Quick Start

```bash
git clone https://github.com/spinov001-art/build-crypto-tracker.git
cd build-crypto-tracker
pip install requests
python tracker.py
```

## Output

```
=== CRYPTO PORTFOLIO TRACKER ===

Coin         Price         24h       Holdings    Value
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Bitcoin      $67,234      +2.1%     0.5 BTC     $33,617.00
Ethereum     $3,456       -0.5%     3.0 ETH     $10,368.00
Solana       $142         +5.3%     20.0 SOL    $2,840.00

TOTAL PORTFOLIO VALUE: $46,825.00
24h Change: +$892.40 (+1.9%)
```

## Configure Your Portfolio

Edit `portfolio` in `tracker.py`:

```python
portfolio = {
    "bitcoin": 0.5,      # 0.5 BTC
    "ethereum": 3.0,     # 3 ETH
    "solana": 20.0,      # 20 SOL
}
```

## Features

- Real-time prices from CoinGecko (10,000+ coins)
- 24h price change with color indicators
- Total portfolio value calculation
- Support for any CoinGecko-listed cryptocurrency
- CSV export of portfolio history

## APIs Used

- [CoinGecko API](https://www.coingecko.com/en/api) — free, no key needed
- Python client: [coingecko-python](https://github.com/spinov001-art/coingecko-python)

## Related Projects

- [build-morning-dashboard](https://github.com/spinov001-art/build-morning-dashboard) — Multi-API dashboard
- [exchangerate-python](https://github.com/spinov001-art/exchangerate-python) — Currency conversion
- [awesome-python-api-clients](https://github.com/spinov001-art/awesome-python-api-clients) — 40+ API clients

## License

MIT


---

## Need a Custom Tool Built?

I build **production-ready scrapers, APIs, and data tools** — 78+ deployed on Apify, 270+ open-source repos.

📧 **[spinov001@gmail.com](mailto:spinov001@gmail.com)** — **$250 flat rate, 48h delivery.** Describe your project, get a free estimate in 2 hours.

🔧 **[Browse 78+ ready-made tools on Apify →](https://apify.com/knotless_cadence)**

