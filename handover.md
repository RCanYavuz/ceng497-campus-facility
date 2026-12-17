# handover.md: CENG 497 ekip projesi (yeni sohbet için)

Güncelleme: 17 Aralık 2026. Ayrıntılı geçmiş: `CENG497_Yapilanlar.md`.

## Bu sohbeti açınca yap
1. Faz 1 raporunu oku: https://claude.ai/artifact/LsceTPEyb6FF9fTDQiBN1X (İngilizce, Claude Doc).
2. Karar listesini oku: https://claude.ai/artifact/FhpRDREfJbXh4XagbJuZ2a (Türkçe).
3. Cevapları kısa ve net tut. Bilgisayarda bir şeyi değiştirmeden önce sor, komutları adım adım ver.

## Durum
- Faz 1 teslimi: 24 Aralık akşamı. Faz 2 teslimi: 1 Ocak 2027 23:59 (sistem kapanıyor).
- Rapor bölümleri 1-6 ve 8 yazıldı. Bölüm 0 (takım) ve Bölüm 7 (prototip) boş.
- TDD kodu (FR-08, Python + pytest, 10 test) bitti, `CENG497_TDD_paket.zip` içinde.
- Takım adı ve üye adları cumartesi (19 Aralık) belirlenecek. O zamana kadar A, B, C.

## Yapılacaklar (sırayla)
1. **Prototip (Bölüm 7):** tek sayfa tıklanabilir HTML. Ana akış: sorun bildirme (bina, oda, kategori, açıklama, isteğe bağlı fotoğraf, tehlike işareti, acil durum uyarısı) ve onay ekranı. Giriş ekranı yok. Önce prototipin amacını yaz (örn. ilk kez kullanan biri yardımsız ≤3 dakikada ve ≤6 sayfa yüklemesiyle gönderebiliyor mu, NFR-02). Sahte veri kullan.
2. **Test kâğıdı:** 3 dış testçi için görev listesi ve kayıt tablosu (yalnızca rol, görev, ters giden, değişiklik). İsim yok.
3. Test sonuçlarını Bölüm 7'ye yaz, gerekirse gereksinimleri değiştir.
4. Bölüm 4'e modellerin bulduğu 4 boşluğu ekle (şu an Bölüm 6'da).
5. Bölüm 0'ı doldur (cumartesi sonrası).
6. Raporu PDF'e çevirip 15 sayfayı say. ZIP: `<TakımAdı>_Phase1.zip` içinde `report.pdf`, prototip, model dosyaları.
7. İkinci üye her bölümü inceler (raporda söz verdik). AI kullanım beyanı gerçeğe uymalı.
8. Faz 2: C4 mimari, tasarım sınıfları, 1 desen (öneri: Observer), UI, test planı, kalite/etik, bakım/konfigürasyon, katkılar, `tdd/`.

## Kodlama kısmı (bu sohbette yapılmadı, ayrı sohbette)
`tdd/` paketini kendi bilgisayarında çalıştır (`pip install pytest`, `python -m pytest -v`), çıktıyı `evidence/` ile karşılaştır. Sonra test planı ve izlenebilirlik tablosu (her "must" gereksinim ≥1 test). Herdr'i ikinci ajan olarak denemek istiyor; yalnızca bu ders deposunda.

## Dikkat
- Bu ödev Orkestra projesinin Görev Kaydı'na ve devir notuna işlenmez.
- Technomay, Cypoint ve kişisel veri bu işe girmez. Depoda şifre, anahtar, gerçek kişi verisi, öğrenci numarası olmaz.
- Rapor İngilizce (dersin dili). Karar listesi Türkçe.
- Ders notları: Hafta 1-6, 9-11 elimizde. Hafta 7, 8, 12, 13 sonrası eksik; Hafta 13 haftaya gelecek.
- Gemini/NotebookLM ders notlarına dayanan ikinci göz olarak kullanılıyor. TDD zip'ini ona eklemek ve yalnızca B.2 ile desen sorusunu sormak açık karar.

## Açık kararlar (karar listesinde)
Ekip adı, FR-17, FR-07 (closed yeniden açılmaz), FR-08 e-posta, kapsam ve süreç modeli onayı, risk türü eşlemesi kontrolü, 3 dış testçi, Faz 2 deseni, Gemini ikinci göz, sayfa sınırı, Minimum Rule kontrolü.
