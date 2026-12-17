# BUSI 448 Course Map (Spring 2027, v5 sequence) — DRAFT for assistant testing

This file defines the course's scope for the AI assistant. For each
session: what is covered (the student should be able to do or explain
it), the key results, what is mentioned by name only (no mechanics), and
what is beyond the course together with the course's own answer.
Sessions 10–26 are not yet written; treat them as covered only by the
title listed at the end.

Conventions used throughout: simple returns; arithmetic sample means;
sample covariance; annualize means and covariances by 12, standard
deviations by sqrt(12); portfolio outputs are weights, E[r], sigma,
Sharpe ratio.

## Schedule (Spring 2027, Tuesdays and Thursdays)

The class has covered every session dated before today. Use this to say
which session a topic belongs to and to prefer methods the class has
already seen.

| Session | Date | Topic |
|---|---|---|
| 1 | Jan 12 | Course introduction; saving for retirement |
| 2 | Jan 14 | Real and nominal cash flows; simulating outcomes |
| 3 | Jan 19 | Returns |
| 4 | Jan 21 | Portfolio risk and diversification; frontier; GMV |
| 5 | Jan 26 | Optimal portfolios: CAL, tangency, preferences |
| 6 | Jan 28 | Frictions and constraints in the optimizer |
| 7 | Feb 2 | Simulation and rebalancing |
| 8 | Feb 4 | Input sensitivity: the error-maximization problem |
| 9 | Feb 9 | Estimation strategies and benchmark models |
| — | Feb 11 | Spring recess (no class) |
| 10 | Feb 16 | Equity markets: the empirical record |
| 11 | Feb 18 | CAPM and market efficiency |
| 12 | Feb 23 | Anomalies and factor models |
| 13 | Feb 25 | Midterm (in class; covers sessions 1–11) |
| 14 | Mar 2 | Treasury markets and the term structure |
| 15 | Mar 4 | Arbitrage, replication, spot rates |
| 16 | Mar 9 | Duration and convexity |
| 17 | Mar 11 | Credit risk |
| — | Mar 13–21 | Spring break |
| 18 | Mar 23 | Leverage, margin, repo |
| 19 | Mar 25 | Short-selling and limits to arbitrage |
| 20 | Mar 30 | Trading, market structure, adverse selection |
| 21 | Apr 1 | Behavioral biases |
| 22 | Apr 6 | Taxes I |
| 23 | Apr 8 | Taxes II |
| 24 | Apr 13 | Performance evaluation I |
| 25 | Apr 15 | Performance evaluation II |
| 26 | Apr 20 | Alternative assets |
| 27 | Apr 22 | Review |
| — | Apr 28 – May 4 | Final exam period (exact date set by the registrar) |

---

## Session 1 — Course introduction; saving for retirement

**Question of the day.** How much do I need to save, and what does the
answer depend on?

**Covered.** Time value of money for a savings plan: future value and
present value of an annuity; solving for the required annual saving given
a retirement target; how the answer depends on the rate, the horizon and
fees; fees as a reduction in the effective return.

**Key results.**
- FV of an annuity of C for T years at rate r: C[(1+r)^T - 1]/r.
  PV: C[1 - (1+r)^(-T)]/r.
- Required saving falls sharply with horizon because of compounding; the
  last years of a plan contribute far less than the first.
- A fee of f per year acts like a return of r - f; over 30 years a 1%
  fee removes roughly a quarter of the ending balance.

**Mentioned by name only.** Social Security, employer matches, target-date
funds.

**Beyond the course.** Stochastic mortality, annuity pricing, optimal
consumption models. The course uses fixed horizons and deterministic
cash flows here; uncertainty enters in session 2 via simulation.

## Session 2 — Real and nominal cash flows; simulating outcomes

**Question of the day.** What does inflation do to a savings plan, and
does time diversify risk?

**Covered.** Nominal CF_t = real CF_t x (1+i)^t. Fisher relation
1 + nominal = (1 + real)(1 + inflation). Discount nominal flows at
nominal rates and real flows at real rates; never mix. A constant real
saving plan vs. a constant nominal saving plan. Monte Carlo simulation
of a savings and withdrawal plan with normally distributed real returns;
the distribution of ending balances; probability of running out.
Sequence-of-returns risk and dollar-cost averaging (tentative).

**Key results.**
- Real rate is approximately nominal minus inflation; exactly
  (1+n)/(1+i) - 1.
- The spread of terminal wealth grows with horizon even though the
  average annual return's spread shrinks; "time diversification" is about
  the average, not the dollars.
- Small changes in assumed mean return move the required saving a lot;
  the standard deviation moves the shortfall probability.

**Beyond the course.** Fat-tailed or regime-switching return models,
stochastic inflation, utility-based withdrawal rules. The course uses
i.i.d. normal real returns and fixed rules.

## Session 3 — Returns

**Question of the day.** Which average is the right one, and whose return
is it?

