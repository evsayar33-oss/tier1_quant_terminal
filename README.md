# Tier-1 Quant Terminal

## Araştırma Kapsamı ve Kontrol Alanı

- `challenger_report.json` → `independent_rule_windows`: her varlık, vade ve temel yöntem için bağımsız gözlem (exact, active, missing, pending). Veri sonradan gelirse ortak vade beklenmez. Eski tamamlanan bağımsız kayıtlar kümülatif özete taşınır; çözülmemiş kayıtlar silinmez.
- `audit/study-decisions` dalında deney kimliği + başlangıç + bitiş karmasıyla tekil rapor; önceki FINAL yeni deneyi kilitlemez. Eski mühürlü kayıt değişmez. Sabit deneylerin sonuçları araştırma kayıtlarıdır.
- Eski eşleştirilmiş çift sentezi ve PAPER/LIVE onayı değişmez; tüm yüksek dereceli kombinasyonların ölçüldüğü iddia edilmez.
