# 🧪 Tarihsel Doğrulama Raporu (walk-forward, zaman-noktası doğru)

_Son güncelleme: 2026-12-05T17:50:33.459680+00:00 · döngü: 8401 · kayıt: 39776 (notlanan: 39768)_

Bu sayfa sistemin **yayınladığı nihai sinyalleri** gerçekleşen fiyatla notlar. Model bu sayfadan öğrenmez; sadece hakemdir. Bir satırın güvenilir olması için en az **30** bağımsız (çakışmayan) örnek gerekir.

**Nasıl okunur:** *isabet* = yön doğru tahmin oranı · *ort bps* = sinyal yönünde ortalama getiri (1 bps = %0,01) · *alt sınır* = %95 güvenle gerçek isabetin en az bu kadar olduğu değer. Model, **Hep AL** ve **Trend takibi** (fiyatın gidişine bakan reaktif yöntem) ile AYNI anlarda karşılaştırılır.

⚠️ Eski as-of ölçüm yaklaşımı; kesin ufuk, eşleşmiş kanıt veya işlem performansı değildir.
Güncel bileşen kanıtı: component_research_report.json. Pooled alt sınırlar istatistiksel üstünlük kanıtı değildir.

## Genel
### 4 saat sonrası
- **Model:** %48.6 isabet · ort +1 bps · n=14875 (bağımsız 7591, alt sınır %48)
- Hep AL: %51.3 isabet · ort -1 bps · n=14875 (bağımsız 7591, alt sınır %50)
- Trend takibi: %49.7 isabet · ort +2 bps · n=13782 (bağımsız 7209, alt sınır %49)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 24 saat sonrası
- **Model:** %48.3 isabet · ort +8 bps · n=14855 (bağımsız 1492, alt sınır %46)
- Hep AL: %51.7 isabet · ort -8 bps · n=14855 (bağımsız 1492, alt sınır %51)
- Trend takibi: %49.2 isabet · ort +10 bps · n=13770 (bağımsız 1467, alt sınır %48)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 72 saat sonrası
- **Model:** %49.0 isabet · ort +16 bps · n=14865 (bağımsız 694, alt sınır %45)
- Hep AL: %50.9 isabet · ort -17 bps · n=14865 (bağımsız 694, alt sınır %49)
- Trend takibi: %49.7 isabet · ort +26 bps · n=13775 (bağımsız 690, alt sınır %45)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 120 saat sonrası
- **Model:** %49.1 isabet · ort +17 bps · n=14780 (bağımsız 459, alt sınır %48)
- Hep AL: %51.1 isabet · ort -18 bps · n=14780 (bağımsız 459, alt sınır %45)
- Trend takibi: %50.6 isabet · ort +45 bps · n=13702 (bağımsız 457, alt sınır %49)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

## Varlık bazında (24 saat ve 72 saat)
### BTC
- 24s Model: %49.2 isabet · ort +13 bps · n=3210 (bağımsız 309, alt sınır %46)
  - Hep AL: %50.8 isabet · ort -13 bps · n=3210 (bağımsız 309, alt sınır %45) · Trend: %48.6 isabet · ort +14 bps · n=3033 (bağımsız 304, alt sınır %46)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %50.9 isabet · ort +28 bps · n=3186 (bağımsız 132, alt sınır %42)
  - Hep AL: %48.9 isabet · ort -28 bps · n=3186 (bağımsız 132, alt sınır %43) · Trend: %50.6 isabet · ort +35 bps · n=3010 (bağımsız 132, alt sınır %44)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### ETH
- 24s Model: %48.9 isabet · ort +22 bps · n=3489 (bağımsız 337, alt sınır %44)
  - Hep AL: %51.0 isabet · ort -21 bps · n=3489 (bağımsız 337, alt sınır %47) · Trend: %49.4 isabet · ort +33 bps · n=3253 (bağımsız 331, alt sınır %47)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %50.9 isabet · ort +42 bps · n=3465 (bağımsız 141, alt sınır %44)
  - Hep AL: %49.0 isabet · ort -47 bps · n=3465 (bağımsız 141, alt sınır %43) · Trend: %49.9 isabet · ort +43 bps · n=3230 (bağımsız 139, alt sınır %46)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### NQ