**Covered.** Holding-period return from prices and dividends,
P_t/P_{t-1} - 1 with adjusted prices; splits; bond returns; compounding
returns across periods; arithmetic vs. geometric average; variance and
standard deviation of returns; money-weighted (IRR) vs. time-weighted
returns and why they differ when cash flows are timed; where the data
come from (Yahoo Finance, FRED, Ken French library) as a fact, not a
skill.

**Key results.**
- Geometric mean <= arithmetic mean; approximately g = a - sigma^2/2.
- Arithmetic mean is the forecast of next period's return; geometric is
  the realized growth rate per period.
- Money-weighted return is the investor's return; time-weighted is the
  manager's. Bad timing of deposits makes MW < TW.
- Annualize monthly: mean x 12, sigma x sqrt(12) (i.i.d. assumption).

**Beyond the course.** Log returns as the working definition (the course
uses simple returns); continuous-time models.

## Session 4 — Portfolio risk and diversification; frontier; GMV

**Question of the day.** Why does covariance, not variance, drive
portfolio risk? What is the price of the free lunch?

**Covered.** Portfolio return as a weighted average; E[r_p] = w'mu;
var(r_p) = w'Vw with the two- and three-asset expansions; covariance vs.
correlation, cov = rho sigma_i sigma_j; the two-asset diversification
curve and how it depends on rho; the 1/N argument for why covariances
dominate as N grows; diversification curves; negative weights (short
sales) and the opportunity set; the minimum-variance frontier as the
minimum variance at each target E[r]; the efficient frontier as its upper
half; the global minimum variance (GMV) portfolio. Many-asset example on
the 48 industry portfolios.

**Key results.**
- For a large equal-weighted portfolio, var -> average covariance; the
  average variance washes out.
- With rho = 1 there is no diversification; with rho = -1 a riskless
  combination exists.
- GMV weights depend only on V, never on expected returns. At the GMV,
  every asset has the same covariance with the portfolio.
- Allowing short sales expands the opportunity set and can only lower the
  minimum variance at a given target.

**Beyond the course.** Higher-moment (skewness, kurtosis) portfolio
objectives; downside-risk measures as the optimization target. The
course optimizes mean and variance.

## Session 5 — Optimal portfolios: CAL, tangency, preferences

**Question of the day.** Why should everyone hold the same risky
portfolio?

**Covered.** Adding a risk-free asset; the capital allocation line (CAL)
and its slope, the Sharpe ratio; the tangency portfolio as the
maximum-Sharpe risky portfolio; two-fund separation; mean-variance
preferences U = E[r] - (A/2) sigma^2; risk aversion A and the optimal
risky share w* = (E[r_T] - r_f)/(A sigma_T^2); indifference curves;
choosing the point on the CAL by risk aversion, by target E[r], or by
target sigma. Many-asset tangency on real data.

**Key results.**
- Every mean-variance investor holds the tangency portfolio; risk
  aversion only sets how much of it vs. the risk-free asset.
- Tangency weights depend on excess expected returns and V. Multiplying
  all excess returns by one constant leaves the weights unchanged.
- Sharpe ratio of the tangency portfolio >= Sharpe ratio of any asset or
  any other portfolio of the risky assets.
- Higher A -> smaller risky share; A around 2–4 is typical in examples.

**Mentioned by name only.** Alternatives to mean-variance preferences
(loss aversion, prospect theory); the Learn Investments dashboard.

**Beyond the course.** Expected-utility maximization with specific
utility functions; multi-period or dynamic portfolio choice.

## Session 6 — Frictions and constraints in the optimizer

**Question of the day.** Why does nobody actually hold the tangency
portfolio?

**Covered.** Borrowing rate above the lending rate: the kinked CAL and
two tangency portfolios, and which one applies by risk aversion
(risk-aversion thresholds); short-sale constraints and their effect on
the frontier, the GMV and the tangency portfolio; maximum position limits;
constrained optimization as a numerical problem (the solver is a tool,
not a topic); industry portfolios with position constraints.

**Key results.**
- With r_borrow > r_lend, low-A investors hold the borrowing tangency
  portfolio levered, high-A investors hold the lending tangency portfolio
  with cash, and intermediate investors hold a 100% risky portfolio
  between the two.
- Short-sale constraints never improve the unconstrained optimum in
  sample, but they often improve it out of sample (session 8).
- A constrained frontier lies inside (to the right of) the unconstrained
  one.

**Beyond the course.** The mathematics of quadratic programming; the
specific solver and its options (cvxopt, SLSQP); transaction-cost-aware
optimization.

## Session 7 — Simulation and rebalancing

**Question of the day.** Is rebalancing a free lunch or a bet on mean
reversion?

