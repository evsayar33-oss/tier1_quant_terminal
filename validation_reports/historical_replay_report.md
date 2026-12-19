# 🧪 Tarihsel Doğrulama Raporu (walk-forward, zaman-noktası doğru)

_Son güncelleme: 2026-12-19T13:22:19.703046+00:00 · döngü: 8401 · kayıt: 39650 (notlanan: 39642)_

Bu sayfa sistemin **yayınladığı nihai sinyalleri** gerçekleşen fiyatla notlar. Model bu sayfadan öğrenmez; sadece hakemdir. Bir satırın güvenilir olması için en az **30** bağımsız (çakışmayan) örnek gerekir.

**Nasıl okunur:** *isabet* = yön doğru tahmin oranı · *ort bps* = sinyal yönünde ortalama getiri (1 bps = %0,01) · *alt sınır* = %95 güvenle gerçek isabetin en az bu kadar olduğu değer. Model, **Hep AL** ve **Trend takibi** (fiyatın gidişine bakan reaktif yöntem) ile AYNI anlarda karşılaştırılır.

⚠️ Eski as-of ölçüm yaklaşımı; kesin ufuk, eşleşmiş kanıt veya işlem performansı değildir.
Güncel bileşen kanıtı: component_research_report.json. Pooled alt sınırlar istatistiksel üstünlük kanıtı değildir.

## Genel
### 4 saat sonrası
- **Model:** %48.2 isabet · ort -0 bps · n=15125 (bağımsız 7704, alt sınır %47)
- Hep AL: %51.6 isabet · ort +0 bps · n=15125 (bağımsız 7704, alt sınır %51)
- Trend takibi: %49.8 isabet · ort +1 bps · n=13991 (bağımsız 7317, alt sınır %48)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 24 saat sonrası
- **Model:** %48.1 isabet · ort +4 bps · n=15098 (bağımsız 1499, alt sınır %45)
- Hep AL: %52.0 isabet · ort -5 bps · n=15098 (bağımsız 1499, alt sınır %51)
- Trend takibi: %49.2 isabet · ort +8 bps · n=13970 (bağımsız 1479, alt sınır %48)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 72 saat sonrası
- **Model:** %48.9 isabet · ort +18 bps · n=15162 (bağımsız 692, alt sınır %44)
- Hep AL: %51.1 isabet · ort -19 bps · n=15162 (bağımsız 692, alt sınır %50)
- Trend takibi: %49.2 isabet · ort +24 bps · n=14039 (bağımsız 689, alt sınır %45)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 120 saat sonrası
- **Model:** %48.9 isabet · ort +20 bps · n=15123 (bağımsız 456, alt sınır %48)
- Hep AL: %51.2 isabet · ort -21 bps · n=15123 (bağımsız 456, alt sınır %45)
- Trend takibi: %50.6 isabet · ort +43 bps · n=13998 (bağımsız 456, alt sınır %47)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

## Varlık bazında (24 saat ve 72 saat)
### BTC
- 24s Model: %48.9 isabet · ort +10 bps · n=3216 (bağımsız 307, alt sınır %46)
  - Hep AL: %50.8 isabet · ort -11 bps · n=3216 (bağımsız 307, alt sınır %44) · Trend: %47.8 isabet · ort +6 bps · n=3030 (bağımsız 303, alt sınır %44)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %51.5 isabet · ort +42 bps · n=3192 (bağımsız 132, alt sınır %42)
  - Hep AL: %48.4 isabet · ort -42 bps · n=3192 (bağımsız 132, alt sınır %43) · Trend: %50.6 isabet · ort +45 bps · n=3013 (bağımsız 132, alt sınır %42)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### ETH
- 24s Model: %48.3 isabet · ort +14 bps · n=3423 (bağımsız 330, alt sınır %43)
  - Hep AL: %51.4 isabet · ort -19 bps · n=3423 (bağımsız 330, alt sınır %48) · Trend: %48.7 isabet · ort +26 bps · n=3185 (bağımsız 325, alt sınır %45)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %50.4 isabet · ort +42 bps · n=3403 (bağımsız 137, alt sınır %43)
  - Hep AL: %49.2 isabet · ort -50 bps · n=3403 (bağımsız 137, alt sınır %43) · Trend: %49.0 isabet · ort +36 bps · n=3170 (bağımsız 135, alt sınır %43)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### NQ