- 24s Model: %50.6 isabet · ort +10 bps · n=2521 (bağımsız 249, alt sınır %42)
  - Hep AL: %50.0 isabet · ort -7 bps · n=2521 (bağımsız 249, alt sınır %49) · Trend: %49.6 isabet · ort -3 bps · n=2341 (bağımsız 247, alt sınır %49)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %51.5 isabet · ort +26 bps · n=2536 (bağımsız 118, alt sınır %43)
  - Hep AL: %48.9 isabet · ort -23 bps · n=2536 (bağımsız 118, alt sınır %43) · Trend: %46.1 isabet · ort -6 bps · n=2356 (bağımsız 118, alt sınır %36)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### SPX
- 24s Model: %48.6 isabet · ort -1 bps · n=2100 (bağımsız 217, alt sınır %43)
  - Hep AL: %51.3 isabet · ort +1 bps · n=2100 (bağımsız 217, alt sınır %46) · Trend: %50.0 isabet · ort -5 bps · n=1865 (bağımsız 214, alt sınır %46)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %47.7 isabet · ort +6 bps · n=2114 (bağımsız 105, alt sınır %33)
  - Hep AL: %52.4 isabet · ort -5 bps · n=2114 (bağımsız 105, alt sınır %51) · Trend: %46.1 isabet · ort -5 bps · n=1877 (bağımsız 105, alt sınır %36)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### XAG
- 24s Model: %44.0 isabet · ort -3 bps · n=1809 (bağımsız 192, alt sınır %36)
  - Hep AL: %54.2 isabet · ort -2 bps · n=1809 (bağımsız 192, alt sınır %52) · Trend: %47.7 isabet · ort +1 bps · n=1681 (bağımsız 188, alt sınır %37)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %44.6 isabet · ort -14 bps · n=1818 (bağımsız 94, alt sınır %32)
  - Hep AL: %54.6 isabet · ort +11 bps · n=1818 (bağımsız 94, alt sınır %47) · Trend: %55.1 isabet · ort +74 bps · n=1686 (bağımsız 93, alt sınır %43)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### XAU
- 24s Model: %45.8 isabet · ort -7 bps · n=1726 (bağımsız 188, alt sınır %41)
  - Hep AL: %54.8 isabet · ort +10 bps · n=1726 (bağımsız 188, alt sınır %50) · Trend: %49.8 isabet · ort -1 bps · n=1597 (bağımsız 183, alt sınır %44)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.
- 72s Model: %44.4 isabet · ort -28 bps · n=1746 (bağımsız 104, alt sınır %43)
  - Hep AL: %55.8 isabet · ort +27 bps · n=1746 (bağımsız 104, alt sınır %44) · Trend: %51.2 isabet · ort +8 bps · n=1616 (bağımsız 103, alt sınır %38)
  - Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

## Rejim bazında (Model)
- Rejim 1: 24s %46.0 isabet · ort +30 bps · n=807 (bağımsız 91, alt sınır %38) · 72s %49.0 isabet · ort +20 bps · n=819 (bağımsız 50, alt sınır %33)
- Rejim 2: 24s %48.6 isabet · ort +20 bps · n=6339 (bağımsız 689, alt sınır %46) · 72s %50.5 isabet · ort +63 bps · n=6390 (bağımsız 362, alt sınır %43)
- Rejim 3: 24s %49.1 isabet · ort +1 bps · n=6722 (bağımsız 699, alt sınır %45) · 72s %48.5 isabet · ort -20 bps · n=6655 (bağımsız 323, alt sınır %44)
- Rejim 4: 24s %36.7 isabet · ort -84 bps · n=471 (bağımsız 64, alt sınır %27) · 72s %40.9 isabet · ort -65 bps · n=474 (bağımsız 44, alt sınır %26)
- Rejim REJIMSIZ_GECIS: 24s %47.7 isabet · ort +22 bps · n=516 (bağımsız 58, alt sınır %44) · 72s %45.2 isabet · ort -23 bps · n=527 (bağımsız 33, alt sınır %29)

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
- XAG|🔮 VXSLV Opsiyon Volatilite Primi (Öncü): %0 erişilebilir
- BTC|Küresel Likidite İştahı (HYG/LQD): %6 erişilebilir
- ETH|Kurumsal Kredi & Likidite: %6 erişilebilir
- NQ|Kredi Piyasası Gücü (HYG/LQD): %6 erişilebilir
- SPX|HYG/LQD Kredi Gücü & İştahı: %6 erişilebilir
- XAG|Küresel Kredi & Sanayi İştahı: %6 erişilebilir
- XAG|🥇 Altın Çapa / Beta (Adaptif): %59 erişilebilir
- NQ|VIX Vade Eğrisi & Gamma Stresi: %63 erişilebilir
- SPX|VIX/VIX3M Dealer Gamma & Vade Eğrisi: %63 erişilebilir
- SPX|ES 4H Anlık Fiyat Hızı: %68 erişilebilir
- XAU|Altın Hızlı 2H/16H Anlık İvme: %68 erişilebilir
- NQ|NQ 4H Anlık Fiyat Hızı: %69 erişilebilir
- XAG|Gümüş 4H/24H Trend İvmesi: %69 erişilebilir

