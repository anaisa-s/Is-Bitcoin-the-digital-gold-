"""Reproduce the market comparisons in "Is Bitcoin Digital Gold?" from saved CSVs.

From the project root, run python reports/stress_test.py for the numbers.
Add --charts to rebuild the three PNG files next to this script. No API calls.
"""

from argparse import ArgumentParser
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "outputs"
MONTHS = pd.period_range("2014-11", "2025-04", freq="M")
TICKERS = {"BTC": "BTC", "Gold": "GLD", "SP500": "SPY"}
STRESS = -0.05
WEIGHT = 0.10
WINDOW = 36


def load_returns():
    """Validate the fixed reporting window and reconcile both exports."""
    wide = pd.read_csv(DATA / "analysis.csv", parse_dates=["Date"])
    if wide["Date"].isna().any() or not wide["Date"].dt.is_month_end.all():
        raise ValueError("Expected complete month-end labels in analysis.csv")
    wide = wide.set_index("Date", verify_integrity=True).sort_index()
    wide = wide.loc[MONTHS[0].start_time:MONTHS[-1].end_time]
    if not wide.index.to_period("M").equals(MONTHS):
        raise ValueError("Missing or repeated months in the reporting window")

    closes = wide[[f"Close_{name}" for name in TICKERS]].set_axis(TICKERS.values(), axis=1)
    ret = wide[[f"Close_{name}_Return" for name in TICKERS]].set_axis(TICKERS.values(), axis=1)
    if not (closes.gt(0) & closes.lt(float("inf"))).all().all():
        raise ValueError("Invalid closing price")
    if not (ret.gt(-1) & ret.lt(float("inf"))).all().all():
        raise ValueError("Invalid monthly return")

    # The first stored return uses the previous month's price, outside the export.
    pd.testing.assert_frame_equal(
        closes.pct_change(fill_method=None).iloc[1:], ret.iloc[1:],
        check_exact=False, rtol=0, atol=1e-10,
    )
    long = pd.read_csv(DATA / "returns_long_format.csv", parse_dates=["Date"])
    common = long[long["Date"].dt.to_period("M").isin(MONTHS)]
    other = common.pivot(index="Date", columns="Asset", values="Return")
    other = other.rename(columns=TICKERS).rename_axis(columns=None)
    pd.testing.assert_frame_equal(
        ret, other, check_like=True, check_exact=False, rtol=0, atol=1e-10,
    )
    return ret


def original_metrics(ret):
    """Match the Tableau calculation and the saved multivariate notebook."""
    annual = ret.rolling(12).std(ddof=1).dropna() * (12 ** 0.5) * 100
    print("\nOriginal project | 12-month annualised volatility, full windows (%)")
    print(annual.agg(["min", "max"]).round(2))
    print("Peak dates", annual.idxmax().dt.strftime("%Y-%m").to_dict())
    print("BTC more volatile than GLD in all full windows:", (annual.BTC > annual.GLD).all())

    # Prices in the export give 125 consecutive log changes for the notebook.
    from math import log
    prices = pd.read_csv(DATA / "analysis.csv", parse_dates=["Date"]).set_index("Date")
    prices = prices.loc[ret.index, [f"Close_{key}" for key in TICKERS]]
    prices.columns = ret.columns
    log_returns = (prices / prices.shift(1)).dropna().map(log)
    print("Pearson correlation of log returns (notebook)")
    print(log_returns.corr().round(4))
    print("Spearman correlation of log returns (notebook)")
    print(log_returns.rank().corr().round(4))
    return annual


def calendar_checks(ret):
    """Explicit comparison windows. Slide 5 does not specify exact endpoints."""
    print("\nAdditional analysis | calendar windows, compounded returns (%)")
    for start, end in [("2016-01", "2016-01"), ("2020-02", "2020-03"), ("2022-04", "2022-06")]:
        period = ret.loc[start:end, ["BTC", "SPY", "GLD"]]
        print(start, end, "compounded (%)", (100 * ((1 + period).prod() - 1)).round(2).to_dict())
        print("Sum for comparison only (%)", (100 * period.sum()).round(2).to_dict())


