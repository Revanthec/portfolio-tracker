# portfolio-tracker

A tiny, dependency-free Python CLI that summarizes a stock portfolio from a
CSV file: position values, weights, and total value. No network calls, no
API keys — you supply the prices.

## Usage

Create a CSV with `ticker,shares,price` columns:

```csv
ticker,shares,price
ONDS,2000,5.15
HIMS,2000,13.50
SOFI,1509,13.06
```

Then run:

```sh
python3 portfolio_tracker.py holdings.csv
```

Output:

```
Ticker      Shares     Price         Value   Weight
HIMS         2,000     13.50     27,000.00    47.4%
SOFI         1,509     13.06     19,707.54    34.6%
ONDS         2,000      5.15     10,300.00    18.1%
TOTAL                              57,007.54   100.0%
```

## Tests

```sh
python3 -m unittest discover tests
```

## License

MIT