## Tarihsel tekrar oynatma (walk-forward) — kapsam ve sınırlar
- Dönem: 2025-01-03 21:00:00+00:00 → 2026-12-04 21:00:00+00:00 · adım: 2.0 saat · döngü: 8401 · hata: 0
- Sistem her an için SADECE o ana kadar var olan veriyle, canlı arka plan döngüsünün birebir aynısıyla çalıştırıldı (saat dondurularak).
- Tüm adaptif hafızalar dönem başında sıfırdan başladı ve sadece geçmişten öğrendi.
- ⚠️ OKX/Bybit taker akışı & fonlama oranı geçmişi olmadığı için BTC/ETH'de bu öncü faktörler replay'de yok (tutucu yanlılık).
- ⚠️ FRED serileri güncel vintage ile kullanıldı (piyasa serileri nadiren revize edilir).

## 🤖 Kendini optimize eden model (walk-forward, örneklem dışı)
Her varlık için 8 aday model (ridge + rejim sapmaları, ridge (rejimsiz), ekonomik işaret korumalı, eşit ağırlık (öğrenmesiz) × ufuk [24, 72]) yalnız o güne kadarki veriyle eğitilip hiç görülmemiş veride sınandı; eğitim ile test arasında ufuk kadar ambargo var.
**Canlıya alma kuralı:** en iyi adayın t(IC) ≥ 2.73 (en iyiyi seçmenin şans payı düzeltilmiş eşik), isabet ≥ Hep AL ve ortalama getiri > 0. Sağlamayan varlıkta sinyal **bilgi amaçlı (KANITSIZ)** gösterilir, işleme giriş izni verilmez.

| Varlık | Durum | En iyi aday | IC | t | Öğrenilmiş | Eski model | Hep AL | Trend |
|---|---|---|---|---|---|---|---|---|
| BTC | ⛔ kanıt yok | eşit ağırlık (öğrenmesiz), 72s | +0.050 | +0.7 | %51.6 / +28bps | %53.1 / +37bps | %49.3 / -24bps | %47.6 / -1bps |
| ETH | ⛔ kanıt yok | ekonomik işaret korumalı, 72s | +0.019 | +0.3 | %51.9 / +51bps | %49.2 / +17bps | %49.2 / -8bps | %47.1 / -0bps |
| NQ | ⛔ kanıt yok | ekonomik işaret korumalı, 24s | +0.009 | +0.2 | %49.0 / -1bps | %49.9 / -2bps | %54.9 / +8bps | %49.2 / -8bps |
| SPX | ⛔ kanıt yok | ekonomik işaret korumalı, 72s | +0.014 | +0.2 | %51.5 / +5bps | %49.7 / +1bps | %58.4 / +18bps | %49.5 / -7bps |
| XAG | ⛔ kanıt yok | ridge (rejimsiz), 72s | +0.139 | +2.0 | %56.7 / +38bps | %47.9 / +29bps | %54.9 / +20bps | %47.5 / -8bps |
| XAU | ⛔ kanıt yok | ridge + rejim sapmaları, 24s | +0.039 | +0.9 | %51.9 / +4bps | %47.0 / -5bps | %51.9 / +4bps | %48.3 / -0bps |