def scenarios(selloffs):
    """Each row starts with fresh 90/10 weights. No fees or compounding."""
    portfolios = (selloffs[["BTC", "GLD"]] * WEIGHT).add(
        selloffs["SPY"] * (1 - WEIGHT), axis=0
    )
    portfolios.columns = ["With BTC", "With GLD"]
    portfolios["Gap (pp)"] = 100 * (portfolios["With BTC"] - portfolios["With GLD"])
    return portfolios


def describe(ret, selloffs, rolling):
    print(f"{len(ret)} months, {ret.size} matched returns, {ret.iloc[1:].size} price checks")
    print("\nPearson correlations\n", ret.corr().round(4))
    print("\nMonthly volatility (%)\n", (100 * ret.std(ddof=1)).round(2))
    down = ret[ret.SPY < 0]
    mild = down[down.SPY > STRESS]
    for name, group in [("All declines", down), ("Milder declines", mild),
                        ("Sell-offs", selloffs)]:
        print(f"\n{name} ({len(group)} months)")
        print(pd.DataFrame({
            "Losses": group.lt(0).sum(),
            "Loss %": 100 * group.lt(0).mean(),
            "Beat SPY": group.gt(group.SPY, axis=0).sum(),
            "Median (%)": 100 * group.median(),
            "Mean (%)": 100 * group.mean(),
        }).round(3))
    print("\nPearson correlations within the selected sell-off months\n",
          selloffs.corr().round(4))
    print(f"\nSPY 10th percentile = {ret.SPY.quantile(0.10):.2%}")
    print("Sensitivity to the loss threshold")
    for threshold in [-0.04, STRESS, -0.06]:
        group = ret[ret.SPY <= threshold]
        print(f"SPY <= {threshold:.0%} | n={len(group)} | "
              f"BTC losses={(group.BTC < 0).sum()} | GLD losses={(group.GLD < 0).sum()} | "
              f"GLD beat SPY={(group.GLD > group.SPY).sum()}")
    best = selloffs.BTC.idxmax()
    print(f"\nBTC mean excluding {best:%b %Y} ({selloffs.BTC[best]:+.2%}) "
          f"= {selloffs.BTC.drop(best).mean():+.2%}")
    print(f"\n{WINDOW}-month Pearson correlations with SPY")
    print(rolling.loc[[rolling.BTC.idxmin(), rolling.BTC.idxmax(), rolling.index[-1]]].round(4))
    print("\nSell-offs by calendar year")
    print(selloffs.groupby(selloffs.index.year).size().to_string())
    outside_2022 = selloffs[selloffs.index.year != 2022]
    print(f"Losses excluding 2022 (n={len(outside_2022)})", outside_2022.lt(0).sum())
    portfolio = scenarios(selloffs)
    print("\nAsset and illustrative portfolio returns (%), BTC minus GLD gap (pp)")
    print(pd.concat([selloffs * 100, portfolio.iloc[:, :2] * 100,
                     portfolio['Gap (pp)']], axis=1).round(3).to_string())
    gap = portfolio["Gap (pp)"]
    print(f"BTC portfolio lagged in {(gap < 0).sum()}/{len(gap)} months. "
          f"Median paired gap = {gap.median():+.3f} pp")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--charts", action="store_true", help="Also rebuild all three figures")
    args = parser.parse_args()
    returns = load_returns()
    vol = original_metrics(returns)
    calendar_checks(returns)
    stress = returns[returns.SPY <= STRESS]
    correlations = returns[["BTC", "GLD"]].rolling(WINDOW).corr(returns.SPY).dropna()
    describe(returns, stress, correlations)
    if args.charts:
        from figures import plot_correlations, plot_selloffs, plot_volatility

        plot_volatility(vol, HERE / "volatility.png")

        plot_selloffs(stress, HERE / "selloffs.png")
        plot_correlations(correlations, HERE / "correlations.png")
