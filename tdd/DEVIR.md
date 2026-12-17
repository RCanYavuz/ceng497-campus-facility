# Devir notu (yalnızca kodlama kısmı) - CENG 497 Faz 2 TDD

Durum: FR-08 kuralı için 5 TDD döngüsü bitti (kırmızı, yeşil, düzenleme), 10 test geçiyor.
Dil/araç: Python + pytest. Kodu Claude yazdı, kullanıcı kontrol ediyor.

## Kural (FR-08)
Tehlike işaretli (hazard) ve durumu "New" olan kayıt: 30 dk sonra seviye 1 (görevdeki koordinatör + kampüs güvenliği),
60 dk sonra seviye 2 (tesis müdürü). Seviye başına kayıt başına en fazla 1 bildirim.
Atanmış (Assigned) kayıt yükseltilmez. Bildirim başarısız olursa kaydedilmez, sonraki kontrolde (dakikada bir) tekrar denenir.

## Dosyalar
- src/escalation.py: due_escalations (kural), run_check (bildirim + tekrar deneme), LEVELS tablosu
- tests/test_escalation.py: döngü 1-4, tests/test_run_check.py: döngü 5
- evidence/: her adımın gerçek pytest çıktısı (c1_red ... c5_refactor, final_test_output)
- Çalıştır: `pip install pytest` sonra `python -m pytest -v`

## Kalan riskler (README'de adı konmuş)
Saatler "naive" datetime; saat dilimi/yaz saati değişimi sınanmadı.

## Kod kısmında neler yapıldı (güncel: 17 Aralık 2026)
- TDD: FR-08 için 5 döngü, 10 test. Windows'ta `py -m pytest -v` ile doğrulandı; ikinci kez Linux VM'de (Python 3.10.12, pytest 9.2.0) çalıştırıldı, 10/10 geçti, test adları ve sonuç `evidence/final_test_output.txt` ile aynı. Özet: `tdd/CALISTIRMA-OZETI.md`.
- Prototip: `prototype/index.html`, tek sayfa, 5 adım (Konum, Sorun, Ayrıntı, Özet, Onay; Başla ekranı kaldırıldı), giriş yok, sahte veri. Raporla uyum için düzeltildi: FR-15 acil durum notu form ekranlarında hep görünür, FR-01 eksik alan adı mesajda, NFR-04 "kişileri fotoğraflamayın" uyarısı, fotoğraf JPEG/PNG ≤5 MB. Betik jsdom ile denendi; ön deneme bulguları `prototype/pre-test-ai.md` (AI taraması, dış test değildir) ve hepsi giderildi. Tarayıcıda/telefonda elle denenmesi gerek.
- Test kâğıdı: `prototype/test-sheet.md` (3 dış testçi, yalnızca rol; süre ve ekran sayısı onay ekranında görünür). Testler henüz yapılmadı.
- Test planı: `test-plan/TEST-PLAN.md`; izlenebilirlik: `test-plan/TRACEABILITY.md` (13 Must, 33 test durumu; şu an FR-08 otomatik, FR-15 prototip, NFR-02 çalıştırılmayı bekliyor, kalanı Faz 2 kodu gelince).
- Yapay zekâ kullanım kaydı (rapordaki AI notu için): kökte `ai-kullanim-kaydi.md`. Her yeni iş buraya eklenir.

## Bilinen eksikler (FR-08 testleri)
1. Bildirim sahte (fake); gerçek e-posta gönderimi ve "Escalated" etiketi test edilmiyor.
2. Saat dilimi: yaz saati hatası 6. TDD döngüsünde düzeltildi; naive datetime ve yanlış sunucu saati hâlâ sınanmadı.
3. Denetim kaydı için kod yok (FR-14, Should).
Ek testler yazıldı: `tdd/extra_tests/test_escalation_extra.py` (13 test, hepsi geçti). Bunlar TDD kanıtı değil, mevcut davranışı belgeleyen testler (önce kırmızı yazılmadı). Çalıştır: `tdd/` içinden `python -m pytest extra_tests -v`.
**Bulgu (DST) ve düzeltme:** aynı ZoneInfo ile iki saat çıkarılınca Python duvar saatini çıkarıyordu; yaz saati geçişinde 35 gerçek dakika 95 sayılıyordu. 6. TDD döngüsü: önce `tdd/tests/test_time_zones.py` (2 test) kırmızı (`evidence/c6_red.txt`), sonra `_minutes_since` iki saati UTC'ye çevirecek şekilde değişti, yeşil (`evidence/c6_green.txt`). İlk 5 döngü ve kanıtları değişmedi. Toplam 25 test geçti (`evidence/final_test_output_cycle6.txt`). `tdd/README.txt` (eski kalan risk notu) elle güncellenmedi.

## Sıradaki işler
1. Prototipi telefonda dene (özel bağlantı, yalnızca sahibi açar: https://claude.ai/artifact/G5NaUCLFtivQMQFKmTm4c5; testçilere paylaşmak için claude.ai'dan paylaşım ayarı sahibi tarafından yapılmalı), 3 dış testçiyle test et, sonucu rapor Bölüm 7'ye yaz. Hazır metinler: `test-plan/REPORT-NOTES.md`.
2. DST düzeltmesi yapıldı (döngü 6); raporda 6. bölüm ve kalite bölümü buna göre güncellendi, `tdd/README.txt` ve README.md'yi gözden geçir.
3. Herdr'i ikinci ajan olarak yalnızca bu depoda dene; yazdıklarını `ai-kullanim-kaydi.md`'ye ekle.
4. Rapor 8. bölümde AI kullanımını belirt (kayıt dosyasından).
5. Her adımdan sonra commit + push (dal yok, tek dal `main`).

## Yapma
Takım adı, öğrenci numarası, gerçek kullanıcı verisi, şifre/anahtar depoya girmez. Orkestra kayıtlarına bu ödev işlenmez.
