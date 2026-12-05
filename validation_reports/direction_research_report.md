# 🧭 Yön Araştırması (günlük veri, Hep AL'a göre zamanlama alfası)

_Üretim: 2026-12-05T17:50 UTC · test penceresi: son 10 yıl · ufuklar: [1, 5] gün_

Bir kural sadece şu üç koşulu sağlarsa **KANITLI** sayılır: zamanlama alfası t ≥ gerekli t (denenen her kural için Bonferroni düzeltmesi), 3 dönemin en az 2'sinde pozitif alfa, yön isabeti ≥ %50.

## SPX
Veri 2010-12-06 → 2026-12-04 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Hep AL + stres anında 5 gün geri dönüş | 5g | +1.6 | +0.25 | %62.4 | +12.9 / +0.4 / -8.6 | — |
| Momentum 60 gün | 1g | -1.1 | -0.31 | %54.0 | +2.5 / -5.1 / -0.7 | — |
| Hep AL + stres anında 5 gün geri dönüş | 1g | -0.6 | -0.37 | %53.8 | +1.9 / -3.4 / -0.2 | — |
| Momentum 250 gün | 5g | -6.0 | -0.51 | %59.8 | -8.5 / -9.5 / +0.0 | — |
| Momentum 20 gün | 1g | -2.4 | -0.65 | %52.3 | +2.3 / -5.2 / -4.5 | — |
| Momentum 60 gün | 5g | -13.2 | -0.89 | %58.9 | -2.1 / -23.6 / -14.0 | — |
| CTA momentum topluluğu | 1g | -2.8 | -0.90 | %54.3 | -0.2 / -5.6 / -2.7 | — |
| 200 gün ortalama (al/sat) | 1g | -3.1 | -0.90 | %54.2 | -2.1 / -4.2 / -3.1 | — |

## NQ
Veri 2010-12-06 → 2026-12-04 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Hep AL + stres anında 5 gün geri dönüş | 5g | +4.5 | +0.64 | %60.4 | +15.0 / +0.0 / -1.5 | — |
| 200 gün ortalama (al/sat) | 1g | -1.8 | -0.46 | %56.1 | -3.8 / +1.3 / -2.9 | — |
| 200 gün ortalama (al/bekle) | 1g | -0.9 | -0.46 | %57.5 | -1.9 / +0.7 / -1.4 | — |
| Momentum 20 gün | 1g | -3.4 | -0.73 | %53.0 | -1.3 / -2.2 / -6.7 | — |
| 200 gün ortalama (al/sat) | 5g | -12.2 | -0.77 | %58.2 | -31.7 / +9.2 / -14.2 | — |
| 200 gün ortalama (al/bekle) | 5g | -6.1 | -0.77 | %61.2 | -15.9 / +4.6 / -7.1 | — |
| Momentum 120 gün | 5g | -13.1 | -0.88 | %58.2 | -34.3 / +17.0 / -22.1 | — |
| Momentum 250 gün | 5g | -12.3 | -0.96 | %57.9 | -42.1 / +5.3 / +0.0 | — |

## XAU
Veri 2010-12-06 → 2026-12-04 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Hep AL + stres anında 5 gün geri dönüş | 5g | +9.2 | +1.30 | %56.9 | +6.0 / +3.1 / +18.6 | — |
| Hep AL + stres anında 5 gün geri dönüş | 1g | +0.2 | +0.12 | %53.4 | +1.9 / -0.9 / -0.5 | — |
| Momentum 120 gün | 1g | -0.7 | -0.33 | %53.1 | -3.5 / -1.1 / +2.4 | — |
| Momentum 60 gün | 1g | -1.3 | -0.54 | %51.7 | -2.0 / -1.2 / -0.6 | — |
| Momentum 120 gün | 5g | -6.7 | -0.59 | %52.1 | -23.4 / -8.4 / +11.9 | — |
| 200 gün ortalama (al/sat) | 1g | -2.3 | -1.05 | %52.6 | -4.1 / -4.9 / +2.2 | — |
| 200 gün ortalama (al/bekle) | 1g | -1.1 | -1.05 | %54.5 | -2.0 / -2.5 / +1.1 | — |
| 200 gün ortalama (al/sat) | 5g | -13.3 | -1.23 | %51.3 | -27.7 / -17.0 / +4.8 | — |

