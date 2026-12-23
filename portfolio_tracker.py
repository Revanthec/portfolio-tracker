#!/usr/bin/env python3
"""A tiny, dependency-free portfolio tracker.

Reads a CSV of holdings (ticker,shares,price) and prints position values,
weights, and the total. Prices are supplied by the user — no network calls,
no API keys.
"""
import argparse
import csv
import sys
from dataclasses import dataclass


@dataclass
class Holding:
    ticker: str
    shares: float
    price: float

    @property
    def value(self) -> float:
        return self.shares * self.price


def load_holdings(path: str) -> list[Holding]:
    holdings = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"ticker", "shares", "price"}
        if reader.fieldnames is None or not required.issubset(
            {h.strip().lower() for h in reader.fieldnames}
        ):
            raise ValueError("CSV must have columns: ticker,shares,price")
        for row in reader:
            row = {k.strip().lower(): v for k, v in row.items()}
            ticker = row["ticker"].strip().upper()
            if not ticker:
                continue
            holdings.append(
                Holding(ticker, float(row["shares"]), float(row["price"]))
            )
    if not holdings:
        raise ValueError("No holdings found")
    return holdings


def summarize(holdings: list[Holding]) -> str:
    total = sum(h.value for h in holdings)
    lines = [f"{'Ticker':<8}{'Shares':>10}{'Price':>10}{'Value':>14}{'Weight':>9}"]
    for h in sorted(holdings, key=lambda x: x.value, reverse=True):
        weight = (h.value / total * 100) if total else 0.0
        lines.append(
            f"{h.ticker:<8}{h.shares:>10,.0f}{h.price:>10,.2f}"
            f"{h.value:>14,.2f}{weight:>8.1f}%"
        )
    lines.append(f"{'TOTAL':<8}{'':>10}{'':>10}{total:>14,.2f}{'100.0%':>9}")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="CSV file with ticker,shares,price columns")
    args = parser.parse_args(argv)
    try:
        holdings = load_holdings(args.csv)
    except (OSError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    print(summarize(holdings))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
