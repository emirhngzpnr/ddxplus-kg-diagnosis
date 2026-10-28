# Tam eğitim öncesi veri ve graf kontrolü

22 Ekim 2026. Bu aşamada eğitim yapılmadı. Eğitim ve doğrulama bölümleri denetlendi; test arşivi açılmadı. Önceki model ve sonuçları korundu.

## Eğitim kaydı sayısı ve 5.525 sayısının anlamı

| Sayı | Anlamı |
|---|---|
| 1.025.602 | Resmi eğitim bölümünün toplam hasta kaydı |
| 132.448 | Resmi doğrulama bölümünün toplam hasta kaydı |
| 5.525 | Aynı yaş, cinsiyet ve sıralanmış bulgu tokenlarıyla doğrulamada da bulunan eğitim kayıtları |
| 1.020.077 | Bu eşleşen eğitim kayıtları dışlanırsa tam eğitimde kullanılabilecek kayıt sayısı |
| 49.977 | Önceki ara denemede gerçekten eğitilen kayıt sayısı; tam eğitim değildir |

5.525 küçük bir eğitim altkümesi değildir; gelecekteki tam eğitimden dışlanması önerilen tekrar kayıtlarının sayısıdır. Kaynak dosyalar değiştirilmedi. Hariç tutulacak özgün satır kimlikleri `outputs/exclude_train_matching_validation.json` içinde. Yeni eğitim yükleyicisi bu listeyi uygulamalı; liste oluşturulması önceki eğitimleri geriye dönük değiştirmez.

İmza, modelin gördüğü yaş, cinsiyet ve sıralanmış bulgu tokenlarından oluşturuldu. PATHOLOGY etiketi imzaya dahil edilmedi. Bu kontrol aynı kişi kimliğini veya tıbben benzer vakaları değil, birebir aynı model girdilerini arar. INITIAL_EVIDENCE ve DIFFERENTIAL_DIAGNOSIS mevcut model girdisinde olmadığı için imzaya dahil edilmedi.

## Tam taramanın bulguları

- İki bölüm arasında 4.403 benzersiz ortak girdi imzası var.
- Bu imzalara 5.525 eğitim ve 4.471 doğrulama kaydı karşılık geliyor. Bölüm içi tekrarlar nedeniyle sayılar aynı olmak zorunda değil.
- Eşleşen girdiler arasında farklı tanı etiketi bulunmadı.
- Eğitim içinde 995.779 benzersiz girdi ve 29.823 ek tekrar kaydı var.
- Doğrulama içinde 132.232 benzersiz girdi ve 216 ek tekrar kaydı var.
- Her bölümün kendi içinde de aynı imzaya farklı tanı verilmiş grup bulunmadı.

Önerilen kural: doğrulamayı sabit tutup yalnız onunla eşleşen eğitim kayıtlarını dışla. Bölüm içi tekrarları bu aşamada otomatik silme. Hastaları bölümler arasında taşıma. Böylece kaynak ayrımı korunurken değerlendirmeye giren aynı girdinin eğitimde bulunması önlenir. Kaynak arşiv SHA256 değerleri ve gerçekten açılan iki arşivin yolları `source_manifest.json` içinde.

## Önceki %99,63 sonucu etkileniyor mu?

Önceki 49.977 kayıtlık eğitim ile onun 10.000 kayıtlık doğrulaması arasında ortak girdiler zaten dışlanmıştı. Bu sonuç için yeni bir doğrudan girdi tekrarı saptanmış değil.

Ancak önceki eğitimin 236 kaydı, doğrulamanın tamamında bulunan girdilerle eşleşiyor. Bu yüzden eski modeli tüm 132.448 doğrulama kaydında değerlendirip aynı bağımsızlık varsayımını yapamayız. Bu 236 sayısı yeni bir yanlış tahmin sayısı değildir. Tam eğitimde yeni dışlama listesiyle sıfırdan eğitim ve geniş doğrulama yapılmalıdır. Bütün bu ölçümler geliştirme doğrulamasıdır; nihai test değildir.

## Çok cevaplı soruların ağırlığı