**Tüm adaylar (t değeri):**
- **BTC**: ridge + rejim sapmaları/24s -0.7, ridge (rejimsiz)/24s -0.5, ekonomik işaret korumalı/24s -0.2, eşit ağırlık (öğrenmesiz)/24s +0.3, ridge + rejim sapmaları/72s -1.3, ridge (rejimsiz)/72s -1.1, ekonomik işaret korumalı/72s -0.4, eşit ağırlık (öğrenmesiz)/72s +0.7
- **ETH**: ridge + rejim sapmaları/24s -0.5, ridge (rejimsiz)/24s -0.5, ekonomik işaret korumalı/24s -0.2, eşit ağırlık (öğrenmesiz)/24s -0.3, ridge + rejim sapmaları/72s +0.1, ridge (rejimsiz)/72s -0.6, ekonomik işaret korumalı/72s +0.3, eşit ağırlık (öğrenmesiz)/72s +0.2
- **NQ**: ridge + rejim sapmaları/24s -0.3, ridge (rejimsiz)/24s -0.0, ekonomik işaret korumalı/24s +0.2, eşit ağırlık (öğrenmesiz)/24s -0.8, ridge + rejim sapmaları/72s -0.1, ridge (rejimsiz)/72s -0.6, ekonomik işaret korumalı/72s -0.3, eşit ağırlık (öğrenmesiz)/72s -0.2
- **SPX**: ridge + rejim sapmaları/24s -1.6, ridge (rejimsiz)/24s -0.7, ekonomik işaret korumalı/24s +0.2, eşit ağırlık (öğrenmesiz)/24s -0.9, ridge + rejim sapmaları/72s -1.3, ridge (rejimsiz)/72s -0.1, ekonomik işaret korumalı/72s +0.2, eşit ağırlık (öğrenmesiz)/72s -0.3
- **XAG**: ridge + rejim sapmaları/24s +1.1, ridge (rejimsiz)/24s +1.7, ekonomik işaret korumalı/24s +0.2, eşit ağırlık (öğrenmesiz)/24s -0.5, ridge + rejim sapmaları/72s +0.6, ridge (rejimsiz)/72s +2.0, ekonomik işaret korumalı/72s -0.7, eşit ağırlık (öğrenmesiz)/72s -0.2
- **XAU**: ridge + rejim sapmaları/24s +0.9, ridge (rejimsiz)/24s -0.9, ekonomik işaret korumalı/24s -2.4, eşit ağırlık (öğrenmesiz)/24s -0.4, ridge + rejim sapmaları/72s +0.3, ridge (rejimsiz)/72s -0.3, ekonomik işaret korumalı/72s -1.2, eşit ağırlık (öğrenmesiz)/72s -0.4

## ⏱️ Kısa Vade Yön — sonraki 4 saatlik mum tahmini (walk-forward, örneklem dışı)
Kısa vade tahmini = model (çok faktörlü) + fiyat itkisi. Varsayılan ağırlık 70/30; öğrenilmiş ağırlık yalnız t ≥ 2 ve isabet ≥ 70/30 ise canlıya alınır.

| Varlık | Durum | Öğrenilmiş model/fiyat | IC | t | Öğrenilmiş | 70/30 | Yalnız fiyat | Hep AL |
|---|---|---|---|---|---|---|---|---|
| BTC | 70/30 | 1.0/0.0 | -0.031 | -1.9 | %48.4 | %50.1 | %48.1 | %49.8 |
| ETH | 70/30 | 0.6313/0.3687 | -0.042 | -2.5 | %48.2 | %48.7 | %48.3 | %51.0 |
| NQ | 70/30 | None/None | -0.014 | -0.8 | %49.6 | %48.1 | %50.0 | %53.5 |
| SPX | 70/30 | 0.0/1.0 | +0.000 | +0.0 | %50.2 | %48.8 | %50.5 | %53.0 |
| XAG | 70/30 | 1.0/0.0 | -0.005 | -0.3 | %48.7 | %48.1 | %48.1 | %51.0 |
| XAU | 70/30 | 1.0/0.0 | +0.003 | +0.2 | %50.1 | %50.3 | %49.5 | %50.6 |

## Faktör bilgi katsayısı (IC) — hangi faktör gerçekten öncü?
IC = faktörün (işareti düzeltilmiş) değeri ile sonraki getirinin sıra korelasyonu. **+0,03 ve üzeri** kurumsal ölçekte anlamlı kabul edilir; negatif IC = faktör ters çalışıyor. t = IC·√(bağımsız örnek); |t| ≥ 2 istatistiksel olarak güvenilir.