- 24s Model: %50.9 isabet · ort +11 bps · n=2481 (bağımsız 245, alt sınır %42)
  - Hep AL: %49.7 isabet · ort -8 bps · n=2481 (bağımsız 245, alt sınır %49) · Trend: %49.6 isabet · ort -3 bps · n=2309 (bağımsız 243, alt sınır %48)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %52.1 isabet · ort +30 bps · n=2520 (bağımsız 117, alt sınır %42)
  - Hep AL: %48.4 isabet · ort -26 bps · n=2520 (bağımsız 117, alt sınır %44) · Trend: %46.2 isabet · ort -7 bps · n=2348 (bağımsız 117, alt sınır %34)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### SPX
- 24s Model: %49.3 isabet · ort -0 bps · n=2088 (bağımsız 215, alt sınır %44)
  - Hep AL: %50.6 isabet · ort +0 bps · n=2088 (bağımsız 215, alt sınır %45) · Trend: %49.6 isabet · ort -5 bps · n=1846 (bağımsız 213, alt sınır %46)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %48.2 isabet · ort +8 bps · n=2121 (bağımsız 104, alt sınır %34)
  - Hep AL: %51.9 isabet · ort -7 bps · n=2121 (bağımsız 104, alt sınır %51) · Trend: %46.2 isabet · ort -5 bps · n=1878 (bağımsız 104, alt sınır %37)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### XAG
- 24s Model: %43.0 isabet · ort -13 bps · n=2160 (bağımsız 214, alt sınır %36)
  - Hep AL: %57.2 isabet · ort +14 bps · n=2160 (bağımsız 214, alt sınır %53) · Trend: %50.9 isabet · ort +15 bps · n=1997 (bağımsız 212, alt sınır %42)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %44.8 isabet · ort -14 bps · n=2178 (bağımsız 99, alt sınır %35)
  - Hep AL: %56.1 isabet · ort +19 bps · n=2178 (bağımsız 99, alt sınır %49) · Trend: %53.1 isabet · ort +54 bps · n=2011 (bağımsız 99, alt sınır %51)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### XAU
- 24s Model: %46.8 isabet · ort -6 bps · n=1730 (bağımsız 188, alt sınır %39)
  - Hep AL: %54.3 isabet · ort +9 bps · n=1730 (bağımsız 188, alt sınır %51) · Trend: %49.9 isabet · ort -1 bps · n=1603 (bağımsız 183, alt sınır %45)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %43.0 isabet · ort -34 bps · n=1748 (bağımsız 103, alt sınır %41)
  - Hep AL: %56.4 isabet · ort +32 bps · n=1748 (bağımsız 103, alt sınır %46) · Trend: %50.3 isabet · ort +5 bps · n=1619 (bağımsız 102, alt sınır %38)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

## Rejim bazında (Model)
- Rejim 1: 24s %46.6 isabet · ort +33 bps · n=844 (bağımsız 95, alt sınır %37) · 72s %48.7 isabet · ort +21 bps · n=856 (bağımsız 54, alt sınır %34)
- Rejim 2: 24s %47.8 isabet · ort +11 bps · n=6504 (bağımsız 705, alt sınır %44) · 72s %49.7 isabet · ort +52 bps · n=6470 (bağımsız 365, alt sınır %42)
- Rejim 3: 24s %49.2 isabet · ort +1 bps · n=6910 (bağımsız 711, alt sınır %45) · 72s %48.7 isabet · ort -7 bps · n=6986 (bağımsız 330, alt sınır %43)
- Rejim 4: 24s %36.2 isabet · ort -88 bps · n=456 (bağımsız 64, alt sınır %27) · 72s %41.0 isabet · ort -72 bps · n=459 (bağımsız 44, alt sınır %28)
- Rejim REJIMSIZ_GECIS: 24s %50.0 isabet · ort -8 bps · n=384 (bağımsız 44, alt sınır %38) · 72s %50.4 isabet · ort +11 bps · n=391 (bağımsız 25, alt sınır %29) ⚠️az bağımsız örnek

