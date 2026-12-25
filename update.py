"""Rebuilds data/kimchi-premium.csv, chart.svg and README.md from the open file at https://cryptomarkets.cc/kimchi-premium.csv. No key, no dependency."""
import csv
import io
import sys
import urllib.request
from datetime import date
from pathlib import Path

URL = "https://cryptomarkets.cc/kimchi-premium.csv"
HERE = Path(__file__).parent


def read(text: str) -> list:
    rows = [(r["day"], float(r["kimchi_premium_percent"])) for r in csv.DictReader(io.StringIO(text))]
    if len(rows) < 3000 or any(a[0] >= b[0] for a, b in zip(rows, rows[1:])):
        raise SystemExit("not the whole history: nothing written")
    return rows


def stats(rows: list) -> dict:
    values = [v for _, v in rows]
    hi, lo = max(rows, key=lambda r: r[1]), min(rows, key=lambda r: r[1])
    return {"n": len(rows), "avg": sum(values) / len(values), "hi": hi, "lo": lo, "below": sum(v < 0 for v in values) / len(values) * 100}


def signed(v: float) -> str:
    return f"{v:+.2f}%".replace("-", "−")


def chart(rows: list, w: int = 900, h: int = 300) -> str:
    """The whole history as one line: every pixel column shows the furthest value from zero of its days, so no peak is lost."""
    top, bottom, left = 60, -10, 44
    y = lambda v: round((top - v) / (top - bottom) * (h - 40) + 10, 1)
    cols = w - left - 10
    pts = []
    for c in range(cols):
        part = rows[c * len(rows) // cols:(c + 1) * len(rows) // cols]
        if part:
            pts.append(f"{left + c},{y(max(part, key=lambda r: abs(r[1]))[1])}")
    grid = "".join(f'<line x1="{left}" x2="{w - 10}" y1="{y(v)}" y2="{y(v)}" stroke="#8884"/><text x="{left - 6}" y="{y(v) + 4}" text-anchor="end">{v}%</text>' for v in (0, 20, 40, 60))
    first = date.fromisoformat(rows[0][0])
    span = (date.fromisoformat(rows[-1][0]) - first).days
    years = "".join(f'<text x="{left + (date(t, 1, 1) - first).days * cols // span}" y="{h - 8}">{t}</text>' for t in range(first.year + 1, int(rows[-1][0][:4]) + 1))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="sans-serif" font-size="12" fill="#888"><title>Kimchi premium of bitcoin by day, {rows[0][0]} to {rows[-1][0]}</title>{grid}{years}<polyline fill="none" stroke="#e8590c" stroke-width="1.2" points="{" ".join(pts)}"/></svg>\n'


def readme(rows: list) -> str:
    s, last = stats(rows), rows[-1]
    month = stats(rows[-30:])
    years = sorted({d[:4] for d, _ in rows}, reverse=True)
    table = "\n".join(f"| {t} | {signed(x['avg'])} | {signed(x['hi'][1])} ({x['hi'][0]}) | {signed(x['lo'][1])} ({x['lo'][0]}) |" for t in years for x in [stats([r for r in rows if r[0][:4] == t])])
    return f"""# Kimchi premium history: every day since 2017

The kimchi premium (Korea premium) of bitcoin at the daily close: how much more it cost in won on Upbit than in dollars on Binance. {s['n']:,} days, from {rows[0][0]} to {last[0]}, rebuilt every day.

**Latest close:** {signed(last[1])} on {last[0]}. Average of the last 30 days: {signed(month['avg'])}. **Now, with ETH, XRP, SOL, DOGE and USDT:** [cryptomarkets.cc/kimchi-premium](https://cryptomarkets.cc/kimchi-premium)

![Kimchi premium of bitcoin by day](chart.svg)

- Highest: {signed(s['hi'][1])} on {s['hi'][0]}
- Lowest: {signed(s['lo'][1])} on {s['lo'][0]}
- Average of all days: {signed(s['avg'])}
- Below zero (cheaper in Korea) on {s['below']:.0f}% of the days

## By year

| Year | Average | Highest | Lowest |
|---|---|---|---|
{table}

## The data

[`data/kimchi-premium.csv`](data/kimchi-premium.csv): `day` (UTC), `kimchi_premium_percent`.

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/cryptomarkets-cc/kimchi-premium-history/main/data/kimchi-premium.csv", parse_dates=["day"])
```

## How it is calculated

Upbit KRW-BTC, divided by Binance BTCUSDT times won per dollar, minus one. Both daily candles close at 00:00 UTC. One USDT is counted as one dollar. The exchange rate is the European Central Bank's reference rate; on weekends and holidays the last one before. A tracker that uses a live bank rate or another exchange shows a slightly different number.

Free to use with a link to [CryptoMarkets](https://cryptomarkets.cc/kimchi-premium). Also there: [which coins Upbit has not listed yet](https://cryptomarkets.cc/listings/upcoming/upbit), [Upbit listings](https://cryptomarkets.cc/listings/upbit) and [delistings](https://cryptomarkets.cc/delistings/upbit), [free alerts](https://cryptomarkets.cc/alerts/upbit). Not financial advice.
"""


def main() -> None:
    text = Path(sys.argv[1]).read_text() if len(sys.argv) > 1 else urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "kimchi-premium-history (github.com/cryptomarkets-cc)"}), timeout=60).read().decode()
    rows = read(text)
    (HERE / "data").mkdir(exist_ok=True)
    (HERE / "data" / "kimchi-premium.csv").write_text(text)
    (HERE / "chart.svg").write_text(chart(rows))
    (HERE / "README.md").write_text(readme(rows))


if __name__ == "__main__":
    main()
