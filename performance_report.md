# 📊 Canlı Performans Karnesi (örneklem dışı, ileriye dönük)

_Son güncelleme: 2026-12-19T20:03:06.861123+00:00 · döngü: 1727 · kayıt: 3000 (notlanan: 2980)_

Bu sayfa sistemin **yayınladığı nihai sinyalleri** gerçekleşen fiyatla notlar. Model bu sayfadan öğrenmez; sadece hakemdir. Bir satırın güvenilir olması için en az **30** bağımsız (çakışmayan) örnek gerekir.

**Nasıl okunur:** *isabet* = yön doğru tahmin oranı · *ort bps* = sinyal yönünde ortalama getiri (1 bps = %0,01) · *alt sınır* = %95 güvenle gerçek isabetin en az bu kadar olduğu değer. Model, **Hep AL** ve **Trend takibi** (fiyatın gidişine bakan reaktif yöntem) ile AYNI anlarda karşılaştırılır.

⚠️ Eski as-of ölçüm yaklaşımı; kesin ufuk, eşleşmiş kanıt veya işlem performansı değildir.
Güncel bileşen kanıtı: component_research_report.json. Pooled alt sınırlar istatistiksel üstünlük kanıtı değildir.

## Genel
### 4 saat sonrası
- **Model:** %45.5 isabet · ort -6 bps · n=1232 (bağımsız 329, alt sınır %41)
- Hep AL: %54.2 isabet · ort +6 bps · n=1232 (bağımsız 329, alt sınır %50)
- Trend takibi: %46.4 isabet · ort -3 bps · n=1114 (bağımsız 320, alt sınır %40)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 24 saat sonrası
- **Model:** %43.9 isabet · ort -12 bps · n=1160 (bağımsız 65, alt sınır %22)
- Hep AL: %55.9 isabet · ort +12 bps · n=1160 (bağımsız 65, alt sınır %59)
- Trend takibi: %41.3 isabet · ort -27 bps · n=1054 (bağımsız 64, alt sınır %28)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 72 saat sonrası
- **Model:** %50.3 isabet · ort -62 bps · n=1051 (bağımsız 29, alt sınır %28) ⚠️az bağımsız örnek
- Hep AL: %49.7 isabet · ort +62 bps · n=1051 (bağımsız 29, alt sınır %43) ⚠️az bağımsız örnek
- Trend takibi: %41.0 isabet · ort -78 bps · n=957 (bağımsız 29, alt sınır %31) ⚠️az bağımsız örnek
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### 120 saat sonrası
- **Model:** %50.6 isabet · ort -55 bps · n=1003 (bağımsız 17, alt sınır %29) ⚠️az bağımsız örnek
- Hep AL: %49.4 isabet · ort +55 bps · n=1003 (bağımsız 17, alt sınır %34) ⚠️az bağımsız örnek
- Trend takibi: %38.6 isabet · ort -116 bps · n=909 (bağımsız 17, alt sınır %24) ⚠️az bağımsız örnek
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

## Varlık bazında (24 saat ve 72 saat)
### BTC
- 24s Model: %40.4 isabet · ort +151 bps · n=114 (bağımsız 6, alt sınır %4) ⚠️az bağımsız örnek
  - Hep AL: %59.6 isabet · ort -151 bps · n=114 (bağımsız 6, alt sınır %50) ⚠️az bağımsız örnek · Trend: %46.9 isabet · ort +206 bps · n=98 (bağımsız 6, alt sınır %12) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %46.5 isabet · ort -84 bps · n=114 (bağımsız 4, alt sınır %6) ⚠️az bağımsız örnek
  - Hep AL: %53.5 isabet · ort +84 bps · n=114 (bağımsız 4, alt sınır %36) ⚠️az bağımsız örnek · Trend: %51.0 isabet · ort -0 bps · n=98 (bağımsız 4, alt sınır %18) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### ETH
- 24s Model: %42.6 isabet · ort +96 bps · n=68 (bağımsız 4, alt sınır %18) ⚠️az bağımsız örnek
  - Hep AL: %57.4 isabet · ort -96 bps · n=68 (bağımsız 4, alt sınır %18) ⚠️az bağımsız örnek · Trend: %48.4 isabet · ort +151 bps · n=62 (bağımsız 4, alt sınır %18) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %27.9 isabet · ort -190 bps · n=68 (bağımsız 2, alt sınır %12) ⚠️az bağımsız örnek
  - Hep AL: %72.1 isabet · ort +190 bps · n=68 (bağımsız 2, alt sınır %12) ⚠️az bağımsız örnek · Trend: %30.6 isabet · ort -173 bps · n=62 (bağımsız 2, alt sınır %12) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### NQ
