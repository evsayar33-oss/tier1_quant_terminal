# 📊 Canlı Performans Karnesi (örneklem dışı, ileriye dönük)

_Son güncelleme: 2026-12-12T17:03:09.904380+00:00 · döngü: 1550 · kayıt: 3000 (notlanan: 2976)_

Bu sayfa sistemin **yayınladığı nihai sinyalleri** gerçekleşen fiyatla notlar. Model bu sayfadan öğrenmez; sadece hakemdir. Bir satırın güvenilir olması için en az **30** bağımsız (çakışmayan) örnek gerekir.

**Nasıl okunur:** *isabet* = yön doğru tahmin oranı · *ort bps* = sinyal yönünde ortalama getiri (1 bps = %0,01) · *alt sınır* = %95 güvenle gerçek isabetin en az bu kadar olduğu değer. Model, **Hep AL** ve **Trend takibi** (fiyatın gidişine bakan reaktif yöntem) ile AYNI anlarda karşılaştırılır.

⚠️ Eski as-of ölçüm yaklaşımı; kesin ufuk, eşleşmiş kanıt veya işlem performansı değildir.
Güncel bileşen kanıtı: component_research_report.json. Pooled alt sınırlar istatistiksel üstünlük kanıtı değildir.

## Genel
### 4 saat sonrası
- **Model:** %50.8 isabet · ort +8 bps · n=1566 (bağımsız 416, alt sınır %46)
- Hep AL: %49.0 isabet · ort -8 bps · n=1566 (bağımsız 416, alt sınır %45)
- Trend takibi: %51.1 isabet · ort +9 bps · n=1464 (bağımsız 407, alt sınır %44)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 24 saat sonrası
- **Model:** %54.6 isabet · ort +44 bps · n=1539 (bağımsız 82, alt sınır %40)
- Hep AL: %45.2 isabet · ort -44 bps · n=1539 (bağımsız 82, alt sınır %42)
- Trend takibi: %52.8 isabet · ort +33 bps · n=1440 (bağımsız 82, alt sınır %41)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 72 saat sonrası
- **Model:** %61.1 isabet · ort +104 bps · n=1488 (bağımsız 36, alt sınır %45)
- Hep AL: %38.9 isabet · ort -104 bps · n=1488 (bağımsız 36, alt sınır %29)
- Trend takibi: %56.4 isabet · ort +109 bps · n=1396 (bağımsız 36, alt sınır %42)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 120 saat sonrası
- **Model:** %60.6 isabet · ort +150 bps · n=1356 (bağımsız 19, alt sınır %39) ⚠️az bağımsız örnek
- Hep AL: %39.4 isabet · ort -150 bps · n=1356 (bağımsız 19, alt sınır %26) ⚠️az bağımsız örnek
- Trend takibi: %56.7 isabet · ort +163 bps · n=1270 (bağımsız 19, alt sınır %30) ⚠️az bağımsız örnek
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

## Varlık bazında (24 saat ve 72 saat)
### BTC
- 24s Model: %50.4 isabet · ort +85 bps · n=234 (bağımsız 11, alt sınır %24) ⚠️az bağımsız örnek
  - Hep AL: %49.6 isabet · ort -85 bps · n=234 (bağımsız 11, alt sınır %32) ⚠️az bağımsız örnek · Trend: %54.1 isabet · ort +104 bps · n=218 (bağımsız 11, alt sınır %32) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %64.5 isabet · ort +124 bps · n=234 (bağımsız 6, alt sınır %22) ⚠️az bağımsız örnek
  - Hep AL: %35.5 isabet · ort -124 bps · n=234 (bağımsız 6, alt sınır %22) ⚠️az bağımsız örnek · Trend: %67.9 isabet · ort +177 bps · n=218 (bağımsız 6, alt sınır %35) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### ETH
- 24s Model: %49.2 isabet · ort +23 bps · n=185 (bağımsız 9, alt sınır %30) ⚠️az bağımsız örnek
  - Hep AL: %50.8 isabet · ort -23 bps · n=185 (bağımsız 9, alt sınır %22) ⚠️az bağımsız örnek · Trend: %51.1 isabet · ort +38 bps · n=178 (bağımsız 9, alt sınır %30) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %60.0 isabet · ort +124 bps · n=185 (bağımsız 4, alt sınır %36) ⚠️az bağımsız örnek
  - Hep AL: %40.0 isabet · ort -124 bps · n=185 (bağımsız 4, alt sınır %6) ⚠️az bağımsız örnek · Trend: %61.8 isabet · ort +139 bps · n=178 (bağımsız 4, alt sınır %36) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### NQ
