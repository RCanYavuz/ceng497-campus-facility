# Prototip test kâğıdı (3 dış testçi)

**Amaç (NFR-02):** İlk kez kullanan biri, yardım almadan, en fazla 3 dakikada ve en fazla 6 sayfa yüklemesiyle bir sorun bildirebiliyor mu?

**Not:** Prototipteki veriler sahte, hiçbir şey gönderilmez. İsim, numara veya kişisel bilgi yazmayın ve kaydetmeyin. Testçi yalnızca rolüyle anılır.

## Test yapan kişi için kurallar
- Testçiye prototipi tanıtmayın, yönlendirmeyin, ipucu vermeyin. Yalnızca "ne düşündüğünü sesli söyle" deyin.
- Süre testçinin ilk dokunuşunda (ilk seçim veya yazı) başlar ve onay ekranında biter; onay ekranının altında süre ve gösterilen ekran sayısı (geri dönüşler dahil) görünür. Form doğrudan 1. adımla açılır, başlangıç ekranı yoktur.
- Takıldığı yeri, ne dediğini ve neye tıkladığını yazın. Yardım ederseniz "yardım alındı" işaretleyin (bu başarı sayılmaz).

## Testçiye okunacak görevler
1. Mühendislik Binası'nda (Engineering Building) 101 numaralı odada tavandaki lamba yanıp sönüyor. Bunu bildirin.
2. Kütüphanede (Library) bir çalışma odasında kablolar açıkta, birinin çarpılma riski var. Bunu **tehlikeli** olarak bildirin ve bildirim sonunda size ne söylendiğini anlatın.
3. (İsteğe bağlı) Az önce gönderdiğiniz bildirimin referans numarasını bulup okuyun.

## Kayıt tablosu (her testçi için bir satır)
| Testçi | Rol (öğrenci / akademik / idari / diğer) | Görev 1 bitti mi (E/H, yardımlı mı) | Görev 1 süre / ekran sayısı | Görev 2 bitti mi (E/H, yardımlı mı) | Görev 2 süre / ekran sayısı | Nerede takıldı | Ters giden / anlaşılmayan | Ne değişmeli |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 |  |  |  |  |  |  |  |  |
| T2 |  |  |  |  |  |  |  |  |
| T3 |  |  |  |  |  |  |  |  |

## Bitirme soruları (testçiye)
1. Tehlike kutusunu işaretleyince çıkan uyarı anlaşılır mıydı? (E/H, neden)
2. Hangi adım gereksiz veya belirsizdi?
3. Eksik gördüğünüz bir alan var mıydı?

## Başarı ölçütü
3 testçinin en az 2'si görev 1'i yardımsız, ≤3 dk ve ≤6 sayfa yüklemesinde bitirirse NFR-02 karşılanmış sayılır. Aksi halde takılma noktaları Bölüm 7'ye yazılır ve gereksinim/prototip güncellenir.