### BTC
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| Fed Net Dolar Likiditesi (NDL) | A | +0.065 | +0.101 | +1.5 | 8374 | +0.049 +0.112 +0.013 | 〰️ kararsız |
| BTC/ETH göreli fiyat gücü | E | +0.057 | +0.066 | +1.0 | 8374 | +0.123 +0.029 +0.022 | ✅ 3/3 kararlı |
| DXY Dolar Likidite Baskısı | A | +0.023 | +0.046 | +0.7 | 8374 | +0.071 -0.047 +0.037 | 〰️ kararsız |
| Reel Getiri Baskısı (TIP) | B | +0.009 | +0.021 | +0.3 | 8374 | +0.017 +0.015 -0.013 | 〰️ kararsız |
| Küresel Likidite İştahı (HYG/LQD) | C | +0.039 | +0.014 | +0.2 | 718 | -0.031 +0.026 +0.137 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | +0.005 | +0.007 | +0.1 | 8374 | +0.029 +0.012 -0.022 | 〰️ kararsız |
| USD/JPY Carry & Risk-On Likiditesi | A | -0.001 | +0.005 | +0.1 | 8374 | -0.047 +0.076 -0.032 | 〰️ kararsız |
| Geleneksel Bankacılık Kaçışı (KRE Ters) | C | -0.007 | -0.014 | -0.2 | 8374 | -0.011 +0.024 -0.027 | 〰️ kararsız |
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | +0.002 | -0.015 | -0.2 | 8374 | -0.046 -0.040 -0.015 | 〰️ kararsız |
| TLT Küresel Tahvil Likidite Baskısı | B | -0.054 | -0.024 | -0.4 | 8374 | -0.097 +0.009 -0.081 | 〰️ kararsız |
| BTC 4H Anlık Fiyat İvmesi | E | -0.013 | -0.038 | -0.6 | 8353 | -0.034 -0.017 +0.010 | 〰️ kararsız |
| Sistemik Volatilite Baskısı | C | -0.056 | -0.039 | -0.6 | 8374 | -0.060 -0.055 -0.045 | ⛔ 3/3 TERS (rol: durum?) |

### ETH
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| Fed Net Dolar Likiditesi (NDL) | A | +0.045 | +0.062 | +0.9 | 8374 | -0.083 +0.066 +0.001 | 〰️ kararsız |
| DXY Dolar Likidite Baskısı | A | +0.013 | +0.053 | +0.8 | 8374 | +0.049 -0.037 +0.015 | 〰️ kararsız |
| Reel Getiri Baskısı (TIP) | B | -0.002 | +0.021 | +0.3 | 8374 | -0.024 +0.005 +0.004 | 〰️ kararsız |
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | +0.012 | +0.017 | +0.3 | 8374 | +0.042 -0.070 +0.019 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | +0.017 | +0.012 | +0.2 | 8374 | +0.021 -0.001 +0.035 | 〰️ kararsız |
| Kurumsal Kredi & Likidite | C | +0.026 | +0.008 | +0.1 | 718 | -0.053 -0.019 +0.180 | 〰️ kararsız |
| USD/JPY Carry Likiditesi | A | -0.004 | +0.000 | +0.0 | 8374 | -0.017 +0.054 -0.048 | 〰️ kararsız |
| ⚡ Bitcoin İtici Gücü (BTC Beta) | E | -0.006 | -0.010 | -0.2 | 8353 | -0.018 +0.003 -0.010 | 〰️ kararsız |
| Sistemik Volatilite Baskısı | C | -0.036 | -0.024 | -0.4 | 8374 | +0.006 -0.074 -0.036 | 〰️ kararsız |
| ETH 4H Anlık Fiyat İvmesi | E | -0.021 | -0.048 | -0.7 | 8349 | -0.021 -0.022 -0.030 | ⛔ 3/3 TERS (rol: durum?) |
| TLT Likidite Baskısı | B | -0.057 | -0.048 | -0.7 | 8374 | -0.100 +0.007 -0.081 | 〰️ kararsız |
| ETH/BTC Göreceli Güç (Risk İştahı) | E | -0.059 | -0.092 | -1.4 | 8374 | -0.062 -0.070 -0.045 | ⛔ 3/3 TERS (rol: durum?) |

