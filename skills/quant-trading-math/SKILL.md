---
name: quant-trading-math
description: The core math behind trading bots (statistics, time series, risk, execution, backtest research) as tested Python functions. Use when building or checking a trading system: sizing, risk, backtest statistics, execution costs, mean reversion, regime detection.
---

# Quant trading math (core)

Python package `qtmath` (numpy + scipy only), trimmed to the five levels a trading bot uses.

## When you work on a trading system

1. Never do the arithmetic in your head. If the `quant-math` MCP tools are connected, call the tool with the same name as the function. Otherwise import the function from `qtmath` and run it.
2. Pick the level that matches the question:

| Question | Level | Module |
|---|---|---|
| Is the edge real? Sharpe t-stat, regression, multiple testing | 2 statistics | `qtmath.level02_statistics` |
| Autocorrelation, stationarity, cointegration, half-life, GARCH | 5 time series | `qtmath.level05_time_series` |
| Sharpe, Kelly, VaR, ES, drawdown, beta | 8 portfolio and risk | `qtmath.level08_portfolio_risk` |
| Spread, book imbalance, impact, VWAP/TWAP, Avellaneda-Stoikov | 9 microstructure and execution | `qtmath.level09_microstructure` |
| Backtest biases, walk-forward, deflated Sharpe, precision/recall, regime HMM | 10 research and ML | `qtmath.level10_research_ml` |
| One verdict on a return series | check | `qtmath.check.check_strategy` |

3. Read the level page in `levels/NN-*/README.md` for the meaning, where it makes money and the worked numbers.
4. Report every number with the function that produced it.

## Rules

- Crypto trades every day: pass `periods_per_year=365` (daily) or `8760` (hourly), not the stock-market default of 252.
- Educational, not financial advice. Paper-trade before anything is live.
- If a number looks wrong, say so and show the working.
