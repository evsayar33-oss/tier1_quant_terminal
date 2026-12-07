# 📊 Canlı Performans Karnesi (örneklem dışı, ileriye dönük)

_Son güncelleme: 2026-12-07T21:03:01.764819+00:00 · döngü: 1430 · kayıt: 3000 (notlanan: 2976)_

Bu sayfa sistemin **yayınladığı nihai sinyalleri** gerçekleşen fiyatla notlar. Model bu sayfadan öğrenmez; sadece hakemdir. Bir satırın güvenilir olması için en az **30** bağımsız (çakışmayan) örnek gerekir.

**Nasıl okunur:** *isabet* = yön doğru tahmin oranı · *ort bps* = sinyal yönünde ortalama getiri (1 bps = %0,01) · *alt sınır* = %95 güvenle gerçek isabetin en az bu kadar olduğu değer. Model, **Hep AL** ve **Trend takibi** (fiyatın gidişine bakan reaktif yöntem) ile AYNI anlarda karşılaştırılır.

⚠️ Eski as-of ölçüm yaklaşımı; kesin ufuk, eşleşmiş kanıt veya işlem performansı değildir.
Güncel bileşen kanıtı: component_research_report.json. Pooled alt sınırlar istatistiksel üstünlük kanıtı değildir.

## Genel
### 4 saat sonrası
- **Model:** %53.1 isabet · ort +12 bps · n=1678 (bağımsız 446, alt sınır %49)
- Hep AL: %46.7 isabet · ort -12 bps · n=1678 (bağımsız 446, alt sınır %43)
- Trend takibi: %54.8 isabet · ort +15 bps · n=1578 (bağımsız 436, alt sınır %48)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 24 saat sonrası
- **Model:** %58.9 isabet · ort +65 bps · n=1621 (bağımsız 87, alt sınır %42)
- Hep AL: %41.1 isabet · ort -65 bps · n=1621 (bağımsız 87, alt sınır %41)
- Trend takibi: %57.3 isabet · ort +59 bps · n=1526 (bağımsız 87, alt sınır %48)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 72 saat sonrası
- **Model:** %68.9 isabet · ort +175 bps · n=1545 (bağımsız 38, alt sınır %50)
- Hep AL: %31.1 isabet · ort -175 bps · n=1545 (bağımsız 38, alt sınır %25)
- Trend takibi: %60.1 isabet · ort +174 bps · n=1463 (bağımsız 38, alt sınır %42)
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Eski trend örneklemi farklı; kesin üstünlük/başarısızlık kararı verilemez.

### 120 saat sonrası
- **Model:** %70.7 isabet · ort +270 bps · n=1345 (bağımsız 21, alt sınır %49) ⚠️az bağımsız örnek
- Hep AL: %29.3 isabet · ort -270 bps · n=1345 (bağımsız 21, alt sınır %19) ⚠️az bağımsız örnek
- Trend takibi: %65.7 isabet · ort +262 bps · n=1273 (bağımsız 21, alt sınır %40) ⚠️az bağımsız örnek
- Sadece giriş izni verilenler: — (veri yok)
- Zamanlama notu A: — (veri yok)
- Zamanlama notu B: — (veri yok)
- Zamanlama notu C: — (veri yok)
- Sonuç: Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

## Varlık bazında (24 saat ve 72 saat)
### BTC
- 24s Model: %56.2 isabet · ort +128 bps · n=256 (bağımsız 12, alt sınır %29) ⚠️az bağımsız örnek
  - Hep AL: %43.8 isabet · ort -128 bps · n=256 (bağımsız 12, alt sınır %29) ⚠️az bağımsız örnek · Trend: %60.9 isabet · ort +147 bps · n=243 (bağımsız 12, alt sınır %36) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %86.1 isabet · ort +401 bps · n=209 (bağımsız 5, alt sınır %27) ⚠️az bağımsız örnek
  - Hep AL: %13.9 isabet · ort -401 bps · n=209 (bağımsız 5, alt sınır %14) ⚠️az bağımsız örnek · Trend: %85.2 isabet · ort +406 bps · n=203 (bağımsız 5, alt sınır %27) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### ETH
- 24s Model: %53.7 isabet · ort +70 bps · n=203 (bağımsız 10, alt sınır %35) ⚠️az bağımsız örnek
  - Hep AL: %46.3 isabet · ort -70 bps · n=203 (bağımsız 10, alt sınır %19) ⚠️az bağımsız örnek · Trend: %55.6 isabet · ort +86 bps · n=196 (bağımsız 10, alt sınır %35) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %81.0 isabet · ort +327 bps · n=158 (bağımsız 4, alt sınır %36) ⚠️az bağımsız örnek
  - Hep AL: %19.0 isabet · ort -327 bps · n=158 (bağımsız 4, alt sınır %6) ⚠️az bağımsız örnek · Trend: %80.3 isabet · ort +326 bps · n=157 (bağımsız 4, alt sınır %36) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### NQ
