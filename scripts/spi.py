"""Standardized Precipitation Index (SPI) from monthly rainfall.

Usage: python spi.py rainfall.csv --scale 3 --out spi3.csv
Input CSV columns: date (YYYY-MM-DD), rain_mm. Use 30+ years for stable results.
This is a standalone tool; the dashboard does not use it yet.
"""
import argparse

import numpy as np
import pandas as pd
from scipy.stats import gamma, norm


def spi(monthly: pd.Series, scale: int = 3) -> pd.Series:
    """Fit a gamma distribution per calendar month (zero-inflated) and convert to z-scores."""
    total = monthly.rolling(scale, min_periods=scale).sum()
    out = pd.Series(np.nan, index=total.index)
    for month in range(1, 13):
        x = total[total.index.month == month].dropna()
        wet = x[x > 0]
        if len(wet) < 10:
            continue  # too few wet values to fit (common in arid months)
        a, _, b = gamma.fit(wet, floc=0)
        p0 = 1 - len(wet) / len(x)
        p = p0 + (1 - p0) * gamma.cdf(x, a, scale=b)
        # zeros get the midpoint of the zero mass
        p = np.where(x.values == 0, p0 / 2, p)
        out.loc[x.index] = norm.ppf(np.clip(p, 1e-4, 1 - 1e-4))
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--scale", type=int, default=3)
    ap.add_argument("--out", default="spi.csv")
    args = ap.parse_args()
    df = pd.read_csv(args.csv, parse_dates=["date"]).set_index("date")
    rain = df["rain_mm"].resample("MS").sum(min_count=1)
    spi(rain, args.scale).rename(f"spi_{args.scale}").to_csv(args.out)
    print("Saved", args.out)
