# 30-day evidence observation report

- Experiment: `evidence-20261114T062426Z`
- Window (UTC): 2026-11-14T06:24:26+00:00 to 2026-12-14T06:24:26+00:00
- Status: COMPLETE
- Scope: observational only; production decisions unchanged
- Bybit is attempted first; OKX is tried on rejection, stale or insufficient samples
- Every row records its actual venue and instrument; notional conversions are contract-aware
- Important: bounded recent-trade samples are not continuous CVD, DOM, or a full footprint
- Orderbook data are isolated snapshots, not observed executions or proof of absorption
- OI and funding are historical published readings; do not assume same timestamp as trades
- No demonstrated forecast edge or profitability can be inferred from sample imbalance

| Asset | Market | Samples | Fresh valid samples | Latest source | Latest status |
|---|---|---:|---:|---|---|
| BTC | spot | 720 | 720 | okx | OK_SAMPLE |
| BTC | linear | 720 | 720 | okx | OK_SAMPLE |
| ETH | spot | 720 | 709 | okx | OK_SAMPLE |
| ETH | linear | 720 | 719 | okx | OK_SAMPLE |

## Six-asset production ledger coverage (same 30-day UTC window)

Counts are pipeline coverage only; forecasts overlap and counts are NOT independent samples.
Previously locked v2 experiment history remains unchanged and is not mixed with this window.

| Asset | Forecasts | Graded 4h/24h | Champion trades graded/total | Clone trades graded/total | Stop | Gamma | Shadow |
|---|---:|---:|---:|---:|---:|---:|---:|
| SPX | 567 | 497/475 | 2/2 | 2/2 | 761 | 687 | 719 |
| NQ | 568 | 498/475 | 0/0 | 0/0 | 767 | 699 | 719 |
| XAU | 575 | 505/481 | 16/16 | 16/16 | 511 | 0 | 719 |
| XAG | 575 | 505/481 | 0/0 | 0/0 | 227 | 0 | 719 |
| BTC | 705 | 700/680 | 0/0 | 0/0 | 503 | 717 | 719 |
| ETH | 705 | 700/680 | 0/0 | 0/0 | 332 | 717 | 719 |

## 4-hour prospective diagnostic (NOT trading edge)

Signals use sampled spot aggressor flow and actual non-overlapping 4–5h windows. Missing and flat outcomes are excluded from directional accuracy, but reserve their window.
The interval is unadjusted and cannot establish causal alpha.

| Asset | Non-overlap N | Missing | Flat | Overlap excluded | Hit | Always-long | Wilson 95% | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|
| BTC | 179 | 1 | 0 | 540 | 54.8% | 41.9% | 47.4% to 61.9% | DESCRIPTIVE_ONLY |
| ETH | 179 | 1 | 0 | 529 | 58.7% | 48.0% | 51.3% to 65.6% | DESCRIPTIVE_ONLY |

## Promotion criteria (not automatically executed)
1. Continuous trade capture with proven gap coverage, or discard a CVD hypothesis.
2. Point-in-time independent labels, non-overlapping windows and no lookahead.
3. Walk-forward split plus baseline, costs, slippage, and multiple-test adjustment.
4. At least 30 calendar days AND sufficient independent observations; extend otherwise.
5. Manual review before any direction, risk, or stop rule changes.