## Veri sağlığı (faktör bazında erişilebilirlik)
Aşağıdaki faktörler son döngülerin önemli kısmında **veri alamadı** ve skora katılmadı:
- BTC|Funding baskısı proxy (likidasyon değil): %0 erişilebilir
- BTC|OKX/Bybit Spot & Vadeli Taker Akışı: %0 erişilebilir
- BTC|Taker/Funding/NDL bileşik proxy: %0 erişilebilir
- BTC|Türev Fonlama Oranı (Kaldıraç Riski): %0 erişilebilir
- ETH|Canlı ETH Fonlama Oranı (Funding Riski): %0 erişilebilir
- ETH|Funding baskısı proxy (likidasyon değil): %0 erişilebilir
- ETH|OKX/Bybit ETH Taker Alış Akışı: %0 erişilebilir
- ETH|Taker/Funding/NDL bileşik proxy: %0 erişilebilir
- BTC|Küresel Likidite İştahı (HYG/LQD): %7 erişilebilir
- ETH|Kurumsal Kredi & Likidite: %7 erişilebilir
- NQ|Kredi Piyasası Gücü (HYG/LQD): %7 erişilebilir
- SPX|HYG/LQD Kredi Gücü & İştahı: %7 erişilebilir
- XAG|Küresel Kredi & Sanayi İştahı: %7 erişilebilir
- XAG|🥇 Altın Çapa / Beta (Adaptif): %69 erişilebilir
- XAU|Altın Hızlı 2H/16H Anlık İvme: %79 erişilebilir

## Tarihsel tekrar oynatma (walk-forward) — kapsam ve sınırlar
- Dönem: 2025-01-17 21:00:00+00:00 → 2026-12-18 21:00:00+00:00 · adım: 2.0 saat · döngü: 8401 · hata: 0
- Sistem her an için SADECE o ana kadar var olan veriyle, canlı arka plan döngüsünün birebir aynısıyla çalıştırıldı (saat dondurularak).
- Tüm adaptif hafızalar dönem başında sıfırdan başladı ve sadece geçmişten öğrendi.
- ⚠️ OKX/Bybit taker akışı & fonlama oranı geçmişi olmadığı için BTC/ETH'de bu öncü faktörler replay'de yok (tutucu yanlılık).
- ⚠️ FRED serileri güncel vintage ile kullanıldı (piyasa serileri nadiren revize edilir).

## 🤖 Kendini optimize eden model (walk-forward, örneklem dışı)
Her varlık için 8 aday model (ridge + rejim sapmaları, ridge (rejimsiz), ekonomik işaret korumalı, eşit ağırlık (öğrenmesiz) × ufuk [24, 72]) yalnız o güne kadarki veriyle eğitilip hiç görülmemiş veride sınandı; eğitim ile test arasında ufuk kadar ambargo var.
**Canlıya alma kuralı:** en iyi adayın t(IC) ≥ 2.73 (en iyiyi seçmenin şans payı düzeltilmiş eşik), isabet ≥ Hep AL ve ortalama getiri > 0. Sağlamayan varlıkta sinyal **bilgi amaçlı (KANITSIZ)** gösterilir, işleme giriş izni verilmez.

| Varlık | Durum | En iyi aday | IC | t | Öğrenilmiş | Eski model | Hep AL | Trend |
|---|---|---|---|---|---|---|---|---|
| BTC | ⛔ kanıt yok | eşit ağırlık (öğrenmesiz), 72s | +0.053 | +0.8 | %51.8 / +35bps | %53.9 / +54bps | %48.8 / -31bps | %47.7 / +4bps |
| ETH | ⛔ kanıt yok | eşit ağırlık (öğrenmesiz), 72s | +0.029 | +0.4 | %49.8 / +37bps | %49.4 / +19bps | %49.4 / -5bps | %47.1 / +0bps |
| NQ | ⛔ kanıt yok | ekonomik işaret korumalı, 24s | +0.022 | +0.5 | %49.4 / +1bps | %50.5 / +4bps | %55.2 / +8bps | %49.6 / -4bps |
| SPX | ⛔ kanıt yok | ekonomik işaret korumalı, 72s | +0.004 | +0.1 | %51.3 / +0bps | %50.6 / +7bps | %57.9 / +15bps | %49.9 / -5bps |
| XAG | ⛔ kanıt yok | ridge (rejimsiz), 72s | +0.190 | +2.7 | %57.7 / +49bps | %46.3 / -5bps | %53.7 / +14bps | %47.0 / -12bps |
| XAU | ⛔ kanıt yok | ridge + rejim sapmaları, 72s | +0.026 | +0.4 | %51.1 / +2bps | %49.7 / -3bps | %52.3 / +5bps | %48.9 / +2bps |

