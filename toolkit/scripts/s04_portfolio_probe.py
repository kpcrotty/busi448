"""Probe for session 4: read cached returns, estimate inputs, find the GMV.

Run:  python scripts/s04_portfolio_probe.py
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from busi448 import portfolio_stats, gmv_weights, frontier_weights

root = pathlib.Path(__file__).resolve().parents[1]
rets = pd.read_csv(root / "data" / "dummy_three_assets.csv", index_col="month")
means = rets.mean() * 12
cov = rets.cov() * 12
print("Annualized expected returns:\n", means.round(4), "\n")
print("Annualized covariance matrix:\n", cov.round(4), "\n")

w_gmv = gmv_weights(cov.values)
mu, sd = portfolio_stats(w_gmv, means.values, cov.values)
print("GMV weights:", {k: round(float(v), 3) for k, v in zip(rets.columns, w_gmv)})
print(f"GMV expected return {mu:.2%}, standard deviation {sd:.2%}\n")

targets = np.linspace(means.min(), means.max(), 25)
pts = [portfolio_stats(frontier_weights(t, means.values, cov.values), means.values, cov.values) for t in targets]
plt.plot([p[1] for p in pts], [p[0] for p in pts], label="frontier")
plt.scatter(np.sqrt(np.diag(cov)), means, c="k", label="assets")
plt.scatter([sd], [mu], c="r", marker="*", s=120, label="GMV")
plt.xlabel("standard deviation"); plt.ylabel("expected return"); plt.legend()
out = root / "frontier.png"; plt.savefig(out, dpi=120, bbox_inches="tight")
print("Saved", out.name)