### NQ
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| 🔮 CBOE SKEW Kuyruk Riski Fiyatlaması (Öncü) | E | +0.048 | +0.088 | +1.3 | 8350 | +0.018 -0.048 +0.160 | 〰️ kararsız |
| Finansal Sistem Likidite Stresi (KRE) | C | +0.048 | +0.087 | +1.3 | 8350 | +0.106 +0.043 -0.001 | 〰️ kararsız |
| ARKK/QQQ Yüksek Beta Spekülasyon | E | +0.040 | +0.074 | +1.1 | 8350 | +0.055 +0.072 +0.009 | 〰️ kararsız |
| Teknoloji Değerleme / Reel Getiri Baskısı | B | +0.015 | +0.036 | +0.6 | 8350 | +0.027 +0.104 -0.057 | 〰️ kararsız |
| Fed Net Dolar Likiditesi (NDL) | A | +0.012 | +0.035 | +0.5 | 8350 | -0.049 +0.098 +0.010 | 〰️ kararsız |
| Petrol / Enerji Baskısı | D | +0.012 | +0.027 | +0.4 | 8350 | +0.017 -0.026 +0.027 | 〰️ kararsız |
| XLU/QQQ Kurumsal Defansif Kaçış | E | -0.033 | +0.018 | +0.3 | 8350 | -0.067 -0.062 +0.027 | 〰️ kararsız |
| DXY Dolar Likidite Sıkışması | A | +0.016 | +0.017 | +0.3 | 8350 | +0.053 +0.002 -0.016 | 〰️ kararsız |
| SMH/QQQ proxy (tekrar) | E | +0.031 | +0.016 | +0.2 | 8350 | +0.012 -0.048 +0.119 | 〰️ kararsız |
| 🔮 VXN/VIX Teknoloji Volatilite Primi (Öncü) | E | -0.028 | +0.006 | +0.1 | 8350 | -0.014 -0.017 -0.042 | 〰️ kararsız |
| USD/JPY Carry Tasfiye Riski | A | -0.007 | -0.002 | -0.0 | 8350 | +0.013 -0.086 +0.052 | 〰️ kararsız |
| Kredi Piyasası Gücü (HYG/LQD) | C | +0.064 | -0.003 | -0.0 | 717 | +0.047 +0.083 +0.081 | ✅ 3/3 kararlı |
| SMH Çip / AI Sektör İvmesi | E | +0.001 | -0.012 | -0.2 | 8350 | -0.010 -0.063 +0.069 | 〰️ kararsız |
| NQ 4H Anlık Fiyat Hızı | E | -0.032 | -0.016 | -0.2 | 6678 | -0.060 -0.024 -0.014 | 〰️ kararsız |
| 🎯 NQ/SPX Adaptif Ayrışma (Rezidüel) | E | -0.019 | -0.019 | -0.3 | 8350 | -0.073 -0.033 +0.050 | 〰️ kararsız |
| TLT Tahvil Süre Duyarlılığı | B | -0.013 | -0.035 | -0.5 | 8350 | -0.049 +0.094 -0.081 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | -0.027 | -0.050 | -0.8 | 8350 | +0.015 -0.028 -0.066 | 〰️ kararsız |
| ⚖️ Volatilite Hedefli Fon Akışı (Tahmini) | C | -0.048 | -0.060 | -0.9 | 8350 | +0.014 -0.082 -0.088 | 〰️ kararsız |
| Teknoloji Volatilite Baskısı | C | -0.054 | -0.063 | -1.0 | 8350 | -0.008 -0.058 -0.093 | 〰️ kararsız |
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | -0.027 | -0.064 | -1.0 | 8350 | -0.037 -0.014 -0.029 | 〰️ kararsız |
| 🔮 VIX Vade Yapısı Öncü Sinyali (Backwardation/Contango) | E | -0.091 | -0.116 | -1.8 | 8350 | -0.036 -0.111 -0.118 | ⛔ 3/3 TERS (rol: durum?) |
| VIX Vade Eğrisi & Gamma Stresi | C | -0.133 | -0.256 | -3.9 | 986 | — — — | — |

