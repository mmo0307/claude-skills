# ✅ Backtest pre-flight checklist

> Adapted from [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) by @RitOnchain, CC BY 4.0. Changes: promotional blocks and navigation removed, internal links turned into plain text.

Copy this into your project and tick it honestly before you believe a result.

### Hypothesis
- [ ] I wrote the idea and its economic reason **before** running any test
- [ ] I can name who is on the other side of the trade and why they accept losing
- [ ] Parameters are round/default numbers, or chosen on training data only

### Data
- [ ] Prices are adjusted for splits and dividends
- [ ] Universe is point-in-time (includes delisted/dead assets) or the bias is noted
- [ ] Fundamentals/events are used from their **publication** date
- [ ] I plotted the raw data and checked for bad ticks and gaps
- [ ] Timestamps of all assets are aligned (time zones, market closes)

### Simulation
- [ ] Signals use only past data (rolling/expanding windows)
- [ ] Trades execute on the **next** bar after the signal
- [ ] Every trade pays commission + spread + slippage
- [ ] Shorts pay borrow; leverage/perps pay funding
- [ ] Position sizes are realistic vs daily volume
- [ ] Limit orders fill only when price trades through

### Evaluation
- [ ] I report net **and** gross results
- [ ] I have an untouched hold-out and looked at it once
- [ ] t-stat ≥ 2 (≥ 3 if I tried many variants), and I counted the variants
- [ ] Results hold across sub-periods and neighbouring parameters (a plateau, not a spike)
- [ ] I checked beta/factor exposure, so the “alpha” isn't just market exposure
- [ ] Max drawdown and time under water are ones I'd actually sit through
- [ ] Doubling costs doesn't kill the edge
- [ ] The strategy does **not** look great on random data

### Before paper trading
- [ ] Written kill-switch rules (max drawdown, max daily loss, what proves me wrong)
- [ ] Position-sizing rule decided
- [ ] Guardrails installed if Claude can reach a broker
