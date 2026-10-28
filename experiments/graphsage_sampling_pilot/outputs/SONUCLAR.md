# Örnekleme pilotu sonuçları

23 Ekim 2026. Yalnız asıl eğitim bölümünden ayrılan 39.249 fit ve 9.887 iç holdout kaydı. İki yeni GraphSAGE modeli sıfırdan üçer epoch eğitildi. Her ikisinde seçilen epoch 3. Aynı mimari, kayıp, başlangıç tohumu ve örnekleme adedi; farklı örnek seçilme olasılıkları. Resmi doğrulama/test kullanılmadı. Önceki üç model değiştirilmedi.

| Ölçüt | Eşit olasılık | Zor akutları sık gösterme |
|---|---:|---:|
| Genel doğru | 9.448/9.887 | 8.140/9.887 |
| Genel doğruluk | %95,56 | %82,33 |
| Akut doğru | 2.403/2.757 | 2.707/2.757 |
| Akut recall | %87,16 | %98,19 |
| Akut precision | %96,90 | %61,62 |
| Kronik doğru | 4.057/4.134 | 2.448/4.134 |
| Kronik recall | %98,14 | %59,22 |
| Top-3 | %100 | %100 |

Zor akut eğitim kayıtlarının örnekleme olasılığı 5,7676 ile çarpıldı. Örnek başına katsayı, kesin tekrar sayısı değildir. Rastgele ve yerine koyarak örnekleme yapıldı. Toplam güncelleme sayısı aynı kaldığı için diğer kayıtların beklenen payı azaldı. Fit zor grupta 1.794 akut, 10.347 kronik vardı; beklenen gösterilme sayıları dengelendi. Klinik veri veya gerçek etiket değiştirilmedi.

Akut doğru sayısı 304 arttı ancak kronik doğru sayısı 1.609 azaldı. Bu sonuç, daha iyi ayrımdan çok akut lehine karar kaymasıyla uyumludur. Kesin neden veya veri setinin teorik başarı sınırı kanıtı değildir. Bu örnekleme ayarı tam eğitime taşınmamalı. Yeni genel skorlar, sınıf dağılımı farklı olduğu için eski 132.448 kişilik doğrulama sonuçlarıyla karşılaştırılmamalı.

İç holdout bu iki yeni modelin optimizasyonunda kullanılmadı, fakat minimum kayıplı epoch seçiminde kullanıldı. Ana train veri kaynağı daha önce eski modellerin eğitiminde yer aldı. Bu çalışma bağımsız nihai test değildir.

Ham sonuçlar: outputs/comparison.json, uniform/results.json, balanced/results.json. Karmaşıklık matrislerinin toplamları ve doğruluk oranları kontrol edildi.