**Tüm adaylar (t değeri):**
- **BTC**: ridge + rejim sapmaları/24s -0.4, ridge (rejimsiz)/24s -0.1, ekonomik işaret korumalı/24s +0.2, eşit ağırlık (öğrenmesiz)/24s +0.2, ridge + rejim sapmaları/72s -0.8, ridge (rejimsiz)/72s -1.1, ekonomik işaret korumalı/72s -0.3, eşit ağırlık (öğrenmesiz)/72s +0.8
- **ETH**: ridge + rejim sapmaları/24s -0.4, ridge (rejimsiz)/24s +0.1, ekonomik işaret korumalı/24s -0.1, eşit ağırlık (öğrenmesiz)/24s -0.0, ridge + rejim sapmaları/72s -0.6, ridge (rejimsiz)/72s -0.4, ekonomik işaret korumalı/72s +0.1, eşit ağırlık (öğrenmesiz)/72s +0.4
- **NQ**: ridge + rejim sapmaları/24s -0.2, ridge (rejimsiz)/24s +0.2, ekonomik işaret korumalı/24s +0.5, eşit ağırlık (öğrenmesiz)/24s -0.4, ridge + rejim sapmaları/72s +0.0, ridge (rejimsiz)/72s +0.1, ekonomik işaret korumalı/72s +0.4, eşit ağırlık (öğrenmesiz)/72s +0.1
- **SPX**: ridge + rejim sapmaları/24s -0.5, ridge (rejimsiz)/24s -0.6, ekonomik işaret korumalı/24s -0.1, eşit ağırlık (öğrenmesiz)/24s -0.8, ridge + rejim sapmaları/72s -0.8, ridge (rejimsiz)/72s +0.0, ekonomik işaret korumalı/72s +0.1, eşit ağırlık (öğrenmesiz)/72s +0.1
- **XAG**: ridge + rejim sapmaları/24s +0.5, ridge (rejimsiz)/24s +1.8, ekonomik işaret korumalı/24s +0.1, eşit ağırlık (öğrenmesiz)/24s -0.8, ridge + rejim sapmaları/72s +1.1, ridge (rejimsiz)/72s +2.7, ekonomik işaret korumalı/72s +0.1, eşit ağırlık (öğrenmesiz)/72s -0.5
- **XAU**: ridge + rejim sapmaları/24s +0.2, ridge (rejimsiz)/24s -0.2, ekonomik işaret korumalı/24s -1.8, eşit ağırlık (öğrenmesiz)/24s -0.7, ridge + rejim sapmaları/72s +0.4, ridge (rejimsiz)/72s -0.1, ekonomik işaret korumalı/72s -0.5, eşit ağırlık (öğrenmesiz)/72s -0.8

## ⏱️ Kısa Vade Yön — sonraki 4 saatlik mum tahmini (walk-forward, örneklem dışı)
Kısa vade tahmini = model (çok faktörlü) + fiyat itkisi. Varsayılan ağırlık 70/30; öğrenilmiş ağırlık yalnız t ≥ 2 ve isabet ≥ 70/30 ise canlıya alınır.

| Varlık | Durum | Öğrenilmiş model/fiyat | IC | t | Öğrenilmiş | 70/30 | Yalnız fiyat | Hep AL |
|---|---|---|---|---|---|---|---|---|
| BTC | 70/30 | 1.0/0.0 | -0.026 | -1.6 | %48.4 | %50.2 | %48.0 | %49.9 |
| ETH | 70/30 | 0.4856/0.5144 | -0.045 | -2.7 | %48.1 | %48.8 | %48.3 | %51.1 |
| NQ | 70/30 | None/None | -0.016 | -0.9 | %49.6 | %48.1 | %50.1 | %53.6 |
| SPX | 70/30 | 0.0/1.0 | +0.001 | +0.0 | %50.7 | %48.9 | %50.7 | %53.0 |
| XAG | 70/30 | None/None | -0.019 | -1.1 | %48.7 | %47.5 | %48.3 | %50.8 |
| XAU | 70/30 | 1.0/0.0 | -0.002 | -0.1 | %49.8 | %50.2 | %49.6 | %50.3 |

## Faktör bilgi katsayısı (IC) — hangi faktör gerçekten öncü?
IC = faktörün (işareti düzeltilmiş) değeri ile sonraki getirinin sıra korelasyonu. **+0,03 ve üzeri** kurumsal ölçekte anlamlı kabul edilir; negatif IC = faktör ters çalışıyor. t = IC·√(bağımsız örnek); |t| ≥ 2 istatistiksel olarak güvenilir.

