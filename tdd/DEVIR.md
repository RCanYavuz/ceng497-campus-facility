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

## Yeni sohbette yapılacaklar
1. Paketi aç, testleri kendi bilgisayarında çalıştır, çıktıyı karşılaştır.
2. Test planı + izlenebilirlik tablosu (FR-08 -> testler) yaz.
3. herdr ile ikinci bir göz: testleri başka ajana gözden geçirt (Dış ajan yalnızca bu ders deposunda serbest).
4. Rapor 8. bölümde AI kullanımını belirt.

## Yapma
Takım adı, öğrenci numarası, gerçek kullanıcı verisi, şifre/anahtar depoya girmez. Orkestra kayıtlarına bu ödev işlenmez.
