"""
Simple Data Science (Pure Python)
- Kusoma data ya mfano (CSV ndani ya code)
- Kusafisha data
- Takwimu za msingi (mean, median, min, max)
- Uchambuzi kwa makundi
- Linear regression rahisi (sales vs ad_spend)
"""

from __future__ import annotations

import math
import statistics as stats


RAW_CSV = """month,ad_spend,sales,region
Jan,1200,18000,East
Feb,1000,15000,East
Mar,1300,21000,West
Apr,900,14000,West
May,1100,16500,South
Jun,0,12000,South
Jul,1500,23000,North
Aug,1400,22000,North
Sep,1200,19500,East
Oct,1100,16000,West
Nov,1000,0,South
Dec,1600,25000,North
"""


def parse_csv(raw: str) -> list[dict]:
    lines = [line.strip() for line in raw.strip().splitlines() if line.strip()]
    headers = lines[0].split(",")
    rows = []
    for line in lines[1:]:
        parts = line.split(",")
        row = dict(zip(headers, parts))
        rows.append(row)
    return rows


def to_number(value: str) -> float | None:
    try:
        num = float(value)
    except ValueError:
        return None
    return num


def clean_rows(rows: list[dict]) -> list[dict]:
    cleaned = []
    for r in rows:
        ad = to_number(r["ad_spend"])
        sales = to_number(r["sales"])
        # Tunaacha rekodi ambazo ad_spend au sales hazipo
        if ad is None or sales is None:
            continue
        cleaned.append(
            {
                "month": r["month"],
                "ad_spend": ad,
                "sales": sales,
                "region": r["region"],
            }
        )
    return cleaned


def describe(values: list[float]) -> dict:
    return {
        "count": len(values),
        "min": min(values),
        "max": max(values),
        "mean": stats.mean(values),
        "median": stats.median(values),
    }


def group_by_region(rows: list[dict]) -> dict[str, dict]:
    regions: dict[str, list[float]] = {}
    for r in rows:
        regions.setdefault(r["region"], []).append(r["sales"])
    return {region: describe(vals) for region, vals in regions.items()}


def linear_regression(x: list[float], y: list[float]) -> tuple[float, float]:
    # slope (m) and intercept (b) for y = m*x + b
    n = len(x)
    x_mean = stats.mean(x)
    y_mean = stats.mean(y)
    num = sum((x[i] - x_mean) * (y[i] - y_mean) for i in range(n))
    den = sum((x[i] - x_mean) ** 2 for i in range(n))
    if den == 0:
        return 0.0, y_mean
    m = num / den
    b = y_mean - m * x_mean
    return m, b


def r_squared(x: list[float], y: list[float], m: float, b: float) -> float:
    y_mean = stats.mean(y)
    ss_tot = sum((yi - y_mean) ** 2 for yi in y)
    ss_res = sum((y[i] - (m * x[i] + b)) ** 2 for i in range(len(x)))
    return 1 - (ss_res / ss_tot) if ss_tot != 0 else 0.0


def find_outliers_zscore(values: list[float], threshold: float = 2.0) -> list[float]:
    mean = stats.mean(values)
    stdev = stats.pstdev(values)
    if stdev == 0:
        return []
    outliers = []
    for v in values:
        z = (v - mean) / stdev
        if abs(z) >= threshold:
            outliers.append(v)
    return outliers


def main() -> None:
    rows = parse_csv(RAW_CSV)
    cleaned = clean_rows(rows)

    ad_spend = [r["ad_spend"] for r in cleaned]
    sales = [r["sales"] for r in cleaned]

    print("=== Muhtasari wa Data ===")
    print("Rekodi jumla:", len(cleaned))
    print("Ad spend stats:", describe(ad_spend))
    print("Sales stats:", describe(sales))

    print("\n=== Sales kwa Kanda ===")
    by_region = group_by_region(cleaned)
    for region, info in by_region.items():
        print(region, "=>", info)

    print("\n=== Linear Regression (sales vs ad_spend) ===")
    m, b = linear_regression(ad_spend, sales)
    r2 = r_squared(ad_spend, sales, m, b)
    print(f"Model: sales = {m:.2f}*ad_spend + {b:.2f}")
    print(f"R^2 = {r2:.3f}")

    print("\n=== Outliers (Z-score >= 2.0) ===")
    out_sales = find_outliers_zscore(sales)
    print("Outlier sales:", out_sales)

    # Mfano wa utabiri
    example_spend = 1350
    predicted_sales = m * example_spend + b
    print(f"\nUtabiri: ukitumia ad_spend = {example_spend}, sales ~ {predicted_sales:.0f}")


if __name__ == "__main__":
    main()
