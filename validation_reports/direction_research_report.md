# 🧭 Yön Araştırması (günlük veri, Hep AL'a göre zamanlama alfası)

_Üretim: 2026-12-19T13:22 UTC · test penceresi: son 10 yıl · ufuklar: [1, 5] gün_

Bir kural sadece şu üç koşulu sağlarsa **KANITLI** sayılır: zamanlama alfası t ≥ gerekli t (denenen her kural için Bonferroni düzeltmesi), 3 dönemin en az 2'sinde pozitif alfa, yön isabeti ≥ %50.

## SPX
Veri 2010-12-20 → 2026-12-18 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Hep AL + stres anında 5 gün geri dönüş | 5g | +1.6 | +0.25 | %62.2 | +10.9 / +2.4 / -8.6 | — |
| Momentum 60 gün | 1g | -1.0 | -0.28 | %53.9 | +1.2 / -3.9 / -0.4 | — |
| Hep AL + stres anında 5 gün geri dönüş | 1g | -0.6 | -0.37 | %53.8 | +1.1 / -2.6 / -0.2 | — |
| Momentum 250 gün | 5g | -6.0 | -0.51 | %59.6 | -10.5 / -7.5 / +0.0 | — |
| Momentum 20 gün | 1g | -2.3 | -0.62 | %52.2 | +1.1 / -3.5 / -4.6 | — |
| Momentum 60 gün | 5g | -12.0 | -0.80 | %58.7 | -4.0 / -21.6 / -10.4 | — |
| CTA momentum topluluğu | 1g | -2.8 | -0.87 | %54.2 | -1.5 / -4.3 / -2.6 | — |
| 200 gün ortalama (al/sat) | 1g | -3.0 | -0.87 | %54.1 | -3.4 / -2.9 / -2.8 | — |

## NQ
Veri 2010-12-20 → 2026-12-18 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Hep AL + stres anında 5 gün geri dönüş | 5g | +4.5 | +0.64 | %60.2 | +9.2 / +5.8 / -1.5 | — |
| 200 gün ortalama (al/sat) | 1g | -1.9 | -0.48 | %56.0 | -4.5 / +2.0 / -3.2 | — |
| 200 gün ortalama (al/bekle) | 1g | -1.0 | -0.48 | %57.5 | -2.2 / +1.0 / -1.6 | — |
| 200 gün ortalama (al/sat) | 5g | -11.8 | -0.73 | %58.1 | -39.4 / +16.9 / -13.0 | — |
| 200 gün ortalama (al/bekle) | 5g | -5.9 | -0.73 | %61.0 | -19.7 / +8.4 / -6.5 | — |
| Momentum 20 gün | 1g | -3.7 | -0.79 | %52.9 | -1.8 / -1.4 / -7.8 | — |
| Momentum 120 gün | 5g | -12.7 | -0.84 | %58.0 | -34.3 / +17.0 / -21.0 | — |
| Momentum 250 gün | 5g | -12.3 | -0.96 | %57.6 | -42.1 / +5.3 / +0.0 | — |

## XAU
Veri 2010-12-20 → 2026-12-18 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Hep AL + stres anında 5 gün geri dönüş | 5g | +9.2 | +1.30 | %56.9 | +9.2 / -0.2 / +18.6 | — |
| Hep AL + stres anında 5 gün geri dönüş | 1g | +0.1 | +0.10 | %53.3 | +1.5 / -0.5 / -0.6 | — |
| Momentum 120 gün | 1g | -0.8 | -0.33 | %53.1 | -4.2 / -1.1 / +3.1 | — |
| Momentum 60 gün | 1g | -1.3 | -0.54 | %51.7 | -2.7 / -0.8 / -0.3 | — |
| Momentum 120 gün | 5g | -6.7 | -0.59 | %52.1 | -26.9 / -8.4 / +15.3 | — |
| 200 gün ortalama (al/sat) | 1g | -2.3 | -1.05 | %52.6 | -4.8 / -4.9 / +2.8 | — |
| 200 gün ortalama (al/bekle) | 1g | -1.1 | -1.05 | %54.5 | -2.4 / -2.5 / +1.4 | — |
| 200 gün ortalama (al/sat) | 5g | -13.4 | -1.24 | %51.3 | -31.1 / -17.0 / +8.2 | — |