- 24s Model: %43.5 isabet · ort -35 bps · n=230 (bağımsız 13, alt sınır %15) ⚠️az bağımsız örnek
  - Hep AL: %56.5 isabet · ort +35 bps · n=230 (bağımsız 13, alt sınır %46) ⚠️az bağımsız örnek · Trend: %47.2 isabet · ort -39 bps · n=214 (bağımsız 13, alt sınır %32) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %67.8 isabet · ort +23 bps · n=233 (bağımsız 5, alt sınır %14) ⚠️az bağımsız örnek
  - Hep AL: %32.2 isabet · ort -23 bps · n=233 (bağımsız 5, alt sınır %27) ⚠️az bağımsız örnek · Trend: %46.1 isabet · ort -34 bps · n=217 (bağımsız 5, alt sınır %27) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### SPX
- 24s Model: %42.3 isabet · ort -52 bps · n=194 (bağımsız 12, alt sınır %10) ⚠️az bağımsız örnek
  - Hep AL: %57.7 isabet · ort +52 bps · n=194 (bağımsız 12, alt sınır %51) ⚠️az bağımsız örnek · Trend: %40.2 isabet · ort -52 bps · n=189 (bağımsız 11, alt sınır %18) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %82.0 isabet · ort +82 bps · n=150 (bağımsız 6, alt sınır %22) ⚠️az bağımsız örnek
  - Hep AL: %18.0 isabet · ort -82 bps · n=150 (bağımsız 6, alt sınır %22) ⚠️az bağımsız örnek · Trend: %38.3 isabet · ort -20 bps · n=149 (bağımsız 6, alt sınır %12) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### XAG
- 24s Model: %49.7 isabet · ort -19 bps · n=398 (bağımsız 19, alt sınır %21) ⚠️az bağımsız örnek
  - Hep AL: %49.7 isabet · ort +19 bps · n=398 (bağımsız 19, alt sınır %44) ⚠️az bağımsız örnek · Trend: %39.9 isabet · ort -84 bps · n=351 (bağımsız 19, alt sınır %10) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %44.1 isabet · ort -99 bps · n=356 (bağımsız 7, alt sınır %29) ⚠️az bağımsız örnek
  - Hep AL: %55.9 isabet · ort +99 bps · n=356 (bağımsız 7, alt sınır %19) ⚠️az bağımsız örnek · Trend: %40.7 isabet · ort -134 bps · n=317 (bağımsız 7, alt sınır %29) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### XAU
- 24s Model: %34.6 isabet · ort -81 bps · n=156 (bağımsız 11, alt sınır %11) ⚠️az bağımsız örnek
  - Hep AL: %65.4 isabet · ort +81 bps · n=156 (bağımsız 11, alt sınır %48) ⚠️az bağımsız örnek · Trend: %30.0 isabet · ort -72 bps · n=140 (bağımsız 11, alt sınır %24) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %14.6 isabet · ort -192 bps · n=130 (bağımsız 5, alt sınır %5) ⚠️az bağımsız örnek
  - Hep AL: %85.4 isabet · ort +192 bps · n=130 (bağımsız 5, alt sınır %44) ⚠️az bağımsız örnek · Trend: %32.5 isabet · ort -101 bps · n=114 (bağımsız 5, alt sınır %5) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

## Rejim bazında (Model)
- Rejim 2: 24s %29.3 isabet · ort -113 bps · n=461 (bağımsız 31, alt sınır %13) · 72s %30.9 isabet · ort -201 bps · n=469 (bağımsız 15, alt sınır %8) ⚠️az bağımsız örnek
- Rejim 3: 24s %53.5 isabet · ort +54 bps · n=699 (bağımsız 34, alt sınır %23) · 72s %66.0 isabet · ort +50 bps · n=582 (bağımsız 14, alt sınır %43) ⚠️az bağımsız örnek

## Veri sağlığı (faktör bazında erişilebilirlik)
Aşağıdaki faktörler son döngülerin önemli kısmında **veri alamadı** ve skora katılmadı:
- BTC|Küresel Likidite İştahı (HYG/LQD): %6 erişilebilir
- ETH|Kurumsal Kredi & Likidite: %6 erişilebilir
- NQ|Kredi Piyasası Gücü (HYG/LQD): %6 erişilebilir
- SPX|HYG/LQD Kredi Gücü & İştahı: %6 erişilebilir
- XAG|Küresel Kredi & Sanayi İştahı: %6 erişilebilir

## Durum dosyası olayları (yedekleme / göç)
- Kayıt yok ✅
