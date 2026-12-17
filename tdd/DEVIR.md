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
- Prototip: `prototype/index.html`, tek sayfa, 6 adım (Başla, Konum, Sorun, Ayrıntı, Özet, Onay), giriş yok, sahte veri. Raporla uyum için düzeltildi: FR-15 acil durum notu form ekranlarında hep görünür, FR-01 eksik alan adı mesajda, NFR-04 "kişileri fotoğraflamayın" uyarısı, fotoğraf JPEG/PNG ≤5 MB. Betik jsdom ile denendi; tarayıcıda elle denenmesi gerek.
- Test kâğıdı: `prototype/test-sheet.md` (3 dış testçi, yalnızca rol; süre ve ekran sayısı onay ekranında görünür). Testler henüz yapılmadı.
- Test planı: `test-plan/TEST-PLAN.md`; izlenebilirlik: `test-plan/TRACEABILITY.md` (13 Must, 33 test durumu; şu an FR-08 otomatik, FR-15 prototip, NFR-02 çalıştırılmayı bekliyor, kalanı Faz 2 kodu gelince).
- Yapay zekâ kullanım kaydı (rapordaki AI notu için): kökte `ai-kullanim-kaydi.md`. Her yeni iş buraya eklenir.

## Bilinen eksikler (FR-08 testleri)
1. Bildirim sahte (fake); gerçek e-posta gönderimi ve "Escalated" etiketi test edilmiyor.
2. Saat dilimi / yaz saati sınanmadı (naive datetime).
3. Denetim kaydı için kod yok (FR-14, Should).
Ek testler gerekirse `evidence/` bozulmasın diye ayrı klasöre yazılır; henüz yazılmadı, mod seçilmedi.

## Sıradaki işler
1. Prototipi tarayıcıda dene, 3 dış testçiyle test et, sonucu rapor Bölüm 7'ye (rapor başka sohbette).
2. Ek FR-08 testleri (eksik 1 ve 2) için mod seç ve yaz.
3. Herdr'i ikinci ajan olarak yalnızca bu depoda dene; yazdıklarını `ai-kullanim-kaydi.md`'ye ekle.
4. Rapor 8. bölümde AI kullanımını belirt (kayıt dosyasından).
5. Her adımdan sonra commit + push (dal yok, tek dal `main`).

## Yapma
Takım adı, öğrenci numarası, gerçek kullanıcı verisi, şifre/anahtar depoya girmez. Orkestra kayıtlarına bu ödev işlenmez.
