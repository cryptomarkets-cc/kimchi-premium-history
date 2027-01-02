# Kimchi premium history: every day since 2017

The kimchi premium (Korea premium) of bitcoin at the daily close: how much more it cost in won on Upbit than in dollars on Binance. 3,386 days, from 2017-09-25 to 2027-01-01, rebuilt every day.

**Latest close:** +2.32% on 2027-01-01. Average of the last 30 days: +1.81%. **Now, with ETH, XRP, SOL, DOGE and USDT:** [cryptomarkets.cc/kimchi-premium](https://cryptomarkets.cc/kimchi-premium)

![Kimchi premium of bitcoin by day](chart.svg)

- Highest: +58.63% on 2018-01-08
- Lowest: −6.25% on 2021-02-03
- Average of all days: +1.89%
- Below zero (cheaper in Korea) on 26% of the days

## By year

| Year | Average | Highest | Lowest |
|---|---|---|---|
| 2027 | +2.32% | +2.32% (2027-01-01) | +2.32% (2027-01-01) |
| 2026 | +0.27% | +4.72% (2026-12-04) | −3.33% (2026-06-01) |
| 2025 | +1.74% | +8.73% (2025-02-02) | −2.38% (2025-07-17) |
| 2024 | +2.59% | +11.63% (2024-03-19) | −1.96% (2024-12-07) |
| 2023 | +1.60% | +6.41% (2023-12-15) | −1.19% (2023-10-23) |
| 2022 | +1.51% | +8.70% (2022-05-11) | −2.15% (2022-03-27) |
| 2021 | +3.99% | +21.52% (2021-05-19) | −6.25% (2021-02-03) |
| 2020 | −0.49% | +9.61% (2020-03-12) | −4.97% (2020-01-30) |
| 2019 | +0.23% | +8.39% (2019-06-30) | −3.49% (2019-02-18) |
| 2018 | +3.99% | +58.63% (2018-01-08) | −4.61% (2018-02-03) |
| 2017 | +7.70% | +43.32% (2017-12-23) | −4.17% (2017-09-28) |

## The data

[`data/kimchi-premium.csv`](data/kimchi-premium.csv): `day` (UTC), `kimchi_premium_percent`.

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/cryptomarkets-cc/kimchi-premium-history/main/data/kimchi-premium.csv", parse_dates=["day"])
```

## How it is calculated

Upbit KRW-BTC, divided by Binance BTCUSDT times won per dollar, minus one. Both daily candles close at 00:00 UTC. One USDT is counted as one dollar. The exchange rate is the European Central Bank's reference rate; on weekends and holidays the last one before. A tracker that uses a live bank rate or another exchange shows a slightly different number.

Free to use with a link to [CryptoMarkets](https://cryptomarkets.cc/kimchi-premium). Also there: [which coins Upbit has not listed yet](https://cryptomarkets.cc/listings/upcoming/upbit), [Upbit listings](https://cryptomarkets.cc/listings/upbit) and [delistings](https://cryptomarkets.cc/delistings/upbit), [free alerts](https://cryptomarkets.cc/alerts/upbit). Not financial advice.
