# 📊 Canlı Performans Karnesi (örneklem dışı, ileriye dönük)

_Son güncelleme: 2026-12-06T16:02:55.436499+00:00 · döngü: 1400 · kayıt: 3000 (notlanan: 2976)_

Bu sayfa sistemin **yayınladığı nihai sinyalleri** gerçekleşen fiyatla notlar. Model bu sayfadan öğrenmez; sadece hakemdir. Bir satırın güvenilir olması için en az **30** bağımsız (çakışmayan) örnek gerekir.

**Nasıl okunur:** *isabet* = yön doğru tahmin oranı · *ort bps* = sinyal yönünde ortalama getiri (1 bps = %0,01) · *alt sınır* = %95 güvenle gerçek isabetin en az bu kadar olduğu değer. Model, **Hep AL** ve **Trend takibi** (fiyatın gidişine bakan reaktif yöntem) ile AYNI anlarda karşılaştırılır.

⚠️ Eski as-of ölçüm yaklaşımı; kesin ufuk, eşleşmiş kanıt veya işlem performansı değildir.
Güncel bileşen kanıtı: component_research_report.json. Pooled alt sınırlar istatistiksel üstünlük kanıtı değildir.

## Genel
### 4 saat sonrası
- **Model:** %52.7 isabet · ort +12 bps · n=1595 (bağımsız 422, alt sınır %49)
- Hep AL: %47.1 isabet · ort -12 bps · n=1595 (bağımsız 422, alt sınır %43)
- Trend takibi: %55.1 isabet · ort +17 bps · n=1509 (bağımsız 414, alt sınır %48)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 24 saat sonrası
- **Model:** %60.2 isabet · ort +92 bps · n=1504 (bağımsız 83, alt sınır %42)
- Hep AL: %39.8 isabet · ort -92 bps · n=1504 (bağımsız 83, alt sınır %41)
- Trend takibi: %60.1 isabet · ort +84 bps · n=1430 (bağımsız 83, alt sınır %48)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 72 saat sonrası
- **Model:** %68.9 isabet · ort +192 bps · n=1266 (bağımsız 33, alt sınır %49)
- Hep AL: %31.1 isabet · ort -192 bps · n=1266 (bağımsız 33, alt sınır %24)
- Trend takibi: %65.3 isabet · ort +204 bps · n=1204 (bağımsız 33, alt sınır %40)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 120 saat sonrası
- **Model:** %75.7 isabet · ort +357 bps · n=1121 (bağımsız 17, alt sınır %51) ⚠️az bağımsız örnek
- Hep AL: %24.3 isabet · ort -357 bps · n=1121 (bağımsız 17, alt sınır %15) ⚠️az bağımsız örnek
- Trend takibi: %73.0 isabet · ort +330 bps · n=1068 (bağımsız 17, alt sınır %39) ⚠️az bağımsız örnek
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

## Varlık bazında (24 saat ve 72 saat)
### BTC
- 24s Model: %63.2 isabet · ort +212 bps · n=228 (bağımsız 11, alt sınır %32) ⚠️az bağımsız örnek
  - Hep AL: %36.8 isabet · ort -212 bps · n=228 (bağımsız 11, alt sınır %24) ⚠️az bağımsız örnek · Trend: %65.8 isabet · ort +222 bps · n=222 (bağımsız 11, alt sınır %32) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %84.0 isabet · ort +329 bps · n=181 (bağımsız 5, alt sınır %27) ⚠️az bağımsız örnek
  - Hep AL: %16.0 isabet · ort -329 bps · n=181 (bağımsız 5, alt sınır %14) ⚠️az bağımsız örnek · Trend: %82.9 isabet · ort +332 bps · n=175 (bağımsız 5, alt sınır %27) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### ETH
- 24s Model: %61.0 isabet · ort +162 bps · n=177 (bağımsız 9, alt sınır %40) ⚠️az bağımsız örnek
  - Hep AL: %39.0 isabet · ort -162 bps · n=177 (bağımsız 9, alt sınır %14) ⚠️az bağımsız örnek · Trend: %61.4 isabet · ort +162 bps · n=176 (bağımsız 9, alt sınır %40) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %78.7 isabet · ort +299 bps · n=141 (bağımsız 3, alt sınır %25) ⚠️az bağımsız örnek
  - Hep AL: %21.3 isabet · ort -299 bps · n=141 (bağımsız 3, alt sınır %8) ⚠️az bağımsız örnek · Trend: %77.9 isabet · ort +298 bps · n=140 (bağımsız 3, alt sınır %25) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### NQ
