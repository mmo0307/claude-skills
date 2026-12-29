---
name: trading-backtest
description: Design, run and critically review backtests of trading strategies without fooling yourself. Use when the user wants to test a trading idea, write or check a backtest, asks whether a strategy's results are believable, or mentions look-ahead bias, overfitting, Sharpe, drawdown, walk-forward or paper trading. Research and education only, not for placing orders or recommending what to buy.
---

# Trading backtest

A backtest is an attempt to reject an idea. Treat a great result as a suspected bug until it survives the checks below.

## Pick the mode

- **New idea**: follow "Build".
- **Existing backtest, script or spec**: follow "Review".

## Build

1. Write a one-page spec before any code: universe, signal formula, entry and exit, sizing, rebalance frequency, costs, benchmark, and the result that would reject the idea. Ask only for what you cannot sensibly decide, one question at a time.
2. Name the economic reason: who is on the other side of the trade, and why do they accept losing?
3. Implement it in the user's project with the tools already used there.
4. Run it on random-walk prices with zero drift first. If it earns money before costs over many seeds, find the bug.
5. Run it on real data. Report net and gross, full sample and untouched hold-out, plus t-stat, max drawdown, turnover and benchmark.
6. Go through [references/checklist.md](references/checklist.md). List every item that fails, then propose the next three robustness tests.

## Review

Act as a sceptical portfolio manager. Read the file and what it imports, then check each item in [references/pitfalls.md](references/pitfalls.md), citing line numbers. Run the code when it is safe to do so. Answer with:

- **Verdict**: pass, fix or reject
- **Top issues** by severity, each with a fix
- **Three tests to run next**

## Check execution timing explicitly

This is the easiest error to miss. With close-to-close returns in pandas, where `weights[t]` uses the close of day `t`:

| Code | What it assumes |
|---|---|
| `weights * prices.pct_change()` | Look-ahead: earns the move that produced the signal |
| `weights.shift(1) * prices.pct_change()` | Filled at the same close that produced the signal; optimistic |
| `weights.shift(2) * prices.pct_change()` | Filled at the next day's close |

State which one is used. For fills at the next open, model the open price separately.

## Rules

- Never invent results. Every number comes from code that was run.
- Charge costs on every trade: commission, half the spread, slippage; borrow for shorts, funding for perpetuals. Then double them and see if the edge survives.
- Count and disclose every variant tried.
- `t-stat ≈ Sharpe × √years`. Expect at least 2, and at least 3 after trying many variants.
- Annualise with the right number of periods: about 252 for stocks, 365 for crypto.
- Do not place orders, and do not tell the user what to buy. Before connecting a broker, recommend a paper account, read-only keys without withdrawal rights, and order limits enforced in code rather than in a prompt.
- Keep API keys in environment variables, never in files or chat.