### SPX
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| KRE/SPY Bölgesel Bankacılık Likiditesi | C | +0.031 | +0.084 | +1.3 | 8350 | +0.087 +0.040 -0.039 | 〰️ kararsız |
| 🔮 CBOE SKEW Kuyruk Riski Fiyatlaması (Öncü) | E | +0.032 | +0.080 | +1.2 | 8350 | +0.001 -0.028 +0.120 | 〰️ kararsız |
| Fed Net Dolar Likiditesi (NDL) | A | +0.018 | +0.051 | +0.8 | 8350 | -0.045 +0.073 +0.023 | 〰️ kararsız |
| XLU/SPY Kurumsal Defansif Kaçış | E | -0.007 | +0.044 | +0.7 | 8350 | -0.053 -0.033 +0.069 | 〰️ kararsız |
| 10Y Reel Faiz Değerleme Baskısı | B | +0.009 | +0.036 | +0.5 | 8350 | +0.032 +0.098 -0.084 | 〰️ kararsız |
| 🎯 SPX/NQ Adaptif Ayrışma (Rezidüel) | E | +0.024 | +0.030 | +0.5 | 8350 | +0.069 +0.015 -0.023 | 〰️ kararsız |
| DXY Kısa Vade Dolar Baskısı | A | +0.020 | +0.023 | +0.4 | 8350 | +0.049 -0.000 -0.003 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | +0.025 | +0.014 | +0.2 | 8350 | +0.059 +0.015 +0.001 | 〰️ kararsız |
| Petrol / Ticaret (IYT) Şoku | D | +0.007 | +0.009 | +0.1 | 8350 | +0.028 -0.025 +0.000 | 〰️ kararsız |
| USD/JPY Carry & Küresel Likidite | A | -0.012 | +0.009 | +0.1 | 8350 | -0.004 -0.076 +0.057 | 〰️ kararsız |
| RSP/SPY Piyasa Katılım Genişliği | E | +0.011 | +0.004 | +0.1 | 8350 | -0.040 +0.048 +0.019 | 〰️ kararsız |
| XLY/XLP Tüketici Talebi & Büyüme | E | -0.010 | -0.007 | -0.1 | 8350 | +0.013 -0.053 +0.007 | 〰️ kararsız |
| HYG/LQD Kredi Gücü & İştahı | C | +0.038 | -0.020 | -0.3 | 717 | -0.000 +0.070 +0.057 | 〰️ kararsız |
| SMH Çip / AI Sektör İvmesi | E | -0.004 | -0.032 | -0.5 | 8350 | -0.020 -0.058 +0.066 | 〰️ kararsız |
| TLT/SHY Uzun Vade Tahvil Süre Riski | B | -0.013 | -0.034 | -0.5 | 8350 | -0.036 +0.122 -0.133 | 〰️ kararsız |
| ES 4H Anlık Fiyat Hızı | E | -0.042 | -0.036 | -0.6 | 6629 | -0.051 -0.019 -0.052 | 〰️ kararsız |
| ⚖️ Volatilite Hedefli Fon Akışı (Tahmini) | C | -0.038 | -0.068 | -1.0 | 8350 | +0.031 -0.087 -0.063 | 〰️ kararsız |
| VIX Opsiyon Korku Primi | C | -0.052 | -0.071 | -1.1 | 8350 | -0.003 -0.069 -0.088 | 〰️ kararsız |
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | -0.050 | -0.116 | -1.8 | 8350 | -0.027 -0.039 -0.115 | ⛔ 3/3 TERS (rol: durum?) |
| 🔮 VIX Vade Yapısı Öncü Sinyali (Backwardation/Contango) | E | -0.082 | -0.127 | -1.9 | 8350 | -0.013 -0.108 -0.123 | 〰️ kararsız |
| VIX/VIX3M Dealer Gamma & Vade Eğrisi | C | -0.109 | -0.215 | -3.3 | 986 | — — — | — |

### XAG
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | +0.074 | +0.101 | +1.5 | 8349 | -0.212 +0.085 -0.016 | 〰️ kararsız |
| Gümüş / Bakır Sanayi Rotasyonu | D | -0.012 | +0.042 | +0.6 | 8349 | -0.059 +0.032 -0.076 | 〰️ kararsız |
| 🥈 Gümüş Parasal Yakalama & Değerleme İvmesi | E | +0.032 | +0.038 | +0.6 | 8349 | +0.017 +0.072 -0.031 | 〰️ kararsız |
| 10Y Reel Faiz Baskısı (TIP) | B | +0.011 | +0.037 | +0.6 | 8349 | -0.072 +0.038 +0.047 | 〰️ kararsız |
| Gümüş 4H/24H Trend İvmesi | E | +0.001 | +0.028 | +0.4 | 6752 | -0.007 -0.019 -0.000 | 〰️ kararsız |
| USD Gücü & Dolar Baskısı | A | -0.002 | +0.027 | +0.4 | 8349 | +0.004 -0.001 -0.024 | 〰️ kararsız |
| Fed Net Dolar Likiditesi (NDL) | A | -0.012 | +0.010 | +0.2 | 8349 | +0.032 -0.069 -0.041 | 〰️ kararsız |
| 🥇 Altın Çapa / Beta (Adaptif) | E | -0.014 | +0.010 | +0.1 | 6757 | -0.067 -0.021 -0.004 | 〰️ kararsız |
| Küresel Kredi & Sanayi İştahı | C | +0.017 | -0.014 | -0.2 | 717 | +0.072 -0.046 +0.064 | 〰️ kararsız |
| Bakır/Altın Sanayi Talebi | D | +0.027 | -0.019 | -0.3 | 8349 | +0.085 +0.001 +0.051 | 〰️ kararsız |
| TLT Tahvil Getiri Baskısı | B | -0.042 | -0.025 | -0.4 | 8349 | -0.174 +0.049 -0.038 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | -0.003 | -0.042 | -0.6 | 8349 | +0.011 +0.005 +0.014 | 〰️ kararsız |
| 🎯 XAU/XAG Adaptif Ayrışma (Rezidüel) | E | -0.004 | -0.047 | -0.7 | 8349 | -0.001 +0.029 -0.037 | 〰️ kararsız |
| Enflasyon Beklenti Kalkanı | B | -0.064 | -0.085 | -1.3 | 8349 | -0.044 -0.111 -0.026 | ⛔ 3/3 TERS (rol: durum?) |
| 🔮 GVZ Çapraz-Volatilite Rejimi (Öncü) | E | -0.076 | -0.086 | -1.3 | 8349 | +0.039 +0.023 -0.112 | 〰️ kararsız |

