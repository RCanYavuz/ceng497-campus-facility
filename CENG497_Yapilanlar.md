# CENG 497 ekip projesi: yapılanlar (17 Aralık 2026)

Sistem: Campus Facility Issue Reporting System (kampüste arıza bildirme sistemi).
Bu dosya o güne kadar yapılanları açıklar. Devam etmek için `handover.md` dosyasına bak.

## 1. Teslim tarihleri
- Faz 1 (40 puan): 24 Aralık akşamı. Rapor en fazla 15 sayfa PDF + prototip.
- Faz 2 (60 puan): 1 Ocak 2027, 23:59 (Teams'te yükleme sistemi o tarihte kapanıyor). Rapor en fazla 20 sayfa PDF + `tdd/` kaynak kodu.
- Takım 3 kişi. Üye adları ve takım adı cumartesi (19 Aralık) belirlenecek. Raporda şimdilik A, B, C yazıyor.

## 2. Faz 1 raporu (Claude Doc, İngilizce)
Bağlantı: https://claude.ai/artifact/LsceTPEyb6FF9fTDQiBN1X

Hazır bölümler:
- **1. Kapsam ve paydaşlar:** 4 rol (Reporter, Facilities coordinator, Technician, Department administrator), dolaylı paydaşlar, kapsam dışı.
- **2. Süreç modeli:** artımlı geliştirme, 2-7 günlük iterasyonlar; iterasyon planı tablosu.
- **3. Gereksinimler:** FR-01..FR-17 ve NFR-01..NFR-09 ("shall" kalıbı, NFR sınıfları, kabul ölçütleri). En riskli fonksiyon FR-08 için yapılandırılmış şartname ve karar tablosu.
- **4. Doğrulama:** 5 kontrol (validity, consistency, completeness, realism, verifiability).
- **5. Risk kaydı:** R1-R10, ders notundaki 6 risk türüyle eşlendi; strateji tanımları dersteki gibi (avoidance olasılığı, minimization etkiyi düşürür); Minimum Rule uygulandı.
- **6. Modeller:** bağlam modeli, kullanım durumu diyagramı, FR-08 sıralama diyagramı, issue durum diyagramı. Modellerin bulduğu 4 boşluk tablo halinde.
- **8. Kaynak ve AI kullanım beyanı.**

Henüz boş: Bölüm 0 (takım ve bölüm sorumluları), Bölüm 7 (prototip ve değerlendirme).

## 3. Modellerin bulduğu 4 boşluk ve yapılan değişiklikler
Bu değişiklikler ekip tarafından onaylanmalı (karar listesinde):
1. FR-08 uyarıları e-postayla gider (bağlam modeli).
2. Yeni FR-17: koordinatör atanmış issue'yu başka teknisyene aktarabilir (kullanım durumu).
3. FR-08'de önce bildirim, başarılıysa kayıt (sıralama diyagramı). Bu kodla birebir aynı.
4. FR-07: Closed issue yeniden açılmaz, bildiren yenisini açar (durum diyagramı).

## 4. Ders notlarıyla yapılan düzeltmeler
Gemini/NotebookLM denetiminden ve Hafta 3 ve Hafta 6 notlarından gelenler: "shall" kalıbı, NFR sınıfları, risk türleri, strateji tanımları, FR-08 karar tablosu, FR-09 onarım süresi (Resolved − Created), MoSCoW'da Won't, NFR-02'de testçi sayısı, FR-14 ve NFR-06 kabul ölçütleri.
Hafta 13 (test/TDD), Hafta 7 ve sonraki haftaların notları henüz gelmedi.

## 5. TDD paketi (Faz 2, FR-08 kuralı)
Dosya: `CENG497_TDD_paket.zip` (sohbete gönderildi). Python + pytest.
- `src/escalation.py`: `due_escalations` (kural), `run_check` (bildirim + yeniden deneme).
- `tests/`: 10 test, hepsi geçiyor.
- `evidence/`: 5 döngünün her adımının (kırmızı, yeşil, düzenleme) gerçek pytest çıktısı.
- `README.txt`: çalıştırma komutları ve kalan risk (saat dilimi/yaz saati sınanmadı).
- `DEVIR.md`: yalnızca kodlama kısmı için devir notu.
- Git geçmişi: adım başına bir commit.
- Çalıştırma: `pip install pytest`, sonra `python -m pytest -v`.

5 döngü: (1) 30 dk'da seviye 1, (2) sınırlar ve koşullar (hazard değil, atanmış, 29:59), (3) seviye başına tek kayıt, (4) 60 dk'da seviye 2 ve geriye dönük yakalama, (5) bildirim hatasında kayıt yok ve yeniden deneme.

## 6. Karar listesi
https://claude.ai/artifact/FhpRDREfJbXh4XagbJuZ2a (Türkçe). Ekip adı, FR-17, FR-07, FR-08 e-posta, süreç modeli onayı, risk türü eşlemesi, prototip testçileri, tasarım deseni, Gemini ikinci göz, sayfa sınırı, Minimum Rule kontrolü.

## 7. Prototip kararı
Şartname: ana akışın (sorun bildirme) UI prototipi, belirtilmiş bir amaçla. Figma, başka bir araç ya da kâğıt serbest. En az 3 dış kişiyle test; raporda yalnızca roller, görevler, ters giden şeyler ve değişiklikler.
Karar: tıklanabilir HTML. Giriş ekranı yok, doğrudan bildirim formu ve onay ekranı. Ben (Claude) yazacağım.

## 8. Planın gelişimi
- 17-19 Aralık: iterasyon 0 (kapsam, süreç, gereksinimler) - büyük ölçüde bitti.
- 20-21 Aralık: doğrulama, risk, modeller, prototip v1.
- 22-24 Aralık: prototip testi (3 dış kişi), son düzeltme, Faz 1 teslimi.
- 25-28 Aralık: mimari, tasarım, desen (Faz 2).
- 29 Aralık - 1 Ocak: test planı, kalite, bakım, Faz 2 teslimi.

## 9. Kurallar
- Bu ödev Orkestra projesinin Görev Kaydı'na ve devir notuna işlenmedi (kullanıcı kararı).
- Depoda ve raporda gerçek kişi verisi, şifre, anahtar, takım üyelerinin adları ve öğrenci numaraları olmaz.
- Raporda AI kullanımı beyan edilmiş (Claude). Her AI'lı bölümü sahibi üye kontrol etmeli.