Mevcut graf her cevabı ayrı gözlem düğümü yapıyor. Hasta düğümüne gelen mesajların ortalaması alındığı için, aynı sorunun k cevabı ve toplam n gözlem varsa o grubun doğrudan ortalamadaki payı k/n olur. Bu yalnız yapısal katsayıdır; model önem puanı veya kararın kesin açıklaması değildir. Önceki katmanlar ve öğrenilen dönüşümler de çıktıyı etkiler.

Örneğin 12 gözlemden 4'ü aynı soruya aitse, bu grup doğrudan mesaj ortalamasının 4/12'sini oluşturur. Yalnız bir cevabı olan başka bir soru 1/12 pay alır. Soru başına eşit toplama alternatifi farklı bir temsil tercihidir; otomatik olarak daha doğru olduğu söylenemez.

10.000 doğrulama kaydında E_55 ağrı yeri grubunun ortalama doğrudan payı, 37 hata kaydında %22,20, doğru kayıtlarda %14,67 idi. Gruplar aynı hastalık dağılımına sahip değildir; bu fark E_55'in hataya neden olduğunu kanıtlamaz.

## Sabit ağırlıkla hassasiyet deneyi

Mevcut checkpoint'in ağırlıkları değiştirilmeden, yalnız gözlemden hastaya toplamada her soru grubuna eşit toplam ağırlık verildi. Diğer ilişki toplamaları korundu. Üç katmanda aynı değişiklik uygulandı; optimizer veya yeniden eğitim kullanılmadı. Bu, yeni eğitilmiş bir modelin karşılaştırması değildir.

| Ölçüm | Mevcut model | Sabit ağırlık, eşit soru toplama |
|---|---:|---:|
| Top-1 | %99,63 | %99,31 |
| Yanlış ilk öneri | 37 | 69 |
| Top-3 | %100 | %99,98 |

Önceki 37 hatanın 8'i düzeldi, önceden doğru olan 40 kayıt yanlış oldu: 37 - 8 + 40 = 69. Dolayısıyla bu değişikliği mevcut modele doğrudan uygulamıyoruz. Farklı bir toplama biçimine alışmış sabit ağırlıklar üzerinde ölçüm yapıldı; bu sonuç alternatifin yeniden eğitilirse başarısız olacağını da kanıtlamaz.

Manuel eşit-gözlem toplamasının SAGEConv sonucuyla eşleştiği ve mevcut modelin 10.000 kayıtlık skorlarının yeniden üretildiği kontrol edildi. Ayrıntılar `question_weighting_summary.json` ve hasta bazında `question_weighting_records.json` içinde.

## Sıradaki eğitim

Mevcut GraphSAGE tasarımı korunarak 1.020.077 uygun eğitim kaydıyla, kaynak doğrulama bölümünü sabit tutan tam eğitim hazırlanabilir. Bu yaklaşık bir milyon kayıtlık eğitim henüz başlatılmadı. Yeni koşu ayrı klasörde, kesinti sonrası devam edilebilen checkpoint ve açık veri dışlama kaydıyla çalışmalıdır. Model seçimi doğrulama kaybına göre yapılmalı; test dosyası açılmamalıdır. Soru başına eşit ağırlık seçeneği ancak ayrı ve önceden tanımlanmış bir GraphSAGE deneyi olarak yeniden eğitilerek değerlendirilebilir.

## Dosyalar

- `audit_train_validation.py`: yalnız train/validate arşivlerini tarar; mevcut indeksin üzerine yazmaz.
- `inspect_question_weighting.py`: kayıtlı modeli yeniden eğitmeden doğrulama üzerinde hassasiyet inceler; analiz çıktılarını yeniler.
- `outputs/duplicate_summary.json`: tekrar ve bölüm sayıları.
- `outputs/exclude_train_matching_validation.json`: gelecekteki eğitim için dışlama kimlikleri.
- `outputs/train_validate_index.sqlite`: kaynak satır, etiket ve girdi özeti indeksi; ham hasta grafları içermez.
- `outputs/source_manifest.json`: açılan kaynaklar, dosya özetleri ve sınıf sayıları.

Kodlar mevcut `graphsage_scale` ve `graphsage_pilot` klasörlerine komşu konumda tutulmalıdır. Test erişiminin olmaması bu aşama için geçerlidir; ilk tarihsel veri denetiminde testin yapısının incelendiği önceki raporda açıklanmıştır.
