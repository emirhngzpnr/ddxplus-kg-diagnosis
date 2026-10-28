# Residual GraphSAGE — Overfitting ve veri sızıntısı kontrol raporu

Tarih: 25 Ekim 2026. İncelenen model: üçüncü büyük eğitim, seçilen 4. epoch.

## Sonuç

İncelenen eğitim eğrilerinde klasik, giderek büyüyen eğitim–doğrulama ayrışması görülmedi. Sabit checkpoint ile aynı değerlendirme yöntemi altında ölçülen 10.000'er kayıtlık örneklerde eğitim doğruluğu %99.66, doğrulama doğruluğu %99.66. Bu kontroller belirgin overfitting iddiasını desteklemiyor; overfitting olmadığını veya gerçek hastalarda genelleneceğini kanıtlamıyor.

Tam hazırlanmış eğitim/doğrulama taramasında birebir ortak model girdisi 0 bulundu. İncelenen kodda doğrudan hedef etiketi sızıntısı saptanmadı. Doğrulamanın geliştirme boyunca tekrar kullanılması ve sentetik verinin aynı üretim düzenini paylaşması önemli değerlendirme sınırlılıklarıdır.

## 1. Kapsam ve doğrulanabilirlik

- Yeni eğitim yapılmadı; model ağırlıkları değiştirilmedi. Test dosyası açılmadı veya değerlendirilmedi.
- Hazırlanmış veri tabanı yalnız train ve validate bölümlerini içeriyor: {'train': 1020077, 'validate': 132448}.
- Üç model/eğitim kodunun, üç metadata dosyasının ve hazırlanan veri tabanının SHA256 değerleri eğitim sırasında kaydedilmiş kimlikle eşleşti.
- Checkpoint SHA256: `99b62ef9d0b08596c1906727728d2bc5c769ab35028376341546c4138cf5f187`.
- Checkpoint epoch alanı: 4.
- Bu, mevcut kod/çıktı denetimidir; bütün geçmiş bilgisayar işlemlerinin bağımsız erişim kaydı değildir. Projenin ilk veri envanterinde test şema/sayım incelemesi yapılmış olmasıyla testte model değerlendirmesi farklıdır.

## 2. Beş epoch'un kayıp eğrisi

| Epoch | Eğitim kaybı | Doğrulama kaybı | Doğrulama Top-1 (%) |
|---|---:|---:|---:|
| 1 | 0.03592313 | 0.01036817 | 99.6693 |
| 2 | 0.01048225 | 0.00994657 | 99.6731 |
| 3 | 0.01007375 | 0.00992831 | 99.6731 |
| 4 | 0.01015970 | 0.00988064 | 99.6814 |
| 5 | 0.01043700 | 0.01158591 | 99.6829 |

Eğitim kaybı, epoch boyunca değişen ağırlıklarla ve dropout açıkken hesaplanmış ortalamadır. Doğrulama kaybı epoch sonundaki tek ağırlık kümesiyle, dropout kapalıyken hesaplanmıştır. Dolayısıyla bu iki sütun tam olarak aynı koşullarda ölçülmüş değildir.

5. epoch'ta eğitim kaybı da doğrulama kaybı da yükseliyor. “Eğitim iyileşirken doğrulama bozuluyor” şeklindeki klasik örüntü burada yok. Önceki mesajdaki yalnız doğrulama artışına dayalı overfitting şüphesi bu ayrıntıyla sınırlanmalıdır. Dördüncü epoch'un minimum doğrulama kaybına göre seçilmesi kayıtlarla uyumludur. Tek bir artış, nedenin kesin olarak overfitting veya optimizasyon dalgalanması olduğunu göstermez.

## 3. Aynı checkpoint ve aynı koşullarda yeni ölçüm

Her bölümden ayrı ayrı, yerine koymadan, eşit seçilme olasılığıyla 10.000 kayıt seçildi. Tohum 20261025; seçilen indeksler dosyalara kaydedildi. Her iki bölüm aynı 4. epoch, batch 16, eval modu ve dropout kapalı koşullarda değerlendirildi. Gradient/optimizer güncellemesi yapılmadı. Cihaz: cuda.

| Ölçüt | Eğitim örneği | Doğrulama örneği |
|---|---:|---:|
| Kayıt | 10000 | 10000 |
| Yanlış | 34 | 34 |
| Top-1 | %99.66 | %99.66 |
| Cross entropy | 0.00902489 | 0.00960835 |
| Top-3 | %100.00 | %100.00 |
| Macro F1 | 0.996186 | 0.995756 |

Eğitim eksi doğrulama doğruluk farkı 0.000 yüzde puandır. Bu yeni örnek ölçümü tam eğitim performansı değildir; 1.020.077 eğitimin tamamı yeniden tahmin edilmedi. Sınıf dağılımları ve zor örnekler örneklemden örnekleme değişebilir; küçük farklardan istatistiksel üstünlük sonucu çıkarılmadı. Nadir sınıflarda örnek macro-F1 oynak olabilir. Önceden kaydedilmiş tam doğrulama ölçümü %99,6814'tür ve bu örnek sonuçları onun yerine geçmez.

## 4. Veri sızıntısı kontrolleri