### BTC
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| Fed Net Dolar Likiditesi (NDL) | A | +0.053 | +0.092 | +1.4 | 8372 | +0.019 +0.118 -0.034 | 〰️ kararsız |
| BTC/ETH göreli fiyat gücü | E | +0.062 | +0.071 | +1.1 | 8372 | +0.140 +0.039 +0.013 | 〰️ kararsız |
| DXY Dolar Likidite Baskısı | A | +0.013 | +0.039 | +0.6 | 8372 | +0.054 -0.043 +0.017 | 〰️ kararsız |
| Reel Getiri Baskısı (TIP) | B | +0.008 | +0.030 | +0.5 | 8372 | +0.004 +0.002 +0.001 | 〰️ kararsız |
| USD/JPY Carry & Risk-On Likiditesi | A | +0.001 | +0.011 | +0.2 | 8372 | -0.019 +0.077 -0.060 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | +0.009 | +0.009 | +0.1 | 8372 | +0.043 +0.017 -0.028 | 〰️ kararsız |
| Küresel Likidite İştahı (HYG/LQD) | C | +0.046 | +0.008 | +0.1 | 760 | -0.029 +0.055 +0.118 | 〰️ kararsız |
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | -0.007 | -0.015 | -0.2 | 8372 | -0.055 -0.050 -0.027 | ⛔ 3/3 TERS (rol: durum?) |
| Geleneksel Bankacılık Kaçışı (KRE Ters) | C | +0.000 | -0.023 | -0.3 | 8372 | +0.006 +0.045 -0.047 | 〰️ kararsız |
| TLT Küresel Tahvil Likidite Baskısı | B | -0.057 | -0.035 | -0.5 | 8372 | -0.135 +0.012 -0.053 | 〰️ kararsız |
| Sistemik Volatilite Baskısı | C | -0.060 | -0.037 | -0.6 | 8372 | -0.083 -0.059 -0.032 | ⛔ 3/3 TERS (rol: durum?) |
| BTC 4H Anlık Fiyat İvmesi | E | -0.019 | -0.044 | -0.7 | 8351 | -0.057 -0.019 +0.016 | 〰️ kararsız |

### ETH
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| Fed Net Dolar Likiditesi (NDL) | A | +0.046 | +0.073 | +1.1 | 8372 | -0.055 +0.080 -0.008 | 〰️ kararsız |
| DXY Dolar Likidite Baskısı | A | +0.004 | +0.048 | +0.7 | 8372 | +0.031 -0.029 -0.001 | 〰️ kararsız |
| Reel Getiri Baskısı (TIP) | B | -0.005 | +0.030 | +0.5 | 8372 | -0.044 +0.006 +0.009 | 〰️ kararsız |
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | +0.008 | +0.022 | +0.3 | 8372 | +0.036 -0.074 -0.001 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | +0.019 | +0.012 | +0.2 | 8372 | +0.026 +0.007 +0.026 | 〰️ kararsız |
| Kurumsal Kredi & Likidite | C | +0.033 | +0.006 | +0.1 | 760 | -0.040 -0.004 +0.171 | 〰️ kararsız |
| USD/JPY Carry Likiditesi | A | -0.005 | -0.001 | -0.0 | 8372 | +0.001 +0.056 -0.081 | 〰️ kararsız |
| ⚡ Bitcoin İtici Gücü (BTC Beta) | E | -0.005 | -0.011 | -0.2 | 8351 | -0.028 +0.000 +0.012 | 〰️ kararsız |
| Sistemik Volatilite Baskısı | C | -0.034 | -0.023 | -0.4 | 8372 | -0.006 -0.078 -0.018 | 〰️ kararsız |
| TLT Likidite Baskısı | B | -0.057 | -0.051 | -0.8 | 8372 | -0.123 +0.007 -0.054 | 〰️ kararsız |
| ETH 4H Anlık Fiyat İvmesi | E | -0.021 | -0.051 | -0.8 | 8347 | -0.032 -0.023 -0.011 | 〰️ kararsız |
| ETH/BTC Göreceli Güç (Risk İştahı) | E | -0.065 | -0.098 | -1.5 | 8372 | -0.080 -0.076 -0.033 | ⛔ 3/3 TERS (rol: durum?) |

