# Is Bitcoin Digital Gold?

Bitcoin and gold are both scarce. I wanted to see how far that comparison went. **When stocks fell, did Bitcoin hold its value as well as gold?**

[Tableau workbook](visualization/Tableau.twbx) · [Notebooks](notebooks/) · [Project Pipeline](#project-pipeline) · [Additional Analysis](#additional-analysis)

## Executive Summary

**Bitcoin behaved more like a risk asset than a safe haven for US stocks.** Bitcoin lost more than gold and the S&P 500 in all three shocks I studied. For the COVID-19 crash, my original estimates were **−33% for Bitcoin, −20% for the S&P 500 and −1% for gold** ([event table](#how-did-bitcoin-react-to-market-shocks)).

Bitcoin’s returns had a Spearman rank correlation of **0.36 with the S&P 500** and **0.10 with gold**. Even Bitcoin’s lowest annualised volatility over a 12-month window (**40.91%**) was almost twice gold’s highest (**20.62%**).

## What Makes an Asset a Safe Haven?

For a stock investor, a safe haven should have zero or negative correlation with stocks during a crash. A low correlation in normal times can hide losses during a crisis. That distinction, explored by [Baur and Lucey (2010)](https://doi.org/10.1111/j.1540-6288.2010.00244.x), guided how I interpreted the evidence.

I explored six questions, giving the most weight to resilience and correlation.

| What I looked at | What I wanted to know |
|:---|:---|
| **Stability and resilience** | How volatile was Bitcoin, and how much did it lose during market shocks? |
| **Correlation with stocks** | Did Bitcoin move more closely with gold or with US stocks? |
| **Liquidity** | What could trading volume tell me about how easy it was to sell? |
| **Sustained demand** | Did public interest persist beyond short-lived spikes? |
| **Scarcity and durability** | How far does Bitcoin’s supply limit explain its appeal as a store of value? |
| **Trust and reputation** | How did searches about trust and scams evolve, and which themes appeared in the news? |

## Key Findings

I compared monthly US dollar returns from November 2014 to April 2025. I used `BTC-USD` for Bitcoin, SPDR Gold Shares (`GLD`) for gold and the SPDR S&P 500 ETF (`SPY`) for US stocks.

### How did Bitcoin react to market shocks?

Gold gained when the Fed ended its zero interest rate policy. In the other two episodes, it fell alongside stocks but lost considerably less than Bitcoin.

| Market shock (slide 5 estimates) | Bitcoin | S&P 500 | Gold |
|:---|---:|---:|---:|
| End of the Fed’s zero interest rate policy | −12% | −5% | +5% |
| COVID-19 crash | **−33%** | **−20%** | **−1%** |
| Russia–Ukraine war and inflation shock | −70% | −17% | −7% |

These are the rounded figures from slide 5. The event names locate the shocks on the charts. The slide does not give the dates used to calculate each loss. I checked each event against [specific calendar months](#calendar-periods) separately.

<details>
<summary><strong>Where each shock appears in the original charts</strong></summary>

| Shock | Reference in the project |
|:---|:---|
| End of the Fed’s zero interest rate policy | Both charts mark 16 December 2015. |
| COVID-19 crash | The notebook marks 1 March 2020. The Tableau GDP chart shades 1 February to 1 July 2020, covering the fall and part of the recovery. |
| Russia–Ukraine war and inflation shock | The charts mark the invasion on 24 February 2022 and the inflation shock on 1 June 2022. Slide 5 groups them together. |

See the event markers in the [multivariate notebook](notebooks/EDA_multivariate.ipynb) and the *Assets VS GDP* sheet in the [Tableau workbook](visualization/Tableau.twbx).

</details>

### How stable was Bitcoin?

In Tableau, I measured volatility over the previous 12 months and expressed it as an annual rate. Bitcoin’s volatility peaked at **126.25%**, compared with **25.84%** for the S&P 500 and **20.62%** for gold. Each asset reached its peak at a different time.

![Annualised 12-month volatility. Bitcoin peaked at 126.25%, the S&P 500 at 25.84% and gold at 20.62%. The chart uses complete rolling windows.](reports/volatility.png)

### Which asset did Bitcoin move with?

Slide 8 highlighted a moderate positive relationship between Bitcoin and the S&P 500, and a weak relationship between Bitcoin and gold. Both measures in the [multivariate notebook](notebooks/EDA_multivariate.ipynb) support that interpretation.

| Pair | Pearson | Spearman |
|:---|---:|---:|
| Bitcoin and S&P 500 | 0.37 | **0.36** |
| Bitcoin and gold | 0.07 | **0.10** |
| Gold and S&P 500 | 0.05 | 0.07 |

<details>
<summary><strong>How the correlations relate to slide 8</strong></summary>

Pearson measures linear association. Spearman compares the ranks of returns. The summary uses Spearman consistently for both pairs. The table shows correlations calculated from 125 monthly log returns, rounded to two decimal places.

The slide text gives ranges of 0.084–0.10 for Bitcoin and gold and 0.053–0.072 for gold and stocks. The table follows the saved notebook calculations. The [additional analysis](#additional-analysis) uses simple returns, which give slightly different Pearson coefficients.

</details>

### What did trading activity and public interest reveal?

- **Liquidity.** Slide 6 compared about **USD 130 billion** in daily gold trading with **USD 37.4 billion** for Bitcoin. The Bitcoin figure is the 2024 daily average from the notebook. The gold figure is a market estimate from the presentation. Volume alone cannot tell us how costly it would be to sell either asset during a crisis.
- **Demand and trust.** [Google Trends and news analysis](notebooks/google%20trends%20and%20news.ipynb) showed why attention can be difficult to interpret. Searches for both “Bitcoin trust” and “Bitcoin scam” spiked in 2017. A week of news coverage was too short to establish a lasting shift in confidence.
- **Scarcity and durability.** Bitcoin’s supply cap of 21 million helps explain the comparison with gold. The cap limits issuance, while changes in demand can still move prices sharply.

## Conclusion

**Scarcity helps explain the “digital gold” label. Bitcoin offered little protection when stocks fell.** What mattered most was the timing of the losses. Bitcoin fell alongside stocks in all three episodes, while gold either gained or lost much less.

Three events offer limited evidence about future crises. A useful next step would be to compare daily returns across more downturns using the same start and end rules for each event.

## Project Pipeline

1. **Data Collection** — I collected market data from Yahoo Finance, economic indicators from official sources and public interest data from Google Trends and News API.
2. [**Data Cleaning**](notebooks/data%20wrangling.ipynb) — I standardised dates, joined assets on shared trading days and aggregated daily data by month. I calculated returns, merged economic indicators by year and month, checked for missing values and duplicates, and exported wide and long datasets.
3. [**Exploratory Data Analysis (EDA)**](notebooks/EDA_univariate.ipynb) — I examined distributions, cumulative returns, trading volume, volatility and correlations. I compared performance during market shocks and explored news topics and search trends.
4. [**Dashboard Development (Tableau)**](visualization/Tableau.twbx) — I built views of compounded returns by asset and year, returns alongside US GDP and the Chicago Fed National Activity Index (CFNAI), correlations with the S&P 500 and annualised volatility over 12-month windows.

## Tools & Technologies

| Tools | How I used them |
|:---|:---|
| **Python, Jupyter, pandas, NumPy** | Clean and merge time series, calculate returns and compare assets. |
| **yfinance, pytrends, News API** | Collect market data, search interest and news descriptions. |
| **Matplotlib, Seaborn** | Plot distributions, correlations, volatility and market shocks. |
| **TextBlob, Sentence Transformers, BERTopic** | Measure sentiment and group news descriptions by topic. |
| **Tableau** | Build interactive views of returns, risk and economic indicators. |

## Project Structure

```text
├── data/
│   ├── GDP.csv
│   └── US_ECO.csv
├── notebooks/
│   ├── data wrangling.ipynb
│   ├── EDA_univariate.ipynb
│   ├── EDA_multivariate.ipynb
│   └── google trends and news.ipynb
├── outputs/
│   ├── analysis.csv
│   └── returns_long_format.csv
├── visualization/
│   └── Tableau.twbx
├── reports/
│   ├── stress_test.py
│   ├── figures.py
│   ├── volatility.png
│   ├── correlations.png
│   └── selloffs.png
└── README.md
```

## Additional Analysis

This follow-up uses the same [monthly data](outputs/analysis.csv) to test whether the original conclusion holds across more stock market declines.

### Calendar Periods

I compounded returns for the months below to compare each named shock on a common basis. These are my checks on the original estimates. The event markers alone cannot establish the exact measurement windows.

| Shock and period checked | Bitcoin | S&P 500 | Gold |
|:---|---:|---:|---:|
| End of the Fed’s zero rate policy · Jan 2016 | −11.87% | −4.98% | +5.41% |
| COVID-19 crash · Feb–Mar 2020 | −31.14% | −19.42% | −0.86% |
| War and inflation shock · Apr–Jun 2022 | −56.55% | −16.11% | −6.75% |

- **Fed.** January 2016 was the first full month after the December marker. All three returns match the slide after rounding.
- **COVID-19.** Bitcoin fell 7.25% in February and 25.76% in March. Adding the losses gives about 33%. The compounded loss was **31.14%** because the March loss applied to a smaller balance.
- **War and inflation.** The April–June comparison includes the June inflation marker. Bitcoin’s three monthly returns sum to −70.64%, close to the slide estimate. The compounded return over the same months was **−56.55%**.

### Did the size of the stock market decline matter?

I grouped the 41 months when SPY lost value by the size of the decline. Bitcoin’s loss rate rose from **48% to 92%** as stock losses deepened. Gold’s stayed near half.

| Monthly decline in SPY | Bitcoin also fell | Gold also fell |
|:---|---:|---:|
| Less than 5% | 14 of 29 (48%) | 16 of 29 (55%) |
| 5% or more | **11 of 12 (92%)** | **6 of 12 (50%)** |

In those 12 months, the median return was **−7.04% for Bitcoin**, **−7.41% for SPY** and **+0.77% for gold**. Gold outperformed SPY in all 12 months, including the six when gold itself fell.

![Monthly returns in all 12 sell-offs. Bitcoin ranged from a gain of 60.25% in May 2019 to a loss of 37.77% in June 2022. Gold ranged from −2.89% to +9.45%.](reports/selloffs.png)

<details>
<summary><strong>Why use the median, and why draw the line at 5%?</strong></summary>

In May 2019, Bitcoin gained 60.25% while SPY fell 6.38%. Including that one month changed Bitcoin’s mean return for severe declines from −12.94% to −6.84%. The median keeps all 12 months in the comparison and limits the influence of that one gain.

A 5% decline is close to the 10th percentile of SPY returns in this sample (−4.86%). I also checked two nearby thresholds.

| Minimum monthly SPY loss | Months | Bitcoin fell | Gold fell | Gold beat SPY |
|:---|---:|---:|---:|---:|
| 4% | 17 | 15 | 9 | 16 |
| **5%** | **12** | **11** | **6** | **12** |
| 6% | 9 | 8 | 5 | 9 |

Five of the 12 severe declines occurred in 2022. Excluding that year, Bitcoin still fell in six of the seven remaining months and gold fell in two.

</details>

### Volatility and Correlations

For this comparison I used **126 simple monthly returns**. Volatility here measures month-to-month variation over the whole sample. The original Tableau chart annualises volatility over rolling 12-month windows.

| Full sample | Bitcoin | Gold | S&P 500 |
|:---|---:|---:|---:|
| Monthly volatility | 22.0% | 4.1% | 4.4% |
| Pearson correlation with US stocks | 0.36 | 0.05 | 1.00 |
| Pearson correlation with gold | 0.08 | 1.00 | 0.05 |

Bitcoin’s 36-month correlation with SPY rose from −0.02 in May 2019 to 0.61 in January 2023. By April 2025, it stood at 0.53, compared with 0.11 for gold.

![Trailing 36-month correlations with SPY. Bitcoin peaked at 0.61 in January 2023 and ended at 0.53. Gold ended at 0.11.](reports/correlations.png)

In the 12 severe declines, both assets had positive correlations with SPY (0.32 for Bitcoin and 0.41 for gold). Gold softened losses even when it moved with stocks. Neither asset clearly met the strict correlation criterion in this small sample.

### Portfolio Illustration

I compared two hypothetical portfolios, each starting every month with 90% in SPY and the other 10% in Bitcoin or gold. The Bitcoin portfolio trailed the gold portfolio in **11 of the 12 severe declines**, with a median shortfall of **1.17 percentage points**.

In June 2022, the Bitcoin portfolio would have lost 11.20% and the gold portfolio 7.58%. These monthly scenarios exclude taxes and trading costs.

### Reproduce the Results

The two [CSV exports](outputs/) are enough to check the Tableau volatility figures, the notebook correlations and the follow-up calculations. Slide 5’s rounded estimates and the daily trading volumes come from the original project and are separate from these calculations.

From the repository root, run these commands in a fresh Python 3.12 environment.

```bash
python -m pip install pandas==2.2.3 matplotlib==3.10.8
python reports/stress_test.py --charts
```

[`stress_test.py`](reports/stress_test.py) checks the exports and prints the results. The optional `--charts` flag uses [`figures.py`](reports/figures.py) to rebuild all three charts.

<details>
<summary><strong>Data checks and metric definitions</strong></summary>

- **Dates.** Bitcoin trades on weekends. I used the last trading date shared by all three assets each month, then labelled it with the calendar month-end.
- **Coverage.** [`analysis.csv`](outputs/analysis.csv) has 126 monthly rows. [`returns_long_format.csv`](outputs/returns_long_format.csv) has 396 asset-month rows through October 2025. I used the shared period ending in April 2025.
- **Validation.** All 378 returns match across the two exports. I verified 375 against consecutive closing prices. The first three require October 2014 prices, outside the exports.
- **Original analysis.** The Tableau series uses the sample standard deviation of 12 monthly simple returns multiplied by the square root of 12. The notebook derives 125 log returns from 126 consecutive closing prices.
- **Follow-up analysis.** I used the simple returns stored in the exports, including November 2014. I calculated Pearson correlations and sample standard deviations before rounding. I counted a loss when a return was below zero and outperformance when a return exceeded SPY’s in the same month.

</details>

---

**Sources** · [Yahoo Finance](https://finance.yahoo.com/) · [US GDP](https://fred.stlouisfed.org/series/GDP) · [Chicago Fed National Activity Index](https://www.chicagofed.org/research/data/cfnai/current-data) · [World Gold Council](https://www.gold.org/) · [Baur & Lucey (2010)](https://doi.org/10.1111/j.1540-6288.2010.00244.x)

**Anaísa Sena** · Data Analytics Final Project · [GitHub](https://github.com/anaisa-s) · [LinkedIn](https://www.linkedin.com/in/anaisasena/)

*This project is intended for educational and demonstration purposes. You are free to use and adapt it with credit.*