### XAU
| Faktör | Küme | IC 24s | IC 72s | t(72s) | n | 3 dönem IC 24s | Tanı |
|---|---|---|---|---|---|---|---|
| 🤖 CTA Trend Fonu Pozisyonu (Tahmini) | E | +0.072 | +0.085 | +1.3 | 8349 | -0.114 +0.041 -0.084 | 〰️ kararsız |
| Dolar Rezerv / Net Likidite İvmesi | A | +0.046 | +0.066 | +1.0 | 8349 | +0.093 +0.031 -0.034 | 〰️ kararsız |
| 10Y Reel Faiz (TIPS Ters Oran) | B | +0.032 | +0.051 | +0.8 | 8349 | +0.001 +0.038 +0.027 | 〰️ kararsız |
| Bakır/Altın Sanayi Döngüsü | D | +0.018 | +0.049 | +0.7 | 8349 | -0.004 +0.043 -0.026 | 〰️ kararsız |
| Jeopolitik & Güvenli Liman | C | +0.032 | +0.029 | +0.4 | 8349 | +0.016 -0.055 +0.097 | 〰️ kararsız |
| 🥇 DXY/Tahvil Öncü Altın İmpulsu | E | +0.013 | +0.010 | +0.2 | 8349 | +0.040 +0.013 +0.000 | 〰️ kararsız |
| Altın Hızlı 2H/16H Anlık İvme | E | +0.000 | +0.008 | +0.1 | 7351 | -0.016 -0.015 -0.014 | 〰️ kararsız |
| 🪤 Likidite Avı (Stop Süpürme) Sinyali | E | +0.004 | +0.005 | +0.1 | 8349 | -0.043 +0.014 +0.048 | 〰️ kararsız |
| DXY Spot Dolar Baskısı | A | -0.008 | +0.004 | +0.1 | 8349 | -0.006 -0.005 -0.040 | 〰️ kararsız |
| Altın / Petrol Şoku (Stagflasyon) | D | -0.022 | -0.008 | -0.1 | 8349 | -0.004 +0.030 -0.131 | 〰️ kararsız |
| TLT Uzun Vade Tahvil Gücü | B | -0.045 | -0.015 | -0.2 | 8349 | -0.125 +0.021 -0.060 | 〰️ kararsız |
| Enflasyon Beklenti Kalkanı | B | -0.022 | -0.026 | -0.4 | 8349 | +0.048 -0.011 -0.055 | 〰️ kararsız |
| 🏛️ Merkez Bankası & Jeopolitik Rezerv Talebi | E | -0.025 | -0.026 | -0.4 | 8349 | -0.014 -0.047 -0.051 | 〰️ kararsız |
| 🔮 GVZ Opsiyon Volatilite Primi (Öncü) | E | -0.039 | -0.030 | -0.5 | 8349 | +0.081 +0.051 -0.070 | 〰️ kararsız |
| Bankacılık Güven Krizi Primi (KRE) | C | +0.008 | -0.032 | -0.5 | 8349 | -0.042 +0.017 +0.058 | 〰️ kararsız |
| Altın/Gümüş Rasyosu (GSR) | D | -0.026 | -0.049 | -0.8 | 8349 | +0.038 -0.110 +0.024 | 〰️ kararsız |

