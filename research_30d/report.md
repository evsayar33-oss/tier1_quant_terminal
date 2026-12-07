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
| BTC | spot | 567 | 567 | okx | OK_SAMPLE |
| BTC | linear | 567 | 567 | okx | OK_SAMPLE |
| ETH | spot | 567 | 565 | okx | OK_SAMPLE |
| ETH | linear | 567 | 566 | okx | OK_SAMPLE |

## Six-asset production ledger coverage (same 30-day UTC window)

Counts are pipeline coverage only; forecasts overlap and counts are NOT independent samples.
Previously locked v2 experiment history remains unchanged and is not mixed with this window.

| Asset | Forecasts | Graded 4h/24h | Champion trades graded/total | Clone trades graded/total | Stop | Gamma | Shadow |
|---|---:|---:|---:|---:|---:|---:|---:|
| SPX | 470 | 420/382 | 1/1 | 1/1 | 633 | 547 | 566 |
| NQ | 473 | 423/386 | 0/0 | 0/0 | 641 | 547 | 566 |
| XAU | 475 | 425/387 | 11/12 | 11/12 | 480 | 0 | 566 |
| XAG | 475 | 425/387 | 0/0 | 0/0 | 196 | 0 | 566 |
| BTC | 558 | 547/508 | 0/0 | 0/0 | 459 | 564 | 566 |
| ETH | 558 | 547/508 | 0/0 | 0/0 | 288 | 564 | 566 |

## 4-hour prospective diagnostic (NOT trading edge)

Signals use sampled spot aggressor flow and actual non-overlapping 4–5h windows. Missing and flat outcomes are excluded from directional accuracy, but reserve their window.
The interval is unadjusted and cannot establish causal alpha.

| Asset | Non-overlap N | Missing | Flat | Overlap excluded | Hit | Always-long | Wilson 95% | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|
| BTC | 141 | 1 | 0 | 425 | 58.9% | 41.1% | 50.6% to 66.6% | DESCRIPTIVE_ONLY |
| ETH | 141 | 1 | 0 | 423 | 60.3% | 47.5% | 52.0% to 68.0% | DESCRIPTIVE_ONLY |

## Promotion criteria (not automatically executed)
1. Continuous trade capture with proven gap coverage, or discard a CVD hypothesis.
2. Point-in-time independent labels, non-overlapping windows and no lookahead.
3. Walk-forward split plus baseline, costs, slippage, and multiple-test adjustment.
4. At least 30 calendar days AND sufficient independent observations; extend otherwise.
5. Manual review before any direction, risk, or stop rule changes.
