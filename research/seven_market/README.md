# Yedi piyasa: emirsiz işlem kartı (v0.1)

**Durum:** Çevrimdışı, sentetik veride doğrulanmış araştırma çekirdeği. Gerçek sinyal, kârlılık, broker entegrasyonu, ürün erişimi ya da gerçekleşmiş dolum kanıtı değildir. Mevcut Tier-1 akışı ve araştırma kayıtları değiştirilmez.

| Araştırma varlığı | Ayrı modellenen ürün | İzlenecek olaylar |
| --- | --- | --- |
| BTC, ETH | BTC-USD, ETH-USD spot | FOMC, CPI, istihdam, borsa ve düzenleyici duyuruları |
| NQ, SPX | CME MNQ, MES; endeks seviyeleri dolum değil | Makro takvim ve büyük ağırlıklı bilanço olayları |
| BRENT | ICE Brent B, belirli vade; WTI Brent yerine geçmez | EIA stokları (ABD bağlamı), OPEC kararları, arz ve lojistik olayları |
| XAU, XAG | COMEX MGC, SIL; spot referansları dolum değil | Dolar/faiz ve makro; gümüşte endüstriyel talep olayları |

Ürün adayları: [CME MNQ](https://www.cmegroup.com/markets/equities/nasdaq/micro-e-mini-nasdaq-100/specs), [CME MES](https://www.cmegroup.com/markets/equities/sp/micro-e-mini-sandp-500/specs), [CME mikro metaller](https://www.cmegroup.com/markets/microsuite/metals), [ICE Brent](https://www.ice.com/products/219), [EIA yayın takvimi](https://www.eia.gov/petroleum/supply/weekly/schedule.php), [Fed takvimi](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm), [BLS yayın takvimi](https://www.bls.gov/schedule/2026/).

## Nasıl çalışır

- Günlük trend ve 4 saatlik kırılım bir başlangıç hipotezidir. Spot sadece long; vadeli sözleşmelerde iki yön ayrı raporlanır. Sinyal, azami giriş, stop ve politika özeti önceden dondurulur; stop ve 2R hedefi, gerçekleşen model girişine göre ölçülür.
- Dört eşleşmiş senaryo: sabit hedef/takip stopu × olay filtresi yok/var. Filtresiz senaryo kontrol grubudur. Eksik takvim filtresiz senaryoda saklanmaz; filtreli senaryo bekler. Olay filtresi 60 dakika önce ile 4 saat sonrası için araştırma varsayımıdır; haberin yönünü puanlamaz.
- Ürün ve kapanış zamanı aynı olmayan fiyatla simüle etme. Tam 4 saatlik takvim dilimleri beklenir; kısa kapanışlarda veya seans kesintilerinde mum icat edilmez. Fiyat sınırını geçen açılışta pas. Stop ve hedef bir mumda görülürse muhafazakâr stop önceliği. Olumsuz boşlukta açılış fiyatı; hedef boşluğunda fazladan fiyat avantajı yazılmaz. Vadeler birbirine eklenmez.
- Maliyet girdisi gerçek ürün ve kaynağa bağlı olmalıdır: komisyon, spread ve kayma. 1× ve 2× ayrı gösterilir, 2× veto değildir. Kart özeti değişikliği saptar; belge imzası veya kaynağın gerçekten yetkili olduğuna dair kanıt değildir. Kimlik ve takvim makbuzlarını doğrulayan bağlayıcılar henüz kurulmadı.

## Çalıştır

`python -m unittest -v` ve `python make_demo.py > synthetic_example.json && python research_card.py synthetic_example.json`. Örnekteki fiyat ve saatler tamamen yapaydır.

## Üretime geçmeden önce

1. BTC/ETH için gerçek spot venue ve bağımsız fiyat kontrolü; vadeli tarafta gerçek vade, tick/çarpan, seans ve tatil, uzlaşma, vade geçişi ve sözleşme düzeyi fiyat hakkı. CFD kullanılacaksa ilgili brokerın geçmiş kotasyonu/finansmanı ayrı profil; burada futures ile eşitlenmez. Veri çıkmazsa sonuç `INPUT_UNVERIFIED`, sıfır getiri değil.
2. Temel/haber tarafında önce resmî ilk yayın ve ilk görülme saati; ayrı yön hipotezleri için önceden saklanan beklenti veya kaynak. Makro sürpriz, arz değişimi ve risk filtresi aynı test yerine geçmez.
3. Portföy katmanı: en az BTC/ETH ve NQ/SPX ortak risk kümeleri; XAU/XAG ve çapraz varlık duyarlılığı da izlenir. Gelecek aşamada sözleşme çarpanı, kontrat adedi, nakit/teminat, toplam risk, günlük zarar ve işlem engeli. Bu çekirdek pozisyon tahsisi yapmaz.
4. Numune dışında kronolojik doğrulama → yeni veriyle emirsiz ileri test → bağımsız yeniden ölçüm. Aynı fırsatta nakit/basit kontrol, maliyet sonrası getiri, isabet, kapsama, gerileme, belirsizlik ve veri kesintisi ayrı raporlanır. Araştırma kâr garantisi değildir.

### Listed futures: expiry horizon (futures policy V2)

Before a listed-contract card can freeze, the predecision calendar receipt
must include `forward_slots`: exactly 13 ordered, non-overlapping, full
four-hour slots starting at the registered entry open. The entire horizon
must finish on or before that contract's verified guard. The code requires
the complete 13th slot because the current replay reads its opening price
from a completed bar. Calendar gaps between slots are allowed; shortened
slots, unknown schedules and horizons that cross the guard are not scored.
The replay calendar is compared to the frozen schedule. Old futures cards
remain intact but are not scored under V2. Spot card identities are unchanged.
This is calendar eligibility, not verification of actual prices or fills.
