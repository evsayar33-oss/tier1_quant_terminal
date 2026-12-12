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
| BTC | spot | 683 | 683 | okx | OK_SAMPLE |
| BTC | linear | 683 | 683 | okx | OK_SAMPLE |
| ETH | spot | 683 | 676 | okx | OK_SAMPLE |
| ETH | linear | 683 | 682 | okx | OK_SAMPLE |

## Six-asset production ledger coverage (same 30-day UTC window)

Counts are pipeline coverage only; forecasts overlap and counts are NOT independent samples.
Previously locked v2 experiment history remains unchanged and is not mixed with this window.

| Asset | Forecasts | Graded 4h/24h | Champion trades graded/total | Clone trades graded/total | Stop | Gamma | Shadow |
|---|---:|---:|---:|---:|---:|---:|---:|
| SPX | 560 | 490/468 | 1/1 | 1/1 | 754 | 650 | 682 |
| NQ | 562 | 492/469 | 0/0 | 0/0 | 761 | 662 | 682 |
| XAU | 568 | 498/474 | 15/15 | 15/15 | 509 | 0 | 682 |
| XAG | 568 | 498/474 | 0/0 | 0/0 | 225 | 0 | 682 |
| BTC | 670 | 659/620 | 0/0 | 0/0 | 496 | 680 | 682 |
| ETH | 670 | 659/620 | 0/0 | 0/0 | 325 | 680 | 682 |

## 4-hour prospective diagnostic (NOT trading edge)

Signals use sampled spot aggressor flow and actual non-overlapping 4–5h windows. Missing and flat outcomes are excluded from directional accuracy, but reserve their window.
The interval is unadjusted and cannot establish causal alpha.

| Asset | Non-overlap N | Missing | Flat | Overlap excluded | Hit | Always-long | Wilson 95% | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|
| BTC | 170 | 1 | 0 | 512 | 55.3% | 41.8% | 47.8% to 62.6% | DESCRIPTIVE_ONLY |
| ETH | 170 | 1 | 0 | 505 | 57.6% | 47.6% | 50.1% to 64.8% | DESCRIPTIVE_ONLY |

## Promotion criteria (not automatically executed)
1. Continuous trade capture with proven gap coverage, or discard a CVD hypothesis.
2. Point-in-time independent labels, non-overlapping windows and no lookahead.
3. Walk-forward split plus baseline, costs, slippage, and multiple-test adjustment.
4. At least 30 calendar days AND sufficient independent observations; extend otherwise.
5. Manual review before any direction, risk, or stop rule changes.