### NQ
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| 🔮 CBOE SKEW Kuyruk Riski Fiyatlaması (Öncü) | E | +0.064 | +0.107 | +1.6 | 8328 | +0.034 -0.036 +0.184 | 〰️ kararsız |
| ARKK/QQQ Yüksek Beta Spekülasyon | E | +0.048 | +0.087 | +1.3 | 8328 | +0.041 +0.068 +0.042 | ✅ 3/3 kararlı |
| Finansal Sistem Likidite Stresi (KRE) | C | +0.032 | +0.075 | +1.2 | 8328 | +0.090 +0.035 -0.031 | 〰️ kararsız |
| Fed Net Dolar Likiditesi (NDL) | A | +0.022 | +0.058 | +0.9 | 8328 | -0.039 +0.107 +0.023 | 〰️ kararsız |
| Teknoloji Değerleme / Reel Getiri Baskısı | B | +0.007 | +0.035 | +0.5 | 8328 | +0.017 +0.095 -0.063 | 〰️ kararsız |
| Petrol / Enerji Baskısı | D | +0.012 | +0.029 | +0.4 | 8328 | +0.017 -0.001 +0.014 | 〰️ kararsız |
| XLU/QQQ Kurumsal Defansif Kaçış | E | -0.021 | +0.024 | +0.4 | 8328 | -0.063 -0.054 +0.051 | 〰️ kararsız |
| SMH/QQQ proxy (tekrar) | E | +0.031 | +0.020 | +0.3 | 8328 | -0.017 -0.031 +0.127 | 〰️ kararsız |
| DXY Dolar Likidite Sıkışması | A | +0.014 | +0.017 | +0.3 | 8328 | +0.034 +0.019 -0.022 | 〰️ kararsız |
| 🔮 VXN/VIX Teknoloji Volatilite Primi (Öncü) | E | -0.021 | +0.014 | +0.2 | 8328 | -0.008 -0.000 -0.043 | 〰️ kararsız |
| USD/JPY Carry Tasfiye Riski | A | -0.007 | +0.005 | +0.1 | 8328 | +0.016 -0.064 +0.030 | 〰️ kararsız |
| Kredi Piyasası Gücü (HYG/LQD) | C | +0.075 | -0.006 | -0.1 | 739 | +0.047 +0.099 +0.100 | ✅ 3/3 kararlı |
| SMH Çip / AI Sektör İvmesi | E | +0.004 | -0.006 | -0.1 | 8328 | -0.024 -0.058 +0.086 | 〰️ kararsız |
| 🎯 NQ/SPX Adaptif Ayrışma (Rezidüel) | E | -0.015 | -0.019 | -0.3 | 8328 | -0.064 -0.024 +0.043 | 〰️ kararsız |
| NQ 4H Anlık Fiyat Hızı | E | -0.029 | -0.020 | -0.3 | 6685 | -0.061 -0.014 -0.017 | 〰️ kararsız |
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | -0.028 | -0.048 | -0.7 | 8328 | -0.039 -0.014 -0.038 | 〰️ kararsız |
| TLT Tahvil Süre Duyarlılığı | B | -0.020 | -0.049 | -0.7 | 8328 | -0.061 +0.092 -0.088 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | -0.028 | -0.052 | -0.8 | 8328 | +0.018 -0.030 -0.066 | 〰️ kararsız |
| VIX Vade Eğrisi & Gamma Stresi | C | -0.115 | -0.061 | -0.8 | 991 | — — — | — |
| Teknoloji Volatilite Baskısı | C | -0.059 | -0.064 | -1.0 | 8328 | -0.026 -0.058 -0.086 | ⛔ 3/3 TERS (rol: durum?) |
| ⚖️ Volatilite Hedefli Fon Akışı (Tahmini) | C | -0.051 | -0.064 | -1.0 | 8328 | -0.002 -0.075 -0.094 | 〰️ kararsız |
| 🔮 VIX Vade Yapısı Öncü Sinyali (Backwardation/Contango) | E | -0.092 | -0.109 | -1.7 | 8328 | -0.048 -0.116 -0.106 | ⛔ 3/3 TERS (rol: durum?) |

