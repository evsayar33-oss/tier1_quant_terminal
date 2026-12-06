# 30-day evidence observation report

- Experiment: `evidence-20261114T062426Z`
- Window (UTC): 2026-11-14T06:24:26+00:00 to 2026-12-14T06:24:26+00:00
- Status: COLLECTING
- Scope: observational only; production decisions unchanged
- Bybit is attempted first; OKX is tried on rejection, stale or insufficient samples
- Every row records its actual venue and instrument; notional conversions are contract-aware
- Important: bounded recent-trade samples are not continuous CVD, DOM, or a full footprint
- Orderbook data are isolated snapshots, not observed executions or proof of absorption
- OI and funding are historical published readings; do not assume same timestamp as trades
- No demonstrated forecast edge or profitability can be inferred from sample imbalance

| Asset | Market | Samples | Fresh valid samples | Latest source | Latest status |
|---|---|---:|---:|---|---|
| BTC | spot | 538 | 538 | okx | OK_SAMPLE |
| BTC | linear | 538 | 538 | okx | OK_SAMPLE |
| ETH | spot | 538 | 536 | okx | OK_SAMPLE |
| ETH | linear | 538 | 537 | okx | OK_SAMPLE |

## Six-asset production ledger coverage (same 30-day UTC window)

Counts are pipeline coverage only; forecasts overlap and counts are NOT independent samples.
Previously locked v2 experiment history remains unchanged and is not mixed with this window.

| Asset | Forecasts | Graded 4h/24h | Champion trades graded/total | Clone trades graded/total | Stop | Gamma | Shadow |
|---|---:|---:|---:|---:|---:|---:|---:|
| SPX | 448 | 404/382 | 1/1 | 1/1 | 601 | 518 | 537 |
| NQ | 452 | 408/386 | 0/0 | 0/0 | 610 | 518 | 537 |
| XAU | 453 | 409/387 | 11/11 | 11/11 | 473 | 0 | 537 |
| XAG | 453 | 409/387 | 0/0 | 0/0 | 188 | 0 | 537 |
| BTC | 530 | 519/480 | 0/0 | 0/0 | 447 | 535 | 537 |
| ETH | 530 | 519/480 | 0/0 | 0/0 | 277 | 535 | 537 |

## 4-hour prospective diagnostic (NOT trading edge)

Signals use sampled spot aggressor flow and actual non-overlapping 4–5h windows. Missing and flat outcomes are excluded from directional accuracy, but reserve their window.
The interval is unadjusted and cannot establish causal alpha.

| Asset | Non-overlap N | Missing | Flat | Overlap excluded | Hit | Always-long | Wilson 95% | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|
| BTC | 134 | 1 | 0 | 403 | 56.7% | 40.3% | 48.3% to 64.8% | DESCRIPTIVE_ONLY |
| ETH | 134 | 1 | 0 | 401 | 59.7% | 47.0% | 51.2% to 67.6% | DESCRIPTIVE_ONLY |

## Promotion criteria (not automatically executed)
1. Continuous trade capture with proven gap coverage, or discard a CVD hypothesis.
2. Point-in-time independent labels, non-overlapping windows and no lookahead.
3. Walk-forward split plus baseline, costs, slippage, and multiple-test adjustment.
4. At least 30 calendar days AND sufficient independent observations; extend otherwise.
5. Manual review before any direction, risk, or stop rule changes.
