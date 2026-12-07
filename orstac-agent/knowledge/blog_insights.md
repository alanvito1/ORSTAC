# Archived notes from older ORSTAC blog articles

These are extracts kept for reference. They are not a running agent, not a chatbot knowledge base, and not instructions to trade.

ORSTAC does not recommend raising the stake after a loss. Where an extract below discusses that pattern, treat it as a historical quote, not as advice. Do not route model output to a broker from these notes. The ORSTAC Agent never places a trade.

For a file you already have, run `orstac-agent explain`. See [USAGE.md](../USAGE.md). Test on a demo account.

---

## 1. Dynamic Profit & Risk Management

### Ornstein-Uhlenbeck (OU) Trailing Stop-Loss
- **Concept:** Uses mean-reverting stochastic models to set adaptive trailing stop levels instead of fixed percentages.
- **Equation:** $dX_t = \theta(\mu - X_t)dt + \sigma dW_t$
  - $\theta$: Mean-reversion speed.
  - $\mu$: Long-term mean.
  - $\sigma$: Volatility.
  - $dW_t$: Wiener process.
- **Rule, as the old article stated it:** Estimate parameters on a rolling 60-minute window. If the price deviates $> 2\sigma$ from the long-term mean $\mu$, tighten the trailing stop (for example from 1.5% to 0.5%). The article called this a profit lock. It is not. A stop does not promise a gain.

### Fractal Profit Targets (MMAR)
- **Concept:** Leverages Benoit Mandelbrot's Multifractal Model of Asset Returns to capture gains proportionate to fractal scaling laws.
- **Rule:** Calculate the Hurst Exponent ($H$) over a rolling 100-tick window:
  - **Trending ($H > 0.5$):** Set target aggressively at $2.5 \times ATR$.
  - **Noise/Mean-Reverting ($H \le 0.5$):** Set target conservatively at $1.2 \times ATR$ to lock profits quickly before a reversal.

---

## 2. Advanced Position Sizing & Capital Allocation

### Dynamic Kelly & Volatility Scaling
- **Concept:** The traditional Kelly Criterion is adjusted for non-stationary markets using rolling win rates and GARCH(1,1) volatility scaling.
- **Rule:** Scale down the position sizing using:
  - **Streak Penalty:** $P_{loss}(k) = (1-p)^k$ (probability of $k$ consecutive losses given win rate $p$). Shrink Kelly size proportionally as consecutive losses grow.
  - **Volatility Scaler:** $1 / (1 + \sigma_{garch})$, reducing exposure right before predicted volatility spikes.

### Martingale warning
- **Concept:** Doubling the stake after a loss leads to ruin with a finite balance.
- **ORSTAC rule:** do not use this pattern. The older article suggested keeping any such increase inside a short risk budget. That is not the current guidance. A cap does not make the pattern a recommendation.

---

## 3. Market Regime Differentiation

- **Secular vs. Cyclical:** Do not apply mean-reversion to assets in structural decline (legacy assets). In structural decay, the "mean" itself degrades and shifts downward continuously.
- **Strategy Matching:**
  - **Innovative/Growth Sectors:** Use momentum strategies, tracking venture capital flows, patent filings, and positive sentiment loops.
  - **Decaying Legacy Sectors:** Use trend-following with a negative bias or short-selling rules.

---

## 4. AI-Driven Sentiment & Execution

### Sentiment Analysis Prompting
- **Concept:** Use prompt-engineered LLM agents to convert unstructured feeds (news, social media, earnings transcripts) into numeric sentiment scores from -1.00 (extremely bearish) to +1.00 (extremely bullish).
- **What the old article described:** a pipeline that scored news and sent the score to a broker API. ORSTAC does not do that. Do not connect a model to a trading API from these notes. The ORSTAC Agent never places a trade.