### SPX
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| 🔮 CBOE SKEW Kuyruk Riski Fiyatlaması (Öncü) | E | +0.047 | +0.095 | +1.5 | 8328 | +0.019 -0.029 +0.144 | 〰️ kararsız |
| KRE/SPY Bölgesel Bankacılık Likiditesi | C | +0.019 | +0.078 | +1.2 | 8328 | +0.066 +0.031 -0.049 | 〰️ kararsız |
| Fed Net Dolar Likiditesi (NDL) | A | +0.030 | +0.075 | +1.1 | 8328 | -0.037 +0.089 +0.042 | 〰️ kararsız |
| VIX/VIX3M Dealer Gamma & Vade Eğrisi | C | -0.042 | +0.059 | +0.8 | 991 | — — — | — |
| XLU/SPY Kurumsal Defansif Kaçış | E | +0.004 | +0.044 | +0.7 | 8328 | -0.044 -0.031 +0.091 | 〰️ kararsız |
| 10Y Reel Faiz Değerleme Baskısı | B | +0.001 | +0.031 | +0.5 | 8328 | +0.016 +0.105 -0.098 | 〰️ kararsız |
| 🎯 SPX/NQ Adaptif Ayrışma (Rezidüel) | E | +0.017 | +0.023 | +0.4 | 8328 | +0.066 +0.006 -0.029 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | +0.023 | +0.022 | +0.3 | 8328 | +0.061 +0.039 -0.029 | 〰️ kararsız |
| DXY Kısa Vade Dolar Baskısı | A | +0.017 | +0.021 | +0.3 | 8328 | +0.032 +0.018 -0.012 | 〰️ kararsız |
| USD/JPY Carry & Küresel Likidite | A | -0.012 | +0.014 | +0.2 | 8328 | +0.001 -0.064 +0.038 | 〰️ kararsız |
| Petrol / Ticaret (IYT) Şoku | D | +0.010 | +0.012 | +0.2 | 8328 | +0.034 +0.001 -0.013 | 〰️ kararsız |
| XLY/XLP Tüketici Talebi & Büyüme | E | -0.011 | -0.007 | -0.1 | 8328 | +0.006 -0.067 +0.023 | 〰️ kararsız |
| RSP/SPY Piyasa Katılım Genişliği | E | +0.003 | -0.008 | -0.1 | 8328 | -0.052 +0.040 +0.018 | 〰️ kararsız |
| SMH Çip / AI Sektör İvmesi | E | +0.002 | -0.022 | -0.3 | 8328 | -0.028 -0.059 +0.095 | 〰️ kararsız |
| HYG/LQD Kredi Gücü & İştahı | C | +0.053 | -0.023 | -0.3 | 739 | +0.003 +0.080 +0.091 | 〰️ kararsız |
| ES 4H Anlık Fiyat Hızı | E | -0.042 | -0.036 | -0.5 | 6636 | -0.062 -0.006 -0.058 | 〰️ kararsız |
| TLT/SHY Uzun Vade Tahvil Süre Riski | B | -0.026 | -0.052 | -0.8 | 8328 | -0.054 +0.123 -0.148 | 〰️ kararsız |
| VIX Opsiyon Korku Primi | C | -0.049 | -0.059 | -0.9 | 8328 | -0.020 -0.064 -0.064 | ⛔ 3/3 TERS (rol: durum?) |
| ⚖️ Volatilite Hedefli Fon Akışı (Tahmini) | C | -0.043 | -0.073 | -1.1 | 8328 | +0.035 -0.095 -0.078 | 〰️ kararsız |
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | -0.046 | -0.092 | -1.4 | 8328 | -0.030 -0.043 -0.084 | ⛔ 3/3 TERS (rol: durum?) |
| 🔮 VIX Vade Yapısı Öncü Sinyali (Backwardation/Contango) | E | -0.076 | -0.110 | -1.7 | 8328 | -0.023 -0.109 -0.094 | ⛔ 3/3 TERS (rol: durum?) |

