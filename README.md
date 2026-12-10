# quant-trading-math (core)

The math a trading bot actually needs, as small tested Python functions: **5 levels, 25 formulas, numpy + scipy only.**

A trimmed copy of [51bodila/quant-trading-math](https://github.com/51bodila/quant-trading-math) (MIT). The levels on probability basics, linear algebra, calculus, stochastic calculus and option pricing were removed. What is left is statistics, time series, risk, execution and backtest research, plus the `qtmath-check` command that grades a strategy's returns.

## Install

Install from this local copy (not from GitHub), so the code you run is the code you read:

```bash
pip install -e .            # add ".[dev]" for pytest
```

```python
import qtmath as qm

qm.sharpe_t_stat(0.2, 36)                       # 1.2    monthly Sharpe 0.2 over 3 years is NOT significant
qm.prob_at_least_one_false_win(20)              # 0.64   20 backtests at 5%: 64% chance of a fake winner
qm.half_life(-0.05)                             # 13.5   periods for a mean-reverting gap to halve
qm.kelly_fraction(p=0.55, b=1.0)                # 0.10   bet 10% at even odds with a 55% edge
qm.parametric_var(sigma=0.02, value=1_000_000)  # 32897  one-day 95% VaR on 1M with 2% daily vol
qm.research.expected_max_sharpe(50, 0.5)        # 1.14   the best of 50 random strategies "looks" this good
```

## Check a strategy

Give `qtmath-check` a CSV with one column of returns (or prices with `--prices`):

```bash
qtmath-check returns.csv --periods 365                 # daily crypto returns, one idea tested
qtmath-check nav.csv --prices --periods 8760 --trials 20   # hourly equity curve, best of 20 variants
```

It reports whether the Sharpe is significant, the Probabilistic and Deflated Sharpe, the minimum track record, max drawdown and time under water, VaR and ES, Kelly size, and one verdict: **edge looks real**, **promising but unproven** or **no evidence of edge**. See [the worked example](examples/check_my_strategy.md).

**Crypto trades every day:** pass `--periods 365` for daily data or `8760` for hourly. The default (252) is the stock-market year and misstates every annualised number.

It is a statistical check, not proof. It cannot see look-ahead bias, costs you forgot or a regime change.

## The 5 levels

| Level | What it answers | The 5 formulas | Code |
|:-:|---|---|---|
| **[2 · Statistics](levels/02-statistics/README.md)** | *is it real or is it noise?* | standard error · t-stat of a Sharpe · OLS · correlation and R² · multiple testing | [`level02_statistics.py`](qtmath/level02_statistics.py) |
| **[5 · Time series](levels/05-time-series/README.md)** | *markets have memory, sometimes* | log returns · autocorrelation · ADF · cointegration and half-life · GARCH(1,1) | [`level05_time_series.py`](qtmath/level05_time_series.py) |
| **[8 · Portfolio & risk](levels/08-portfolio-risk/README.md)** | *how much to bet, how much you can lose* | CAPM · Fama-French · Sharpe · Kelly · VaR, ES and drawdown | [`level08_portfolio_risk.py`](qtmath/level08_portfolio_risk.py) |
| **[9 · Microstructure & execution](levels/09-microstructure-and-execution/README.md)** | *where the edge leaks out* | spread and mid · order-book imbalance · square-root impact · VWAP, TWAP, shortfall · Avellaneda-Stoikov | [`level09_microstructure.py`](qtmath/level09_microstructure.py) |
| **[10 · Research & ML](levels/10-research-ml/README.md)** | *the art of not fooling yourself* | backtest biases · walk-forward · deflated Sharpe · precision, recall, F1 · regime HMM | [`level10_research_ml.py`](qtmath/level10_research_ml.py) |

The level numbers are kept from the original so file and module names still match. All 25 formulas are also in [`data/formulas.csv`](data/formulas.csv).

> **Note on 9.5 Avellaneda-Stoikov:** the worked example on the level page uses σ = 2 for the reservation price and σ = 0.02 for the spread. Check your own units before porting it.

## Use it from an AI agent (MCP)

`qtmath-mcp` serves every public function (77 tools) over the Model Context Protocol, so an agent calls a tested function instead of doing the arithmetic itself:

```bash
claude mcp add quant-math -- qtmath-mcp
```

If `qtmath-mcp` is not found, use `python -m qtmath.mcp_server`. The agent instructions are in [`skills/quant-trading-math/SKILL.md`](skills/quant-trading-math/SKILL.md).

## Tests

```bash
pytest -q
```

## License

MIT, see [LICENSE](LICENSE). Original work by [51bodila](https://github.com/51bodila/quant-trading-math). Educational material, **not financial advice**.