1. **Tam girdi tekrarı:** 1.020.077 eğitim ve 132.448 doğrulama kaydı yeniden tarandı. İmza yaş, cinsiyet ve sıralı token listesinden oluşuyor; hedef kullanılmıyor. Eğitimde doğrulamayla aynı imzaya sahip kayıt sayısı: 0. Önceden yapılan 5.525 kayıt dışlamasının etkisi hazırlanmış veri üzerinde doğrulandı.
2. **Doğrulama içi tekrar:** 132232 benzersiz girdi, 216 ek tekrar. Bölüm içi tekrar doğrudan train–validation sızıntısı değildir; gözlemlerin bağımsızlığı ve ağırlığı açısından raporlanmalıdır. Veri değiştirilmedi.
3. **Hedef ayrımı:** Encoder.graph yalnız yaş, cinsiyet ve tokenları okuyor. Encoder.labeled hedefi ayrı y alanına koyuyor. Residual forward y alanını kullanmıyor.
4. **Çalıştırılabilir hedef kontrolü:** Bir gerçek eğitim grafında hedef etiketi değiştirildi ve ardından kaldırıldı. CPU üzerinde logits maksimum farkı her iki durumda da sıfır: 0.0, 0.0. Bu örnek testi statik kod incelemesini destekler; bütün olası graf girdilerinin kapsamlı testi değildir. İlk CUDA kontrolündeki tam eşitlik koşulu başarısız oldu; CUDA indirgeme yuvarlaması olası bir neden olduğundan kesin eşitlik kontrolü CPU üzerinde tekrarlandı.
5. **Girdiler:** Hazırlama kodu INITIAL_EVIDENCE ve DIFFERENTIAL_DIAGNOSIS'i model girdisine taşımıyor. Hastanın doğru tanısına özel kenar yok; her graf bütün hastalık düğümlerini içeriyor.
6. **Graf ayrımı:** Her hasta ayrı HeteroData; batch ayrı grafları birleştiriyor, hastalar arasında klinik bağlantı kurulmuyor. Bu denetimde tam batch izolasyon testi yeniden çalıştırılmadı; kod incelemesi ve önceki proje kontrolleri temel alındı.
7. **Metadata:** Sözlük/ölçekler DDXPlus açıklama dosyalarından geliyor. Validation hedeflerinden hastalık–bulgu kenar sıklığı öğrenilmiyor. Sağlanan hastalık–bulgu ilişkilerinin sentetik üretim düzeniyle uyumu başarıyı kolaylaştırabilir; bu doğrudan hasta etiketi sızıntısıyla aynı şey değildir.

Bu tarama yakın/çok benzer kayıtları, aynı sentetik şablondan gelme durumunu veya gerçek kişi kimliğini tespit etmez. Birebir eşleşmenin sıfır olması bütün bağımlılıkların sıfır olduğu anlamına gelmez.

## 5. Sınıf bazında değerlendirme

Kayıtlı tam doğrulama confusion matrix üzerinden 49 sınıfın precision, recall ve F1 değerleri yeniden hesaplandı. En düşük recall değerleri:

| Hastalık | Kayıt | Hata | Recall |
|---|---:|---:|---:|
| Acute rhinosinusitis | 1866 | 327 | %82.48 |
| Unstable angina | 2748 | 50 | %98.18 |
| Acute laryngitis | 3407 | 36 | %98.94 |
| Croup | 267 | 1 | %99.63 |
| Viral pharyngitis | 8246 | 5 | %99.94 |
| Atrial fibrillation | 2609 | 1 | %99.96 |
| Cluster headache | 2841 | 1 | %99.96 |
| Possible NSTEMI / STEMI | 2943 | 1 | %99.97 |

Tam tablo: [SINIF_METRIKLERI.md](SINIF_METRIKLERI.md).

Önceki tüm akut eğitim kayıtları analizinde aynı residual modelin akut recall değeri 11388/13578 = %83.87; tam doğrulamada 1539/1866 = %82,48. Bu önceki analizin sonucu burada kaynak olarak kullanıldı; akut eğitim kayıtlarının tamamı yeniden çalıştırılmadı. Eğitimde de benzer zorluk bulunması, akut hatalarının yalnız eğitimden doğrulamaya geçişte ortaya çıkan bir ezberleme sorunu olmadığını destekler. Temsil, hedef fonksiyonu, sınıf öncülleri veya veri örtüşmesi olası nedenlerdir; hiçbiri tek başına kanıtlanmış değildir.

## 6. Karar ve kalan sınırlar

- Sırf genel doğruluk yüksek diye mevcut modeli reddetmek veya yeniden eğitmek için bu denetimde gerekçe bulunmadı.
- Seçilmiş epoch 4 korunabilir. “Overfitting kesin yok” veya “klinik doğruluk %99,68” denmemeli.
- Doğrulama birçok deneye yön verdiği için sonuçlar geliştirme başarısıdır. Deney sayısı arttıkça doğrulamaya göre seçim yanlılığı riski sürer; bu denetim miktarını ölçmez.
- Akut rinosinüzit hataları, yüksek genel ortalamanın gizlediği gerçek sınıf zayıflığıdır.
- Yakın örnek/şablon bağımlılığı ve kalibrasyon kapsamlı olarak ölçülmedi. Bu kontrol bir dış dağılım veya klinik doğrulama değildir.
- Model, ön işleme ve karar kuralları sabitlendikten sonra, hocanın talimatına uygun bağımsız test değerlendirmesi planlanmalı. Bu denetimde test kullanılmadı.

## Tekrarlama ve dosyalar

`audit.py`: denetim ve 20.000 kayıtlık sabit model değerlendirmesi. `audit_results.json`: sayısal kanıtlar, örnek confusion matrix'leri ve hash kontrolleri. `train_sample_indices.json`, `validate_sample_indices.json`: örnek indeksleri. `report.py`: bu raporu sayısal sonuçlardan üretir. Kaynak eğitim eğrisi: `../graphsage_residual/outputs/results.json`; tam doğrulama matrisi: `../graphsage_residual/outputs/best_validation.json`; önceki akut eğitim analizi: `../training_diagnosis/outputs/summary.json`.
