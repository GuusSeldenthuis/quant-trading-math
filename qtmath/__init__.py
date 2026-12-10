"""qtmath (core): the statistics, risk and execution math a trading bot needs.

Five levels, 25 formulas, each one a small tested function. Only numpy and scipy are needed.

    import qtmath as qm
    qm.kelly_fraction(p=0.55, b=1.0)        # 0.10
    qm.sharpe_t_stat(0.2, 36)               # 1.2
    qm.half_life(-0.05)                     # 13.5

Every level is also available as a submodule:
statistics, time_series, risk, microstructure, research.
"""

from . import level02_statistics as statistics
from . import level05_time_series as time_series
from . import level08_portfolio_risk as risk
from . import level09_microstructure as microstructure
from . import level10_research_ml as research

# The functions most trading systems reach for first.
from .level02_statistics import sharpe_t_stat, prob_at_least_one_false_win, ols_beta
from .level05_time_series import log_returns, annualize_vol, half_life, garch_forecast
from .level08_portfolio_risk import (
    sharpe_ratio,
    annualize_sharpe,
    kelly_bet_fraction,
    parametric_var,
    parametric_es,
    max_drawdown,
)
from .level09_microstructure import spread_bps, book_imbalance, sqrt_impact, implementation_shortfall

kelly_fraction = kelly_bet_fraction
"""Alias of :func:`kelly_bet_fraction`: f* = (b*p - q) / b."""

__version__ = "1.2.0"