## XAG
Veri 2010-12-20 → 2026-12-18 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Hep AL + stres anında 5 gün geri dönüş | 5g | +11.9 | +1.19 | %55.2 | -1.2 / +6.3 / +30.6 | — |
| Hep AL + stres anında 5 gün geri dönüş | 1g | +1.9 | +0.79 | %52.3 | +2.5 / -1.4 / +4.4 | — |
| Momentum 120 gün | 1g | -1.3 | -0.27 | %51.2 | +0.8 / -10.7 / +6.0 | — |
| Momentum 250 gün | 1g | -1.2 | -0.29 | %52.4 | -1.5 / -6.2 / +4.0 | — |
| Momentum 120 gün | 5g | -8.2 | -0.31 | %49.6 | -10.7 / -29.9 / +16.1 | — |
| 200 gün ortalama (al/sat) | 5g | -17.1 | -0.65 | %48.6 | -25.6 / -16.0 / -9.5 | — |
| 200 gün ortalama (al/bekle) | 5g | -8.5 | -0.65 | %52.4 | -12.8 / -8.0 / -4.7 | — |
| Momentum 250 gün | 5g | -13.9 | -0.66 | %53.0 | -34.9 / -19.0 / +12.4 | — |

## BTC
Veri 2014-09-17 → 2026-12-19 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Momentum 60 gün | 1g | +8.1 | +1.05 | %52.0 | +14.0 / +4.3 / +6.1 | — |
| CTA momentum topluluğu | 1g | +6.8 | +1.05 | %52.2 | +10.7 / +6.0 / +3.8 | — |
| Momentum 20 gün | 1g | +8.8 | +1.03 | %51.8 | +16.6 / +4.9 / +4.9 | — |
| Momentum 250 gün | 1g | +5.3 | +0.83 | %51.8 | +3.5 / +7.5 / +4.8 | — |
| Momentum 20 gün | 5g | +28.8 | +0.75 | %52.3 | +42.3 / +8.7 / +35.2 | — |
| Momentum 120 gün | 1g | +5.2 | +0.71 | %51.4 | +8.7 / +7.6 / -0.8 | — |
| Momentum 250 gün | 5g | +21.2 | +0.67 | %55.1 | +2.0 / +24.2 / +37.4 | — |
| CTA momentum topluluğu | 5g | +17.2 | +0.57 | %52.9 | +18.9 / +14.7 / +18.1 | — |

## ETH
Veri 2017-11-09 → 2026-12-19 · test sayısı 16 · gerekli t 2.96

| Kural | Ufuk | Alfa (bps) | t | İsabet | 3 dönem alfa | Durum |
|---|---|---|---|---|---|---|
| Momentum 60 gün | 1g | +7.8 | +0.77 | %51.6 | -12.6 / +8.1 / +28.0 | — |
| Momentum 120 gün | 5g | +11.7 | +0.23 | %51.9 | -41.6 / +82.0 / -5.1 | — |
| Momentum 120 gün | 1g | +2.0 | +0.21 | %51.9 | -16.1 / +17.0 / +5.3 | — |
| CTA momentum topluluğu | 1g | +1.7 | +0.19 | %51.5 | -14.4 / +7.8 / +11.8 | — |
| 200 gün ortalama (al/sat) | 1g | +1.5 | +0.15 | %51.7 | -23.9 / +14.5 / +13.9 | — |
| 200 gün ortalama (al/bekle) | 1g | +0.8 | +0.15 | %53.0 | -11.9 / +7.2 / +7.0 | — |
| Momentum 20 gün | 1g | +1.5 | +0.14 | %49.8 | -3.6 / -9.7 / +17.9 | — |
| Momentum 60 gün | 5g | +5.4 | +0.11 | %51.8 | -123.2 / -12.8 / +152.8 | — |
