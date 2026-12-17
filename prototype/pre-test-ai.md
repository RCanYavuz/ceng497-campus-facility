# Prototip ön deneme (AI betik taraması, 17 Aralık 2026)

**Bu bir dış test değildir ve NFR-02 kanıtı değildir.** Claude prototipi üç ayrı kişi gibi betikle (jsdom, başsız tarayıcı) baştan sona tıkladı. Claude prototipi bildiği için süre ve "takılma" ölçülemez; yalnızca mantık, mesaj ve ekran sayısı kontrol edildi. Gerçek tarayıcı ve telefon denemesi yapılmadı.

## Üç senaryo
| Senaryo | Görev | Tıklama/seçim | Gösterilen ekran sayısı | Bitti mi | Not |
| --- | --- | --- | --- | --- | --- |
| T1 öğrenci, acelesi var | Görev 1, hatasız | 9 | 6 | Evet | Tam sınırda: 6 ekran |
| T2 idari personel, dikkatsiz | Görev 1; boş geçiyor, bina değiştiriyor, geri dönüyor | 18 | 10 (2 geri dönüş dahil) | Evet | Hata mesajları doğru; değerler geri dönünce korundu |
| T3 akademisyen, temkinli | Görev 2 (tehlikeli) | 10 | 6 | Evet | Uyarılar göründü |

## Çalışanlar
- Boş alan mesajları alanın adını veriyor (FR-01): "Missing: Building, Room or area." ve benzerleri.
- Yalnızca boşluktan oluşan açıklama reddediliyor.
- Bina değişince oda sıfırlanıyor; geri gidince kategori ve açıklama korunuyor.
- Acil durum notu (FR-15) 2. ekrandan 5. ekrana kadar hep görünüyor.
- Tehlike işaretlenince uyarı çıkıyor, özet ekranı ve onay ekranı bunu "urgent" gösteriyor.
- Fotoğraf adımında "kişileri fotoğraflamayın" uyarısı var (NFR-04).
- Metin kontrastı: gövde 15.65:1, gri metin 5.38 ila 5.83:1, hata metni 6.05:1, beyaz/mavi 6.35:1; hepsi 4.5:1 üstünde (NFR-06; bağlantılar ve yer tutucu kontrol edilmedi).

## Bulunan sorunlar ve öneriler
1. **Ekran sayısında hiç pay yok (en önemli).** En iyi yol tam 6 ekran; NFR-02 sınırı 6 sayfa yüklemesi. Gerçek sistemde sunucu tarafı doğrulama hatası veya geri tuşu fazladan sayfa yüklemesi sayılırsa sınır aşılır (T2: 10). Öneri: Başla ekranını kaldır (form doğrudan konumla başlasın) ya da Sorun ve Ayrıntı ekranlarını birleştir. Böylece en iyi yol 5 ekran olur.
2. **Odak kaybı (doğrulanmadı).** Her adımda sayfa içeriği yeniden çiziliyor; klavye veya ekran okuyucu kullanan biri odağın başa döndüğünü görebilir. NFR-06 klavye ölçütü için gerçek tarayıcıda denenmeli.
3. **Zorunlu alan işareti yok.** Hangi alanların zorunlu olduğu yalnızca hata verince anlaşılıyor. Öneri: etiketlere "(required)" ekle. Fotoğraf zaten "(optional)" etiketli.
4. **Oda listesi bina seçilene kadar kapalı.** İlk kez kullanan biri neden kapalı olduğunu anlamayabilir. Öneri: kapalıyken "Choose a building first" yaz.
5. **Acil durum notu ve tehlike uyarısı aynı numarayı iki kez gösteriyor** (4. ekran). Karışıklık çıkarmıyor ama gerçek testte sorulmalı: "Hangisini okudunuz?"

## Gerçek testte özellikle gözlenecekler
Ekran sayısı (geri dönüşler dahil), tehlike kutusunun anlaşılması, oda listesinin kapalı olması, zorunlu alanların fark edilmesi, telefonda (360 px) kullanım.

## Düzeltmeler ve yeniden deneme (17 Aralık 2026, aynı gün)
Beş bulgunun hepsi prototipte giderildi:
1. Başla ekranı kaldırıldı; form doğrudan konum ekranıyla açılıyor. En iyi yol artık **5 ekran** (sınır 6, bir pay var). Süre ilk dokunuşta başlıyor.
2. Her adım değişiminde başlık odağı alıyor (klavye ve ekran okuyucu için). Gerçek tarayıcıda doğrulanmadı.
3. Zorunlu alanların etiketlerine "(required)" eklendi.
4. Bina seçilmeden oda listesi "Choose a building first" diyor.
5. Tehlike uyarısındaki ikinci numara kaldırıldı; acil durum numarası yalnızca sayfa üstündeki notta.

Aynı üç senaryo yeniden betikle çalıştırıldı:
| Senaryo | Sonuç |
| --- | --- |
| T1 öğrenci, hatasız | Bitti, **5 ekran** |
| T2 dikkatsiz personel | Bitti, 9 ekran (geri dönüşler dahil) |
| T3 akademisyen, tehlikeli | Bitti, uyarılar ve "urgent" göründü |

T2 hatalı yolda hâlâ 6'yı aşıyor; gerçek sistemde hata ve geri dönüşlerin sayfa yüklemesi sayılıp sayılmayacağı tasarım kararı olarak kalıyor. Bu da yine dış test kanıtı değildir.
