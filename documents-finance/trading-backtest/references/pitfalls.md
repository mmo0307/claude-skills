# ⚠️ The 12 backtesting pitfalls

> Adapted from [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) by @RitOnchain, CC BY 4.0. Changes: promotional blocks and navigation removed, internal links turned into plain text, wording adjusted, execution-lag advice corrected.

Each one has made a strategy look brilliant on paper and lose money live. For each: **what it is**, **how to spot it**, **the fix**.

---

## 1. Look-ahead bias

**What:** using information that wasn't available yet: today's close to trade at today's close, a full-sample average to normalise a signal, earnings before they were published.

**Spot it:** suspiciously smooth equity curves; performance collapses when you add a one-day delay.

**Fix:** lag signals to match your fill assumption (see the timing table in `SKILL.md`), compute every statistic with rolling/expanding windows, lag fundamentals by their reporting delay.

## 2. Survivorship bias

**What:** testing only on assets that exist *today*. You silently drop every company that went bankrupt or was delisted, and every coin that went to zero.

**Spot it:** your universe is “current S&P 500 members” or “today's top 100 coins”.

**Fix:** use point-in-time constituent lists and data that includes dead assets. If you can't, at least know your result is optimistic and by roughly how much.

## 3. Ignoring transaction costs

**What:** assuming you trade for free at the closing price.

**Fix:** charge commissions + half the bid–ask spread + slippage on every trade; add borrow fees for shorts and funding for leverage/perps. Then **double** your cost estimate and see if the edge survives. High-turnover strategies (reversal) live or die here.

## 4. Unrealistic fills and capacity

**What:** assuming you can trade any size at the quoted price, fill limit orders whenever price touches them, or trade illiquid stocks freely.

**Fix:** cap trade size at a small % of daily volume, model market impact, assume limit orders fill only when price trades *through* them.

## 5. Data snooping / p-hacking

**What:** trying many variations (lookbacks, thresholds, universes) and reporting the best. With enough tries, noise always produces a winner.

**Spot it:** the strategy has oddly specific parameters (a 37-day lookback, an RSI of 23).

**Fix:** write the hypothesis down first, count every variant tried, require t > 3 rather than t > 2, and prefer round/default parameters.

## 6. Overfitting

**What:** a model so flexible it learns the noise in your specific sample. The close cousin of data snooping.

**Fix:** fewer parameters, regularisation, walk-forward testing, and checking performance across neighbouring parameter values (a robust edge forms a plateau, not a spike).

## 7. No out-of-sample test

**What:** tuning and evaluating on the same data.

**Fix:** split into train → validation → **untouched hold-out**. Look at the hold-out once.

## 8. Too-short or one-regime samples

**What:** five years of a bull market tell you how a strategy does in bull markets.

**Fix:** include at least one crash and one sideways period; check sub-period stats; remember t ≈ Sharpe × √years.

## 9. Bad data

**What:** unadjusted splits, missing days, stale prices, bad ticks, timezone mismatches between assets.

**Fix:** plot your raw data; check for jumps > 30% that reverse next day; align timestamps; use adjusted prices for returns.

## 10. Ignoring risk

**What:** judging by total return only. A strategy that made 30%/yr with a −70% drawdown is not one you would have held.

**Fix:** look at max drawdown, worst month, time under water, and expected shortfall.

## 11. Hidden leverage and beta

**What:** a “market-neutral” strategy that's secretly long the market, or a great-looking strategy that's just 2× leveraged index exposure.

**Fix:** regress strategy returns on the market and common factors; report alpha and beta.

## 12. Assuming the past repeats

**What:** edges decay after publication, get crowded, or vanish when market structure changes.

**Fix:** have an economic story for *why* the edge exists and *who* is on the other side; set kill-switch rules before going live; expect live performance below the backtest.

---

## The fastest sanity test

Run your strategy on **random data**. If it looks amazing on noise, your backtest has a bug (usually #1).