- 24s Model: %57.3 isabet · ort +55 bps · n=316 (bağımsız 17, alt sınır %29) ⚠️az bağımsız örnek
  - Hep AL: %42.7 isabet · ort -55 bps · n=316 (bağımsız 17, alt sınır %34) ⚠️az bağımsız örnek · Trend: %53.6 isabet · ort +21 bps · n=293 (bağımsız 17, alt sınır %34) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %73.1 isabet · ort +164 bps · n=320 (bağımsız 7, alt sınır %29) ⚠️az bağımsız örnek
  - Hep AL: %26.9 isabet · ort -164 bps · n=320 (bağımsız 7, alt sınır %19) ⚠️az bağımsız örnek · Trend: %48.5 isabet · ort +76 bps · n=297 (bağımsız 7, alt sınır %10) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### SPX
- 24s Model: %62.7 isabet · ort +39 bps · n=255 (bağımsız 15, alt sınır %33) ⚠️az bağımsız örnek
  - Hep AL: %37.3 isabet · ort -39 bps · n=255 (bağımsız 15, alt sınır %28) ⚠️az bağımsız örnek · Trend: %55.9 isabet · ort +19 bps · n=247 (bağımsız 15, alt sınır %39) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %86.9 isabet · ort +163 bps · n=259 (bağımsız 7, alt sınır %41) ⚠️az bağımsız örnek
  - Hep AL: %13.1 isabet · ort -163 bps · n=259 (bağımsız 7, alt sınır %10) ⚠️az bağımsız örnek · Trend: %40.6 isabet · ort +79 bps · n=251 (bağımsız 7, alt sınır %10) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### XAG
- 24s Model: %62.6 isabet · ort +77 bps · n=380 (bağımsız 19, alt sınır %30) ⚠️az bağımsız örnek
  - Hep AL: %37.1 isabet · ort -77 bps · n=380 (bağımsız 19, alt sınır %35) ⚠️az bağımsız örnek · Trend: %60.1 isabet · ort +64 bps · n=351 (bağımsız 19, alt sınır %30) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %54.4 isabet · ort +133 bps · n=384 (bağımsız 8, alt sınır %35) ⚠️az bağımsız örnek
  - Hep AL: %45.6 isabet · ort -133 bps · n=384 (bağımsız 8, alt sınır %16) ⚠️az bağımsız örnek · Trend: %63.7 isabet · ort +215 bps · n=355 (bağımsız 8, alt sınır %59) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

### XAU
- 24s Model: %57.8 isabet · ort +9 bps · n=211 (bağımsız 14, alt sınır %30) ⚠️az bağımsız örnek
  - Hep AL: %42.2 isabet · ort -9 bps · n=211 (bağımsız 14, alt sınır %30) ⚠️az bağımsız örnek · Trend: %56.6 isabet · ort +23 bps · n=196 (bağımsız 14, alt sınır %43) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).
- 72s Model: %40.9 isabet · ort -53 bps · n=215 (bağımsız 7, alt sınır %29) ⚠️az bağımsız örnek
  - Hep AL: %59.1 isabet · ort +53 bps · n=215 (bağımsız 7, alt sınır %19) ⚠️az bağımsız örnek · Trend: %54.0 isabet · ort +11 bps · n=200 (bağımsız 7, alt sınır %29) ⚠️az bağımsız örnek
  - Karar için henüz yeterli bağımsız örnek yok (gereken: 30).

## Rejim bazında (Model)
- Rejim 2: 24s %37.7 isabet · ort -66 bps · n=575 (bağımsız 38, alt sınır %23) · 72s %31.0 isabet · ort -193 bps · n=587 (bağımsız 18, alt sınır %23) ⚠️az bağımsız örnek
- Rejim 3: 24s %70.5 isabet · ort +137 bps · n=1046 (bağımsız 51, alt sınır %49) · 72s %92.1 isabet · ort +400 bps · n=958 (bağımsız 22, alt sınır %76) ⚠️az bağımsız örnek

## Veri sağlığı (faktör bazında erişilebilirlik)
Aşağıdaki faktörler son döngülerin önemli kısmında **veri alamadı** ve skora katılmadı:
- BTC|Küresel Likidite İştahı (HYG/LQD): %12 erişilebilir
- ETH|Kurumsal Kredi & Likidite: %12 erişilebilir
- NQ|Kredi Piyasası Gücü (HYG/LQD): %12 erişilebilir
- SPX|HYG/LQD Kredi Gücü & İştahı: %12 erişilebilir
- XAG|Küresel Kredi & Sanayi İştahı: %12 erişilebilir
- XAG|🥇 Altın Çapa / Beta (Adaptif): %66 erişilebilir
- SPX|ES 4H Anlık Fiyat Hızı: %68 erişilebilir
- NQ|NQ 4H Anlık Fiyat Hızı: %68 erişilebilir
- XAG|Gümüş 4H/24H Trend İvmesi: %68 erişilebilir
- XAU|Altın Hızlı 2H/16H Anlık İvme: %75 erişilebilir

## Durum dosyası olayları (yedekleme / göç)
- Kayıt yok ✅
