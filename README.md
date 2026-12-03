# Tier-1 Quant Terminal

## Araştırma Kapsamı ve Kontrol Alanı

- `challenger_report.json` → `independent_rule_windows`: her varlık, vade ve temel yöntem için bağımsız gözlem (exact, active, missing, pending). Veri sonradan gelirse ortak vade beklenmez. Eski tamamlanan bağımsız kayıtlar kümülatif özete taşınır; çözülmemiş kayıtlar silinmez.
- `audit/study-decisions` dalında deney kimliği + başlangıç + bitiş karmasıyla tekil rapor; önceki FINAL yeni deneyi kilitlemez. Eski mühürlü kayıt değişmez. Sabit deneylerin sonuçları araştırma kayıtlarıdır.
- Eski eşleştirilmiş çift sentezi ve PAPER/LIVE onayı değişmez; tüm yüksek dereceli kombinasyonların ölçüldüğü iddia edilmez.

### Yüksek dereceli ileri araştırma

`challenger_report.json` → `higher_order`: 3..n taban kuralından tüm alt kümeler, her oy eşiği (1..k), her karşıt doğrulama ankrajı ve yön tersi. Rütbe sayısı `4*k*C(n,k)`; tüm katalog önceden sabitlenir. `challenger_evidence.json` → `higher_order` gerçek ilk-gözlenen bit maskelerini, eksik sinyali, kesin fiyat uçlarını ve rütbe ilerlemesini saklar; 16.000 satırlık eski sınır bu yeni kaynak arşivini silmez. Her kombinasyon kendi geçerli, örtüşmeyen ileri penceresini kullanır. `python challenger_higher_order.py --size 3 --rank 17 --asset BTC --horizon 4` herhangi bir rütbenin kesin gözlem özetini yeniden hesaplar. Katalog boyutu ölçülmüş rütbe sayısı değildir. Sadece araştırma; işlem onayı yok.


## Araştırma kapsamı — ortak Superlab kontrolü

- [Native research Actions](../../actions/workflows/native_strategy_research.yml): `research_scope.json` teknik, temel/olay, hesaplama, yön, işlem, sentez, bağımsız doğrulama ve kapasite boyutlarını ayırır. `IMPLEMENTATION_PRESENT_NOT_TEST_PROOF` gerçek test sonucu değildir.
- Yerel veri yalnız kendi repo iş akışında; tek gerçek kaynak, sınırlı iş paketleri, mevcut guardian arşivi. PAPER ve LIVE onayından bağımsız.
- Mevcut kapsam motorları kendi katalog ve ileri kanıt kapılarıyla çalışmaya devam eder.
