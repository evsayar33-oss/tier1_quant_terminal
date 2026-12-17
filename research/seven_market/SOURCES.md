# Kaynak denetimi ve sanal risk katmanı, 17 Aralık 2026

Bu değişiklik çevrimdışı çalışır. Mevcut Tier‑1 otomasyonuna, broker emirlerine veya veri yayınlarına bağlanmaz. Kaynak kontrolleri üretim çalışması veya ileri test değildir.

| Varlık | Bu kontrolde doğrulanan | Açık kalan |
| --- | --- | --- |
| BTC ve ETH | Alpaca US her sembolde 56/56 gün ve 62/62 kapanmış 4 saatlik pencere verdi. Sınırlı bir örnekte iki yönlü kotasyon ve işlem kayıtları da döndü. | [Alpaca](https://docs.alpaca.markets/us/docs/market-data-faq) mumları kotasyon orta fiyatı içerebilir. Gerçek işlem fiyatı ve dolum kanıtı değildir. [Alpaca düşük hacim taker tarifesi](https://docs.alpaca.markets/us/docs/crypto-fees) işlem başına 25 bp; iki taker işlemi yaklaşık 50 bp, spread ve kayma hariç. Hesaba özel maliyet veya tüm günün ortalama spread’i olarak kullanılmaz. |
| NQ ve SPX | [MNQZ6 9 Kasım](https://historicalfuturesdata.com/en/browse/MNQ) ve [MESZ6 6 Kasım](https://historicalfuturesdata.com/en/browse/MES) ayrı, vade tanımlı tarihsel örnekleri. İki dosyada da sınırlı Range isteği HTTP 206 ve Parquet imzası verdi. | Tüm satırlar doğrulanmadı, örnek günleri farklı, güncel ya da düzenli veri akışı değil. [CME gecikmeli ekran fiyatı](https://www.cmegroup.com/trading/about-quotes.html) referans amaçlı. |
| XAU ve XAG | MGC ve SIL 10 saniye örnek dosyaları erişilebilir, OHLC alanları mevcut. | Örnek dosyasında vade kimliği doğrulanmadı; spot, sürekli seri veya bu örnekler doluma akmaz. |
| BRENT | [ICE spesifikasyonu](https://www.ice.com/products/219), gecikmeli referans ve [EIA arşivi](https://www.eia.gov/petroleum/supply/weekly/archive/2026/2026_12_16/download/summary.txt). | EIA ABD petrol bağlamıdır, Brent fiyatı değildir. Güncel ve düzenli, ücretsiz, tam vade bazlı ICE intraday kaynak doğrulanmadı. |
 
**Üst kaynak adayı:** [Databento CME/ICE](https://databento.com/futures) ve [ICE Brent BRN ürün kataloğu](https://databento.com/catalog/ifeu/IFEU.IMPACT/futures/BRN). Tarihsel veri ve bir kerelik kredi olabilir; kalıcı ücretsiz sayılmaz. Ücret, kullanım hakkı ve ICE B → BRN sözleşme/vade eşleşmesi doğrulanmadan açılmaz. [CME DataMine](https://www.cmegroup.com/datamine/datamine-api.html) satın alınmış geçmiş veri için alternatif.

## Haber kanıtı

- Gerçek EIA metni doğrudan okunup ayrıştırıldı: 11 Aralık haftası ticari ham petrol stoku 2,1 milyon varil azalarak 422,5 milyona indi. Arşivi sonradan okumak, yayının o gün ilk görüldüğünü ispatlamaz. Ayrıştırıcı, yalnızca zaman damgası kanıtı geldiğinde gerçek yayın saati kabul eder.
- [BLS 4 Aralık](https://www.bls.gov/news.release/archives/empsit_12042026.htm) ve [Fed 9 Aralık](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm) resmi gerçekleşen yayın örnekleri. Fed doğrudan çalışma ortamında HTTP 403 verdi, kaynak sayfası web üzerinden okunabildi. Üretim ortamı doğrulanmış değildir. [OPEC duyurusu](https://www.opec.org/pr-detail/628-29-november-2026.html) gün düzeyinde bağlam; baştan bilinmiş kesin dakika değil.
- Beklenti yoksa gerçekleşen değer raporlanır ama sürpriz veya al/sat yönü çıkarılmaz. Sürpriz için aynı gösterge, dönem ve birim; yayın öncesi zaman damgası ve doğrulanmış kaynak şart. Sürpriz işareti bile tek başına varlık yönü sayılmaz.

## Ortak sanal risk

BTC/ETH, NQ/SPX ve XAU/XAG ortak limit gruplarıdır; Brent ayrı enerji grubu. Aynı nakit/teminat, toplam açık risk, günlük zarar ve grup limiti yeni pozisyon için birlikte kontrol edilir. Kendi bütçesi girilmemiş hesapta pozisyon boyutu üretilmez. Vadeli ürünler tam kontrat, spot piyasa nakit sınırı kullanır. Stop riski, varsayılan maliyet ve ek boşluk tamponu modellenir; boşlukta zarar daha büyük olabilir. Kontrol tek bir sanal kartı ölçer, emir vermez ve fırsatları eşzamanlı olarak tahsis eden bir portföy motoru değildir. Üretimde semboller arası atomik bütçe takibi ve gerçek kontrat teminatı ayrıca doğrulanmalı.

`research_card.py` isteğe bağlı `release`, `expectation` ve `scenario_risk` girdilerini ayrı raporlar. Kaynak denetimi durumları gerçek dolum bayrağını hiçbir zaman açmaz.
