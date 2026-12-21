"""Generate the README charts using the validated returns in stress_test.py."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

INK = "#172D40"
MUTED = "#496173"
LINE = "#DAE3EB"
BLUE = "#185BC0"
OCHRE = "#985600"


def header(fig, title, caption):
    fig.text(.032, 1 - .30 / fig.get_figheight(), title, color=INK,
             fontsize=18.5, fontweight="bold", va="center")
    fig.text(.032, 1 - .68 / fig.get_figheight(), caption,
             color=MUTED, fontsize=11.8, va="center")


def pct(number):
    return f"{number:+.2%}".replace("-", "−")


def plot_selloffs(stress, path):
    """Two marks per row compare asset returns on one scale. SPY is the filter."""
    fig = plt.figure(figsize=(10.8, 6.4), facecolor="white")
    header(fig, "Bitcoin gained in just one of 12 sell-offs",
           "Monthly returns when the S&P 500 ETF (SPY) lost at least 5%  ·  Nov 2014 – Apr 2025")
    ax = fig.add_axes([.032, .046, .936, .805])
    n = len(stress)
    ax.set(xlim=(0, 100), ylim=(-.6, n + .84))
    ax.set_axis_off()

    def label(x, y, text, color=INK, bold=False, align="right", size=11.2):
        ax.text(x, y, text, ha=align, va="center", color=color, fontsize=size,
                weight="bold" if bold else "normal")

    def position(p):
        return 24 + (p + .40) * 50

    top = n + .12
    label(.2, top, "Month", align="left", bold=True)
    label(19.2, top, "SPY", bold=True)
    for x, name, color, marker in [(87.4, "Bitcoin", BLUE, "o"), (99.5, "Gold", OCHRE, "D")]:
        label(x, top, name, color, True)
        ax.scatter(x - (7.2 if name == "Bitcoin" else 5.2), top,
                   s=55, marker=marker, color=color)
    for tick in [-40, -20, 0, 20, 40, 60]:
        x = position(tick / 100)
        t = f"{tick:+d}%".replace("-", "−") if tick else "0%"
        label(x, top, t, MUTED, align="center", size=10.4)
        ax.vlines(x, -.50, n - .5, colors=LINE if tick else "#8A9DAF",
                  lw=.65 if tick else 1.15, zorder=1)
    ax.hlines([-.5, n - .50], 0, 100, colors="#B3C4D2", lw=.9)
    for i, (date, row) in enumerate(stress.iterrows()):
        y = n - 1 - i
        highlight = date in [stress.BTC.idxmax(), stress.BTC.idxmin()]
        if highlight:
            ax.axhspan(y - .48, y + .48, facecolor="#EDF4FF", ec="none", zorder=0)
        elif i % 2:
            ax.axhspan(y - .48, y + .48, facecolor="#F6F8FA", ec="none", zorder=0)
        label(.2, y, date.strftime("%b %Y"), align="left", bold=highlight)
        label(19.2, y, pct(row.SPY), MUTED)
        label(87.4, y, pct(row.BTC), BLUE, highlight)
        label(99.5, y, pct(row.GLD), OCHRE)
        b, g = position(row.BTC), position(row.GLD)
        ax.plot([b, g], [y, y], color="#AABCCC", lw=1.7, zorder=2)
        # Separate the markers vertically when their values almost coincide.
        offset = .18 if abs(b - g) < 1.4 else 0
        ax.scatter(b, y + offset, s=78, marker="o", color=BLUE,
                   edgecolors="white", lw=.7, zorder=4)
        ax.scatter(g, y - offset, s=58, marker="D", color=OCHRE,
                   edgecolors="white", lw=.7, zorder=4)
    fig.savefig(path, dpi=200)
    plt.close(fig)


def plot_correlations(rolling, path):
    """Use trailing windows only. The first point needs 36 monthly observations."""
    fig = plt.figure(figsize=(10.8, 4.65), facecolor="white")
    header(fig, "Bitcoin’s correlation with US stocks peaked in 2023",
           "36-month rolling correlation of monthly returns with SPY  ·  Oct 2017 – Apr 2025")
    ax = fig.add_axes([.087, .13, .725, .64])
    ax.set_xlim(rolling.index[0], rolling.index[-1])
    ax.set_ylim(-.31, .75)
    ax.set_yticks([-.2, 0, .2, .4, .6])
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.tick_params(which="both", length=0, labelcolor=MUTED, labelsize=10.7, pad=10)
    ax.spines[:].set_visible(False)
    ax.grid(axis="y", color=LINE, linewidth=.75)
    ax.axhline(0, color="#8A9DAF", linewidth=1.1)
    for column, name, color, style in [
        ("BTC", "Bitcoin", BLUE, "solid"), ("GLD", "Gold", OCHRE, (0, (5, 2))),
    ]:
        series = rolling[column]
        ax.plot(series.index, series, color=color, lw=2.4, ls=style)
        x, y = series.index[-1], series.iloc[-1]
        ax.scatter(x, y, color=color, s=45, zorder=5, clip_on=False)
        ax.annotate(f"{name}  {y:.2f}", (x, y), (10, 0), textcoords="offset points",
                    fontsize=11.8, va="center", fontweight="bold", color=color)
    for date, delta in [(rolling.BTC.idxmin(), 60), (rolling.BTC.idxmax(), 16)]:
        value = rolling.BTC.at[date]
        ax.scatter(date, value, s=58, color=BLUE, edgecolors="white", lw=1, zorder=6)
        ax.annotate(f"{date:%b %Y}   {value:.2f}".replace("-", "−"), (date, value),
                    (0, delta), textcoords="offset points", color=BLUE, ha="center",
                    va="center", fontsize=10.2, weight="bold",
                    arrowprops=dict(arrowstyle="-", color=BLUE, lw=.8, shrinkB=4) if delta > 20 else None,
                    bbox=dict(fc="white", ec="none", pad=1.8))
    fig.savefig(path, dpi=200)
    plt.close(fig)

def plot_volatility(vol, path):
    """Annualised sample volatility of monthly simple returns, in percent."""
    from matplotlib.ticker import PercentFormatter

    fig = plt.figure(figsize=(10.8, 4.95), facecolor="white")
    header(fig, "Bitcoin was more volatile than gold in every 12-month window",
           "Annualised volatility of monthly returns  ·  October 2015 – April 2025  ·  Full windows only")
    ax = fig.add_axes([.094, .145, .87, .565])
    ax.set_xlim(vol.index[0], vol.index[-1])
    ax.set_ylim(0, 142)
    ax.set_yticks(range(0, 141, 20))
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.tick_params(which="both", length=0, labelcolor=MUTED, labelsize=10.4, pad=9)
    ax.spines[:].set_visible(False)
    ax.grid(axis="y", color=LINE, linewidth=.75)
    for col, label, colour, pattern in [
        ("BTC", "Bitcoin", BLUE, "solid"),
        ("GLD", "Gold", OCHRE, (0, (5, 2))),
        ("SPY", "S&P 500", "#277268", (0, (1.25, 1.65))),
    ]:
        s = vol[col]
        ax.plot(s.index, s, lw=2.3, label=label, color=colour, ls=pattern)
    ax.legend(loc="lower left", bbox_to_anchor=(-.012, 1.045),
              ncol=3, borderaxespad=0, frameon=False, handlelength=2.6,
              columnspacing=2, labelcolor=INK, fontsize=11)
    for k, point, offset, c in [
        ("BTC", vol.BTC.idxmax(), (10, 4), BLUE),
        ("GLD", vol.GLD.idxmax(), (0, 16), OCHRE),
        ("SPY", vol.SPY.idxmax(), (0, 15), "#277268"),
    ]:
        value = vol.at[point, k]
        ax.scatter(point, value, s=56, c=c, edgecolors="white", lw=.9, zorder=5)
        ax.annotate(f"{value:.2f}%", (point, value), offset, textcoords="offset points",
                    va="center", ha="left" if offset[0] else "center", color=c, weight="bold",
                    fontsize=10.7, bbox=dict(facecolor="white", edgecolor="none", pad=1.6))
    fig.savefig(path, dpi=180)
    plt.close(fig)