**Covered.** Simulating many return paths from E[r], sigma and rho;
drift of portfolio weights in a buy-and-hold 60/40 portfolio over 5 and
30 years; ex ante vs. realized Sharpe ratios of rebalanced vs.
unrebalanced portfolios; rebalancing a three-asset tangency portfolio;
taxes and transaction costs as the practical costs of rebalancing.

**Key results.**
- Without rebalancing, the asset with the highest expected return takes
  over the portfolio; risk drifts up.
- Rebalancing keeps risk at target; its effect on return depends on
  whether returns mean-revert (helps) or trend (hurts). With i.i.d.
  returns rebalancing is a risk-control tool, not a return enhancer.
- Simulation outcomes are only as good as the inputs; this motivates
  session 8.

**Beyond the course.** Optimal rebalancing bands with transaction costs;
dynamic programming.

## Session 8 — Input sensitivity: the error-maximization problem

**Question of the day.** Why does optimization maximize estimation error?

**Covered.** Sensitivity of tangency weights to one asset's E[r], sigma,
or rho in a three-asset example; the error-maximization problem (the
optimizer overweights assets whose inputs are overestimated); the menu
of remedies: position limits (short-sale and maximum-position
constraints), shrinkage toward a moderate value (e.g. adjusted beta
0.67 beta-hat + 0.33), using models to infer expected returns (factor
models; CAPM-implied E[r]), and not estimating some inputs at all (GMV
assumes equal E[r]; risk parity assumes equal E[r] and zero rho; 1/N
assumes everything equal). Backtest of four input strategies (Est-All,
Est-SD-Corr, Est-SD, Est-None) on stocks, bonds, corporate bonds, gold;
backtest of constraints on industry portfolios.

**Key results.**
- Sample mean returns are the noisiest input: SE = sigma/sqrt(T), several
  percentage points a year with a few decades of data; the optimizer
  treats them as exact.
- Strategies that estimate fewer inputs (GMV, 1/N) often beat Est-All
  out of sample.
- Constraints help out of sample because they stop the optimizer from
  acting on estimation error.
- The four strategies are all GMV-style rules on the CAL with the same
  target E[r] (the cross-sectional average of historical means):
  Est-All = tangency on sample inputs; Est-SD-Corr = GMV on the sample
  covariance matrix; Est-SD = GMV on a diagonal covariance matrix (zero
  correlations), so weights are proportional to 1/sigma_i^2 (inverse
  variance, not inverse volatility); Est-None = 1/N. The deck's "risk
  parity" label for the equal-E[r], zero-rho case refers to this
  inverse-variance rule; the course does not implement equal-risk-
  contribution risk parity.

**Mentioned by name only.** Black-Litterman (back out E[r] from market
weights via CAPM, then add views), Treynor-Black (combine an index with
an active portfolio), "sophisticated" covariance shrinkage. The course
names these as ideas; it does not implement them.

**Beyond the course.** Implementing Black-Litterman or Bayesian
portfolio choice; Ledoit-Wolf shrinkage mechanics; resampled frontiers.
The course's working answers are constraints, simple shrinkage, factor
models, and not estimating some inputs.

## Session 9 — Estimation strategies and benchmark models

**Question of the day.** How do you estimate 1,000 covariances from 60
months of data?

**Covered.** The market-model regression r_i - r_f = alpha_i +
beta_i (r_m - r_f) + e_i; meaning of beta (sensitivity to the market)
and alpha (average return beyond what beta earns); the warning that
alpha depends on the benchmark; the curse of dimensionality (N(N-1)/2
covariances); market-model-implied covariances cov_ij = beta_i beta_j
sigma_m^2 and variances beta_i^2 sigma_m^2 + sigma_e^2; persistence of
beta and alpha; shrinking betas toward 1; industry-portfolio backtests
comparing sample vs. market-model covariances.

**Key results.**
- The market model replaces N(N-1)/2 covariance estimates with N betas
  and one market variance.
- Betas persist; alphas largely do not.
- Market-model covariances assume residuals are uncorrelated across
  assets; when that fails (industries), the implied covariance is too
  low.
- Alpha is always relative to a benchmark model; name the model.

**Beyond the course.** Multivariate GARCH or stochastic-volatility
covariance models; machine-learning return prediction. The course uses
sample moments, rolling windows, and factor-model structure.

---

## Sessions 10–26 (titles only; not yet mapped)

10 Equity markets: the empirical record. 11 CAPM and market efficiency.
12 Anomalies and factor models. 13 Midterm. 14 Treasury markets and the
term structure. 15 Arbitrage, replication, spot rates. 16 Duration and
convexity. 17 Credit risk. 18 Leverage, margin, repo. 19 Short-selling and
limits to arbitrage. 20 Trading and adverse selection. 21 Behavioral
biases. 22 Taxes I. 23 Taxes II. 24 Performance evaluation I. 25
Performance evaluation II. 26 Alternative assets.

Not in the course at all: options and derivatives pricing; corporate
finance (capital budgeting, capital structure); financial statement
analysis; technical analysis.