- 24s Model: %53.5 isabet · ort +42 bps · n=344 (bağımsız 18, alt sınır %27) ⚠️az bağımsız örnek
  - Hep AL: %46.5 isabet · ort -42 bps · n=344 (bağımsız 18, alt sınır %37) ⚠️az bağımsız örnek · Trend: %54.7 isabet · ort +28 bps · n=322 (bağımsız 18, alt sınır %32) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %73.5 isabet · ort +161 bps · n=332 (bağımsız 7, alt sınır %29) ⚠️az bağımsız örnek
  - Hep AL: %26.5 isabet · ort -161 bps · n=332 (bağımsız 7, alt sınır %19) ⚠️az bağımsız örnek · Trend: %58.2 isabet · ort +104 bps · n=311 (bağımsız 7, alt sınır %19) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### SPX
- 24s Model: %66.0 isabet · ort +41 bps · n=235 (bağımsız 14, alt sınır %36) ⚠️az bağımsız örnek
  - Hep AL: %34.0 isabet · ort -41 bps · n=235 (bağımsız 14, alt sınır %24) ⚠️az bağımsız örnek · Trend: %60.9 isabet · ort +30 bps · n=233 (bağımsız 14, alt sınır %36) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %85.4 isabet · ort +192 bps · n=239 (bağımsız 7, alt sınır %41) ⚠️az bağımsız örnek
  - Hep AL: %14.6 isabet · ort -192 bps · n=239 (bağımsız 7, alt sınır %10) ⚠️az bağımsız örnek · Trend: %57.4 isabet · ort +126 bps · n=237 (bağımsız 7, alt sınır %19) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### XAG
- 24s Model: %58.5 isabet · ort +68 bps · n=398 (bağımsız 19, alt sınır %35) ⚠️az bağımsız örnek
  - Hep AL: %41.0 isabet · ort -68 bps · n=398 (bağımsız 19, alt sınır %30) ⚠️az bağımsız örnek · Trend: %51.2 isabet · ort +18 bps · n=361 (bağımsız 19, alt sınır %21) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %49.4 isabet · ort +81 bps · n=356 (bağımsız 7, alt sınır %29) ⚠️az bağımsız örnek
  - Hep AL: %50.6 isabet · ort -81 bps · n=356 (bağımsız 7, alt sınır %19) ⚠️az bağımsız örnek · Trend: %52.0 isabet · ort +122 bps · n=325 (bağımsız 7, alt sınır %41) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### XAU
- 24s Model: %42.0 isabet · ort -53 bps · n=143 (bağımsız 11, alt sınır %18) ⚠️az bağımsız örnek
  - Hep AL: %58.0 isabet · ort +53 bps · n=143 (bağımsız 11, alt sınır %39) ⚠️az bağımsız örnek · Trend: %38.3 isabet · ort -39 bps · n=128 (bağımsız 11, alt sınır %32) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %16.2 isabet · ort -185 bps · n=142 (bağımsız 5, alt sınır %14) ⚠️az bağımsız örnek
  - Hep AL: %83.8 isabet · ort +185 bps · n=142 (bağımsız 5, alt sınır %27) ⚠️az bağımsız örnek · Trend: %33.9 isabet · ort -100 bps · n=127 (bağımsız 5, alt sınır %14) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

## Rejim bazında (Model)
- Rejim 2: 24s %37.7 isabet · ort -66 bps · n=575 (bağımsız 38, alt sınır %23) · 72s %31.0 isabet · ort -193 bps · n=587 (bağımsız 18, alt sınır %23) ⚠️az bağımsız örnek
- Rejim 3: 24s %64.7 isabet · ort +110 bps · n=964 (bağımsız 46, alt sınır %47) · 72s %80.7 isabet · ort +297 bps · n=901 (bağımsız 20, alt sınır %68) ⚠️az bağımsız örnek

## Veri sağlığı (faktör bazında erişilebilirlik)
Aşağıdaki faktörler son döngülerin önemli kısmında **veri alamadı** ve skora katılmadı:
- BTC|Küresel Likidite İştahı (HYG/LQD): %8 erişilebilir
- ETH|Kurumsal Kredi & Likidite: %8 erişilebilir
- NQ|Kredi Piyasası Gücü (HYG/LQD): %8 erişilebilir
- SPX|HYG/LQD Kredi Gücü & İştahı: %8 erişilebilir
- XAG|Küresel Kredi & Sanayi İştahı: %8 erişilebilir

## Durum dosyası olayları (yedekleme / göç)
- Kayıt yok ✅
