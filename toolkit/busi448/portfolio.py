"""Portfolio math at course level: expected return, risk, GMV, frontier.

All optimizers use scipy.optimize (SLSQP), which is available in every
assistant sandbox; no cvxopt.
"""
import numpy as np
from scipy.optimize import minimize


def portfolio_stats(weights, means, cov):
    """Return (expected return, standard deviation) of a portfolio."""
    w = np.asarray(weights, float)
    mu = float(w @ np.asarray(means, float))
    sd = float(np.sqrt(w @ np.asarray(cov, float) @ w))
    return mu, sd


def gmv_weights(cov, allow_shorts=True):
    """Global minimum variance portfolio (fully invested)."""
    n = len(cov)
    cov = np.asarray(cov, float)
    cons = [{"type": "eq", "fun": lambda w: w.sum() - 1.0}]
    bounds = None if allow_shorts else [(0.0, 1.0)] * n
    res = minimize(lambda w: w @ cov @ w, np.ones(n) / n,
                   method="SLSQP", bounds=bounds, constraints=cons)
    return res.x


def frontier_weights(target, means, cov, allow_shorts=True):
    """Minimum-variance portfolio with expected return equal to `target`."""
    n = len(cov)
    means = np.asarray(means, float); cov = np.asarray(cov, float)
    cons = [{"type": "eq", "fun": lambda w: w.sum() - 1.0},
            {"type": "eq", "fun": lambda w: w @ means - target}]
    bounds = None if allow_shorts else [(0.0, 1.0)] * n
    res = minimize(lambda w: w @ cov @ w, np.ones(n) / n,
                   method="SLSQP", bounds=bounds, constraints=cons)
    return res.x
