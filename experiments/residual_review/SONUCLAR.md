# Hasta düzeyinde GraphSAGE deney karşılaştırması

23 Ekim 2026. Yalnız geliştirme doğrulaması incelendi. Yeni eğitim yapılmadı, model değiştirilmedi, test açılmadı.

## Kapsam ve kontrol

Residual modelin karmaşıklık matrisinde hata bulunan sekiz gerçek sınıftaki 24.927 kayıt yeniden değerlendirildi. Bu sınıfların bütün tahmin sayıları kayıtlı matris satırlarıyla birebir eşleşti. Top-5 dışında kalan kayıt, zorunlu olarak Top-1 hatası da olduğu için bu kapsam içinde bulunur. Akut karşılaştırması 1.866 hastanın tamamını içerir. Ağırlıklı ve orijinal modelin akut tahminleri önceki doğrulanmış hasta düzeyi incelemeden alınmıştır.

## Akut hatalar aynı mı?

| Ağırlıklı model → residual model | Hasta sayısı |
|---|---:|
| Doğru → doğru | 1.534 |
| Yanlış → yanlış | 322 |
| Yanlış → doğru | 5 |
| Doğru → yanlış | 5 |
| Toplam | 1.866 |

İki deneyin de 327 hatası var, ancak hata kümeleri birebir aynı değil. Ortak 322 hata orijinal modelde de yanlış. Bu üç modelin aynı altgrupta zorlandığını gösterir. Verilerin ayırt edilemez olduğunu veya erişilebilir başarı tavanını kanıtlamaz.

Yeni modelin ağırlıklı modele göre düzelttiği kayıtlar: validate:15067, validate:22624, validate:48537, validate:57075, validate:110135.

Yeni modelin ağırlıklı modele göre bozduğu kayıtlar: validate:19603, validate:33784, validate:34984, validate:116509, validate:129277.

Örnek: validate:15067 yeni modelde akut 0,5106, kronik 0,4894 skoruyla doğruya geçiyor. Sınırdaki bu örnek, toplam hata sayısı aynı kalsa da kararların değişebildiğini gösteriyor. Model skorları kalibre klinik olasılıklar değildir.

## İlk beş dışında kalan hasta

- Kimlik: validate:88479.
- Sentetik kayıt: 29 yaş, kadın.
- Gerçek veri etiketi: Acute laryngitis (akut larenjit).
- Kayıtlı cevaplar arasında öksürük, sigara kullanımı, çene altında yanma niteliğinde ağrı ve 1 şiddet cevabı var. Diğer cevaplar hasta kartında tam olarak verildi. Kaydedilmeyen belirtilerin yokluğu varsayılmadı.

| Model | İlk tahmin | Gerçek etiketin sırası |
|---|---|---:|
| Orijinal | Chronic rhinosinusitis | 2 |
| Ağırlıklı | Acute laryngitis | 1 |
| Residual | URTI | 6 |

Residual modelin ilk iki skoru URTI 0,69535 ve Bronchitis 0,30379. Aynı kayıt için model sürümleri farklı sonuç veriyor. Bu bir veri etiketinin yanlış olduğuna ilişkin kanıt değildir; etiketi değiştirmek veya hastayı doğrulamadan çıkarmak için gerekçe oluşturmaz. Kayıt özelinde model kararının nedenini bu inceleme ölçmedi; bulgu sıklığı/okuma incelemesi model açıklayıcısı değildir.

## Karar ve sonraki araştırma

Eski model korunmalı. Residual deney, genel doğrulukta küçük artış sağlasa da akut hedefinde ağırlıklı deneyin üzerine çıkmadı ve bazı başka sonuçları geriletti. Bu incelemede ensemble, eşik değiştirme veya yeni eğitim yapılmadı.

Bir sonraki uzun eğitimden önce, üç modelin de kaçırdığı 322 hastanın cevap birleşimlerinin eğitimdeki temsili ve benzer eğitim örneklerinde modelin de hata yapıp yapmadığı ölçülmeli. Eğitimde de aynı altgrupta başarısızsa öğrenme/temsil sorunu; eğitimde başarılı olup doğrulamada başarısızsa genelleme sorunu ihtimali araştırılabilir. Bunlar henüz sınanmamış hipotezlerdir. Aynı doğrulama grubuna tekrar tekrar uyarlama yapıldığı için bağımsız test kanıtı iddiası yapılmamalıdır.

## Dosyalar

- `HASTA_KARTLARI.md`: değişen 10 akut kaydın ve ilk beş dışındaki kaydın cevapları ve model skorları.
- `outputs/summary.json`: kapsam ve tutarlılık kontrolleri.
- `outputs/acute_records.json`: 1.866 akut kayıt, üç modelin tahminleri.
- `outputs/acute_disagreements.json`: kararları farklılaşan 10 akut hasta.
- `outputs/outside_top5.json`: ilk beş dışındaki tek hasta ve üç modelin sıralamaları.
- `outputs/selected_validation_predictions.json`: taranan 24.927 kaydın residual tahminleri.
- `analyze.py`: tekrar üretilebilir inceleme kodu.
