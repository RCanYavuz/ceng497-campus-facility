# Yapay zekâ kullanım kaydı (CENG 497 kodlama kısmı)
Raporun "AI use" notu için. Ajanın yazdığı/yaptığı her şey buraya eklenir.

| Tarih | Ajan/araç | Ne yaptı | Çıktı dosyası | Kim kontrol etti |
| --- | --- | --- | --- | --- |
| 2026-12-17 | Claude (Sonnet 5.5) | handover.md, tdd/DEVIR.md, karar-listesi.md okundu | - | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | tdd testleri Linux VM'de çalıştırıldı (10/10 geçti), evidence ile karşılaştırıldı, özet yazıldı | tdd/CALISTIRMA-OZETI.md | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | Tıklanabilir HTML prototip (6 ekran, sahte veri) ve 3 testçi için test kâğıdı yazıldı | prototype/index.html, prototype/test-sheet.md | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | Faz 1 raporundaki gereksinimler okundu; prototip FR-15, FR-01, NFR-04 ile uyumlu hâle getirildi (acil durum notu hep görünür, eksik alan adı, fotoğraf uyarısı); jsdom ile betik kontrolü yapıldı | prototype/index.html | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | Test planı ve izlenebilirlik tablosu yazıldı (13 Must, 33 test durumu) | test-plan/TEST-PLAN.md, test-plan/TRACEABILITY.md | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | tdd/DEVIR.md kod kısmı devir notu güncellendi (yapılanlar, eksikler, sıradaki işler) | tdd/DEVIR.md | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | Ek FR-08 testleri yazıldı (14 test, DST riski bulundu, src değişmedi); test planı, izlenebilirlik ve DEVIR.md güncellendi | tdd/extra_tests/test_escalation_extra.py, test-plan/*, tdd/DEVIR.md | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | Prototipin kopyası özel sayfa olarak oluşturuldu (testçiler telefondan açsın diye); rapor için not dosyası yazıldı (TDD özeti, DST riski, AI beyanı taslağı, Bölüm 7 şablonu, testçi daveti) | test-plan/REPORT-NOTES.md | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | Prototip için AI betik taraması (3 senaryo, jsdom), dış test değildir; bulgular yazıldı | prototype/pre-test-ai.md | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | Ön deneme bulguları giderildi: prototip 5 ekrana indirildi, zorunlu alan işareti, oda ipucu, odak yönetimi, tekrar eden numara kaldırıldı; senaryolar yeniden denendi; test kâğıdı ve planlar güncellendi; özel sayfa yenilendi | prototype/*, test-plan/*, tdd/DEVIR.md | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | Proje yönergesine (brief) göre test planı dört seviyeye (birim, entegrasyon, sistem, kabul) ve izlenebilirlik tablosu istenen sütunlara getirildi (TC-35 eklendi); bir sayfalık kullanıcı yardım metni taslağı yazıldı | test-plan/*, prototype/USER-HELP.md | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | Faz 2 raporunun İngilizce ilk taslağı Claude Doc olarak yazıldı (mimari, tasarım, desen, arayüz, test planı, TDD, kalite, bakım, AI notu; C4 ve sınıf diyagramları); ekip adları, yansıtma, ekran görüntüleri ve dış test sonuçları boş bırakıldı | Claude Doc: CENG 497 Phase 2 Report (artifact/7PJmcG1vu2NGQDE8zVXiPk) | bekliyor |
| 2026-12-17 | Claude (Sonnet 5.5) | Yaz saati hatası kullanıcı isteğiyle düzeltildi: 6. TDD döngüsü (2 yeni test önce kırmızı, sonra `_minutes_since` UTC); xfail testi kaldırıldı; test planı, izlenebilirlik, notlar, DEVIR güncellendi; kök README.md yazıldı | tdd/src/escalation.py, tdd/tests/test_time_zones.py, tdd/evidence/c6_*.txt, final_test_output_cycle6.txt, README.md | bekliyor |
