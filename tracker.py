"""Crypto Portfolio Tracker — track holdings using CoinGecko API."""
import requests
import csv
from datetime import datetime

portfolio = {
    "bitcoin": 0.5,
    "ethereum": 3.0,
    "solana": 20.0,
}


def fetch_prices(coins):
    ids = ",".join(coins)
    r = requests.get(
        f"https://api.coingecko.com/api/v3/simple/price?ids={ids}&vs_currencies=usd&include_24hr_change=true&include_24hr_vol=true",
        timeout=15,
    )
    r.raise_for_status()
    return r.json()


def display_portfolio(prices):
    print("\n=== CRYPTO PORTFOLIO TRACKER ===\n")
    print(f"{'Coin':12s} {'Price':>12s} {'24h':>8s} {'Holdings':>12s} {'Value':>12s}")
    print("━" * 60)

    total_value = 0
    total_prev = 0

    for coin, amount in portfolio.items():
        if coin not in prices:
            continue
        price = prices[coin]["usd"]
        change = prices[coin].get("usd_24h_change", 0)
        value = price * amount
        prev_value = value / (1 + change / 100)
        total_value += value
        total_prev += prev_value

        symbol = coin[:3].upper()
        print(f"{coin.title():12s} ${price:>10,.0f} {change:>+6.1f}%  {amount:>6.1f} {symbol:3s}  ${value:>10,.2f}")

    total_change = total_value - total_prev
    total_pct = (total_change / total_prev * 100) if total_prev else 0

    print(f"\nTOTAL PORTFOLIO VALUE: ${total_value:,.2f}")
    print(f"24h Change: ${total_change:+,.2f} ({total_pct:+.1f}%)")
    return total_value


def save_snapshot(total_value):
    with open("portfolio_history.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().isoformat(), total_value])


if __name__ == "__main__":
    prices = fetch_prices(portfolio.keys())
    total = display_portfolio(prices)
    save_snapshot(total)
    print(f"\nSnapshot saved to portfolio_history.csv")