## XAG
Veri 2010-12-06 → 2026-12-04 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Hep AL + stres anında 5 gün geri dönüş | 5g | +9.2 | +0.96 | %55.0 | -7.0 / +12.1 / +22.6 | — |
| Hep AL + stres anında 5 gün geri dönüş | 1g | +1.9 | +0.81 | %52.3 | +1.1 / +0.1 / +4.6 | — |
| Momentum 120 gün | 5g | -7.4 | -0.28 | %49.6 | -10.6 / -24.2 / +12.7 | — |
| Momentum 120 gün | 1g | -1.4 | -0.29 | %51.2 | +1.8 / -10.5 / +4.4 | — |
| Momentum 250 gün | 1g | -1.7 | -0.43 | %52.3 | -0.7 / -7.0 / +2.5 | — |
| 200 gün ortalama (al/sat) | 5g | -16.2 | -0.62 | %48.6 | -25.5 / -10.2 / -12.9 | — |
| 200 gün ortalama (al/bekle) | 5g | -8.1 | -0.62 | %52.4 | -12.7 / -5.1 / -6.5 | — |
| Momentum 250 gün | 5g | -15.0 | -0.72 | %53.0 | -34.9 / -19.0 / +9.1 | — |

## BTC
Veri 2014-09-17 → 2026-12-05 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| CTA momentum topluluğu | 1g | +7.2 | +1.11 | %52.4 | +10.3 / +5.5 / +5.6 | — |
| Momentum 60 gün | 1g | +8.4 | +1.10 | %52.2 | +13.1 / +5.2 / +7.0 | — |
| Momentum 20 gün | 1g | +9.1 | +1.08 | %51.9 | +17.8 / +2.1 / +7.5 | — |
| Momentum 250 gün | 1g | +5.6 | +0.89 | %52.0 | +2.6 / +8.4 / +5.8 | — |
| Momentum 120 gün | 1g | +5.5 | +0.76 | %51.5 | +7.9 / +6.4 / +2.2 | — |
| Momentum 120 gün | 5g | +24.2 | +0.68 | %53.0 | +38.8 / +36.5 / -2.9 | — |
| Momentum 250 gün | 5g | +17.6 | +0.56 | %52.0 | -6.2 / +39.4 / +19.7 | — |
| 200 gün ortalama (al/sat) | 5g | +12.4 | +0.34 | %52.9 | +40.8 / +3.4 / -7.1 | — |

## ETH
Veri 2017-11-09 → 2026-12-05 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Momentum 60 gün | 1g | +8.8 | +0.86 | %51.6 | -11.6 / +7.1 / +30.9 | — |
| Momentum 120 gün | 1g | +3.0 | +0.30 | %52.0 | -16.2 / +17.1 / +8.1 | — |
| CTA momentum topluluğu | 1g | +2.6 | +0.30 | %51.6 | -14.2 / +8.2 / +13.9 | — |
| 200 gün ortalama (al/sat) | 1g | +2.5 | +0.24 | %51.8 | -24.0 / +14.6 / +16.8 | — |
| 200 gün ortalama (al/bekle) | 1g | +1.2 | +0.24 | %53.0 | -12.0 / +7.3 / +8.4 | — |
| Momentum 20 gün | 1g | +2.5 | +0.22 | %49.9 | -3.6 / -7.1 / +18.1 | — |
| Momentum 120 gün | 5g | +7.0 | +0.14 | %51.9 | -41.9 / +82.4 / -19.1 | — |
| Momentum 60 gün | 5g | +0.7 | +0.01 | %51.7 | -112.7 / -24.1 / +139.6 | — |