- 24s Model: %54.1 isabet · ort +53 bps · n=294 (bağımsız 16, alt sınır %26) ⚠️az bağımsız örnek
  - Hep AL: %45.9 isabet · ort -53 bps · n=294 (bağımsız 16, alt sınır %36) ⚠️az bağımsız örnek · Trend: %56.6 isabet · ort +28 bps · n=274 (bağımsız 16, alt sınır %36) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %66.0 isabet · ort +161 bps · n=253 (bağımsız 6, alt sınır %22) ⚠️az bağımsız örnek
  - Hep AL: %34.0 isabet · ort -161 bps · n=253 (bağımsız 6, alt sınır %22) ⚠️az bağımsız örnek · Trend: %60.9 isabet · ort +144 bps · n=233 (bağımsız 6, alt sınır %12) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### SPX
- 24s Model: %59.2 isabet · ort +37 bps · n=233 (bağımsız 14, alt sınır %30) ⚠️az bağımsız örnek
  - Hep AL: %40.8 isabet · ort -37 bps · n=233 (bağımsız 14, alt sınır %30) ⚠️az bağımsız örnek · Trend: %60.2 isabet · ort +26 bps · n=226 (bağımsız 14, alt sınır %43) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %82.5 isabet · ort +176 bps · n=194 (bağımsız 6, alt sınır %35) ⚠️az bağımsız örnek
  - Hep AL: %17.5 isabet · ort -176 bps · n=194 (bağımsız 6, alt sınır %12) ⚠️az bağımsız örnek · Trend: %53.5 isabet · ort +147 bps · n=187 (bağımsız 6, alt sınır %12) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### XAG
- 24s Model: %64.8 isabet · ort +96 bps · n=361 (bağımsız 19, alt sınır %30) ⚠️az bağımsız örnek
  - Hep AL: %34.9 isabet · ort -96 bps · n=361 (bağımsız 19, alt sınır %35) ⚠️az bağımsız örnek · Trend: %60.7 isabet · ort +70 bps · n=336 (bağımsız 19, alt sınır %26) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %60.8 isabet · ort +211 bps · n=319 (bağımsız 7, alt sınır %41) ⚠️az bağımsız örnek
  - Hep AL: %39.2 isabet · ort -211 bps · n=319 (bağımsız 7, alt sınır %10) ⚠️az bağımsız örnek · Trend: %67.7 isabet · ort +277 bps · n=300 (bağımsız 7, alt sınır %55) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### XAU
- 24s Model: %57.8 isabet · ort +9 bps · n=211 (bağımsız 14, alt sınır %30) ⚠️az bağımsız örnek
  - Hep AL: %42.2 isabet · ort -9 bps · n=211 (bağımsız 14, alt sınır %30) ⚠️az bağımsız örnek · Trend: %56.6 isabet · ort +23 bps · n=196 (bağımsız 14, alt sınır %43) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %49.4 isabet · ort -2 bps · n=178 (bağımsız 6, alt sınır %35) ⚠️az bağımsız örnek
  - Hep AL: %50.6 isabet · ort +2 bps · n=178 (bağımsız 6, alt sınır %12) ⚠️az bağımsız örnek · Trend: %51.5 isabet · ort +10 bps · n=169 (bağımsız 6, alt sınır %22) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

## Rejim bazında (Model)
- Rejim 2: 24s %37.7 isabet · ort -66 bps · n=575 (bağımsız 38, alt sınır %23) · 72s %27.9 isabet · ort -202 bps · n=501 (bağımsız 18, alt sınır %23) ⚠️az bağımsız örnek
- Rejim 3: 24s %74.1 isabet · ort +189 bps · n=929 (bağımsız 50, alt sınır %50) · 72s %95.7 isabet · ort +451 bps · n=765 (bağımsız 17, alt sınır %86) ⚠️az bağımsız örnek

## Veri sağlığı (faktör bazında erişilebilirlik)
Aşağıdaki faktörler son döngülerin önemli kısmında **veri alamadı** ve skora katılmadı:
- BTC|Küresel Likidite İştahı (HYG/LQD): %14 erişilebilir
- ETH|Kurumsal Kredi & Likidite: %14 erişilebilir
- NQ|Kredi Piyasası Gücü (HYG/LQD): %14 erişilebilir
- SPX|HYG/LQD Kredi Gücü & İştahı: %14 erişilebilir
- XAG|Küresel Kredi & Sanayi İştahı: %14 erişilebilir

## Durum dosyası olayları (yedekleme / göç)
- Kayıt yok ✅