### XAG
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | +0.084 | +0.115 | +1.8 | 8326 | -0.160 +0.114 +0.002 | 〰️ kararsız |
| Gümüş / Bakır Sanayi Rotasyonu | D | -0.016 | +0.051 | +0.8 | 8326 | -0.040 +0.026 -0.080 | 〰️ kararsız |
| 🥈 Gümüş Parasal Yakalama & Değerleme İvmesi | E | +0.020 | +0.038 | +0.6 | 8326 | +0.003 +0.056 -0.032 | 〰️ kararsız |
| 10Y Reel Faiz Baskısı (TIP) | B | +0.009 | +0.029 | +0.4 | 8326 | -0.045 -0.001 +0.061 | 〰️ kararsız |
| Gümüş 4H/24H Trend İvmesi | E | -0.010 | +0.023 | +0.4 | 6729 | -0.005 -0.030 -0.008 | 〰️ kararsız |
| USD Gücü & Dolar Baskısı | A | -0.011 | +0.021 | +0.3 | 8326 | -0.006 +0.004 -0.044 | 〰️ kararsız |
| Fed Net Dolar Likiditesi (NDL) | A | -0.009 | +0.018 | +0.3 | 8326 | -0.010 -0.063 -0.036 | 〰️ kararsız |
| 🥇 Altın Çapa / Beta (Adaptif) | E | -0.019 | +0.013 | +0.2 | 6735 | -0.063 -0.026 -0.003 | 〰️ kararsız |
| Küresel Kredi & Sanayi İştahı | C | +0.025 | -0.015 | -0.2 | 739 | +0.068 -0.037 +0.088 | 〰️ kararsız |
| Bakır/Altın Sanayi Talebi | D | +0.018 | -0.020 | -0.3 | 8326 | +0.052 -0.014 +0.044 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | +0.009 | -0.030 | -0.5 | 8326 | +0.034 -0.009 +0.038 | 〰️ kararsız |
| TLT Tahvil Getiri Baskısı | B | -0.039 | -0.030 | -0.5 | 8326 | -0.156 +0.041 -0.024 | 〰️ kararsız |
| 🎯 XAU/XAG Adaptif Ayrışma (Rezidüel) | E | -0.003 | -0.043 | -0.7 | 8326 | -0.001 +0.019 -0.028 | 〰️ kararsız |
| Enflasyon Beklenti Kalkanı | B | -0.057 | -0.074 | -1.1 | 8326 | -0.028 -0.152 -0.011 | 〰️ kararsız |
| 🔮 GVZ Çapraz-Volatilite Rejimi (Öncü) | E | -0.074 | -0.078 | -1.2 | 8326 | +0.038 -0.016 -0.106 | 〰️ kararsız |
| 🔮 VXSLV Opsiyon Volatilite Primi (Öncü) | E | -0.106 | -0.140 | -2.1 | 8326 | +0.014 -0.089 -0.069 | 〰️ kararsız |

### XAU
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | +0.078 | +0.091 | +1.4 | 8327 | -0.084 +0.085 -0.056 | 〰️ kararsız |
| Dolar Rezerv / Net Likidite İvmesi | A | +0.040 | +0.059 | +0.9 | 8327 | +0.014 +0.007 -0.052 | 〰️ kararsız |
| Bakır/Altın Sanayi Döngüsü | D | +0.027 | +0.052 | +0.8 | 8327 | +0.035 +0.038 -0.012 | 〰️ kararsız |
| 10Y Reel Faiz (TIPS Ters Oran) | B | +0.027 | +0.042 | +0.6 | 8327 | +0.016 -0.008 +0.047 | 〰️ kararsız |
| Jeopolitik & Güvenli Liman | C | +0.032 | +0.023 | +0.3 | 8327 | +0.005 -0.034 +0.096 | 〰️ kararsız |
| Altın Hızlı 2H/16H Anlık İvme | E | -0.010 | +0.007 | +0.1 | 7330 | -0.027 -0.014 -0.019 | 〰️ kararsız |
| 🥇 DXY/Tahvil Öncü Altın İmpulsu | E | +0.004 | +0.006 | +0.1 | 8327 | +0.024 +0.008 -0.012 | 〰️ kararsız |
| DXY Spot Dolar Baskısı | A | -0.015 | -0.002 | -0.0 | 8327 | -0.012 +0.002 -0.062 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | +0.004 | -0.008 | -0.1 | 8327 | -0.032 +0.024 +0.022 | 〰️ kararsız |
| 🏛️ Merkez Bankası & Jeopolitik Rezerv Talebi | E | -0.024 | -0.013 | -0.2 | 8327 | -0.001 -0.030 -0.057 | 〰️ kararsız |
| TLT Uzun Vade Tahvil Gücü | B | -0.042 | -0.016 | -0.2 | 8327 | -0.116 +0.020 -0.046 | 〰️ kararsız |
| Altın / Petrol Şoku (Stagflasyon) | D | -0.028 | -0.019 | -0.3 | 8327 | +0.000 +0.025 -0.126 | 〰️ kararsız |
| Bankacılık Güven Krizi Primi (KRE) | C | +0.016 | -0.019 | -0.3 | 8327 | -0.021 +0.031 +0.044 | 〰️ kararsız |
| Enflasyon Beklenti Kalkanı | B | -0.023 | -0.028 | -0.4 | 8327 | +0.063 -0.101 -0.037 | 〰️ kararsız |
| 🔮 GVZ Opsiyon Volatilite Primi (Öncü) | E | -0.045 | -0.036 | -0.6 | 8327 | +0.079 -0.019 -0.080 | 〰️ kararsız |
| Altın/Gümüş Rasyosu (GSR) | D | -0.013 | -0.051 | -0.8 | 8327 | +0.053 -0.104 +0.034 | 〰️ kararsız |

