# Eğitim grubunda akut–kronik ayrımı

23 Ekim 2026. Üç dondurulmuş model 34.157 eğitim kaydı üzerinde değerlendirildi. Yeni eğitim yapılmadı. Test verisi açılmadı. Bu ölçüm eğitim verisine ait tanısal kontroldür; bağımsız başarı ölçümü değildir.

## Önemli bulgu

Yalnızca iki sınıfın eğitim verisinde de görülen tekil cevapları taşıyan 2.240 akut hasta için:

| Model | Doğru | Yanlış | Recall |
|---|---:|---:|---:|
| Orijinal | 12 | 2.228 | %0,54 |
| Ağırlıklı | 47 | 2.193 | %2,10 |
| Residual | 50 | 2.190 | %2,23 |

Bu altgrup tüm akut hastalar değildir. Toplam 13.578 akut eğitim hastasında recall sırasıyla %83,52, %83,83, %83,87. Residual model, ayırt edici tekil cevap taşıyan diğer 11.338 akut eğitim hastasının tamamını doğru tahmin ediyor. Dolayısıyla sorun yalnız eğitimden doğrulamaya geçiş sırasında ortaya çıkmıyor; zor altgrupta eğitim performansı da çok düşük.

Ortak cevapları taşıyan kronik eğitim hastalarında doğru sayıları 12.985 üzerinden sırasıyla 12.979, 12.969, 12.968. Bu, modellerin bu grupta büyük ölçüde kronik yönünde karar verdiğini gösterir. Veri/özellik örtüşmesi, öncül sınıf sıklıkları, kayıp hedefi ve temsil kapasitesi olası etkenlerdir; bu analiz tek başına birini kesin neden ilan etmez.

## Sonraki deney neden örnekleme?

Tam yeni eğitimden önce iki fresh GraphSAGE koşusu hazırladık. Aynı orijinal GraphSAGE, aynı başlangıç, aynı güncelleme sayısı ve ağırlıksız kayıp kullanılacak. Yalnız eğitim örneklerinin seçilme olasılığı değişecek. Normal koşuda örnekler eşit olasılıkla; aday koşuda zor akutlar daha sık seçilecek. Her iki koşuda replacement=True olduğundan örnekleme mekanizması aynı, değişen yalnız olasılıklardır. Rastgele örnekleme nedeniyle bir epoch bütün farklı hastaları mutlaka göstermez.

`graphsage_sampling_pilot` yalnız hazırlanmış train bölümünü okur. İçinden 39.249 fit ve 9.887 holdout kaydı ayrıldı. Aynı yaş+cinsiyet+sıralı token imzası iki bölüme dağılmadı. Orijinal doğrulama ve test kullanılmaz. İki model de sıfırdan eğitilir; eski modellerden ağırlık aktarılmadığından pilot holdout'u bu yeni modeller eğitimde görmez. Ancak bu genel veri kaynağı önceki modellerin eğitiminde kullanılmıştır; daha önce hiç incelenmemiş bağımsız nihai test sayılmaz.

Pilot sınıf dağılımı bilerek akut/kronik çiftine odaklanır; diğer 47 sınıfın her birinden en çok 256 fit ve 64 holdout kaydı vardır. Bu nedenle pilot genel doğruluğu tam veri sonuçlarıyla doğrudan kıyaslanamaz. Ayırt edici token listesi ve örnekleme katsayısı yalnız fit kayıtlarından çıkarılır. Fit zor grupta 1.794 akut, 10.347 kronik vardır. Zor akutların örnekleme katsayısı 5,7676, diğer örneklerin katsayısı 1'dir; iki zor grubun beklenen örnek sayıları eşitlenir. Bu yeni klinik bilgi veya hasta kaydı eklemez.

İki koşu üçer epoch çalışır, iç holdout kaybı en düşük checkpoint karşılaştırılır. Pilot kısa olduğu için başarısızlık nihai başarısızlık kanıtı değildir. Akut recall artarken kronik recall/akut precision bozulursa sadece karar sınırını kaydırmış olabiliriz; tam eğitime otomatik geçilmez.

## Hocaya gösterilecek model

Üçüncü model seçilen kontrol noktaları içinde genel doğruluk, macro-F1 ve doğrulama kaybında en iyi; güncel ana deney olarak gösterilmesi makul. Ancak akut için +2 yüzde puan kabul hedefini geçmediği için kabul edilmiş nihai model diye sunulmamalı. Orijinal model referans olarak korunmalı; raporda üç model aynı tabloyla gösterilmeli. Üçüncü modelin akut larenjitte gerilemesi ve tek Top-5 hatası da belirtilmeli. Bir modeli otomatik devreye alma veya eski modeli silme yapılmadı.

Kaynaklar: `outputs/summary.json`, `outputs/patient_predictions.json`; tekrarlanabilir kod: `analyze.py`.
