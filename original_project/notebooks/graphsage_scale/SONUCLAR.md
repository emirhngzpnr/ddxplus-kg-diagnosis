# Daha büyük GraphSAGE denemesi

## Ne yaptık?

Önce küçük denemenin 25 yanlış ilk önerisini inceledik. Bunların 8'i kronik → akut rinosinüzit, 8'i kararsız → kararlı anjina karışıklığıydı. Ayrıntılar `analysis/PILOT_HATA_ANALIZI.md` ve 25 hastanın çözümlenmiş bulguları `analysis/pilot_error_records.json` içinde. Bunlar hata örüntüleridir; modelin neden hata yaptığının nedensel açıklaması değildir.

Resmi eğitim bölümünden 50.000, doğrulama bölümünden 10.000 kayıt sabit tohumlarla rastgele seçildi. Her hastalıktan eşit sayıda seçilmedi; örneklem özgün sıklıkları yaklaşık koruyor. Seçilmiş doğrulama girdileriyle aynı yaş, cinsiyet ve bulguları taşıyan 23 eğitim kaydı bu deneyden çıkarıldı. Etkin eğitim sayısı 49,977. Hiçbir kaynak kayıt taşınmadı veya değiştirilmedi. Bu kontrol yalnız seçilmiş altkümeleri kapsar.

Hasta kayıtları diskte SQLite içinde tutuluyor. Yükleyici bir hastayı okuyup grafını gerektiğinde oluşturuyor; bütün hasta grafları RAM'de biriktirilmiyor. Örnek indeksleri bellekte tutuluyor. Bu düzen büyütülebilir; tam veri seti çalışması henüz yapılmadı.

Model pilotla aynı 3 katmanlı, 64 boyutlu GraphSAGE mimarisi. Eski ağırlıklar kullanılmadan sıfırdan eğitildi. Batch 16, AdamW, öğrenme oranı 0,001. En fazla 5 epoch, arka arkaya 2 epoch doğrulama kaybı iyileşmezse durma kuralı eğitimden önce belirlendi. Seçim ölçütü en düşük doğrulama çapraz entropi kaybı. Test verisi kullanılmadı. MLP veya başka karşılaştırma modeli eğitilmedi.

## Sonuçlar

- Seçilen epoch: 4.
- Top-1: %99.63.
- Top-3: %100.00.
- Top-5: %100.00.
- Macro-F1: 0.9960.
- Doğrulama kaybı: 0.0109.
- Eğitim döngüsü, doğrulamalar ve son tahmin dışa aktarımı: 15.11 dakika.
- İşlem için örneklenmiş en yüksek RAM: 1353.6 MiB.
- PyTorch en yüksek tahsisli GPU belleği: 51.2 MiB.
- PyTorch en yüksek ayrılmış GPU belleği: 76.0 MiB.

RAM ölçümü 0,2 saniye aralıklarla bu Python işleminden alındı; bilgisayarın toplam RAM kullanımı değildir. GPU sayıları tüm ekran kartı kullanımını veya CUDA bağlamını içermez. Süre kurulum ve veri hazırlığını içermez. Bunlar tam veri seti için kesin süre/bellek tahmini değildir.

## Nasıl yorumlayalım?

Bu sonuçlar 10.000 kayıtlık geliştirme doğrulamasına aittir. Model bu doğrulama ile seçildi; bağımsız nihai test sonucu değildir. Pilotun 392 dengeli kaydıyla örneklem ve dağılım farklı olduğu için iki yüzdeyi doğrudan karşılaştırıp yalnızca veri büyüklüğüne bağlayamayız. Bilgi grafının katkısını tek başına bu deney kanıtlamaz.

Seçilmiş doğrulamada sınıf başına 2–655 kayıt var; eğitimde etkin sınıf sayıları 21–3.199 arasında. Dolayısıyla 10.000 toplam kayıt, her hastalık için bol örnek anlamına gelmiyor. Seçilmiş özgün eğitim altkümesinde 81, doğrulamada 3 ek kayıt aynı girdi imzasını paylaşıyor. Bölüm içindeki bu tekrarlar korundu; 10.000 kaydın tamamının benzersiz hasta girdileri olduğu iddia edilmiyor. Dağılımlar ve tekrar sayıları analysis klasöründe kayıtlı.

Sınıf bazında başarı ve en sık karışan tanılar `analysis/SINIF_SONUCLARI.md`, `scale_per_class.json` ve `scale_confusions.json` içinde. Özellikle az kayıtlı sınıfların ölçümleri daha belirsizdir. Resmi hastalık-bulgu sözlüğü sabit önbilgi olarak kullanılmıştır.

Seçilen modelin 37 yanlış ilk önerisinin 24'ü akut rinosinüzit → kronik rinosinüzit, 8'i akut larenjit → viral farenjit, 3'ü kararsız → kararlı anjina, 1'i epiglottit → akut larenjit ve 1'i kronik → akut rinosinüzit yönündedir. Akut rinosinüzit kayıtlarında ilk öneri başarısı 128/152 (%84,21); genel %99,63 oranı bu sınıfı tek başına anlatmaz. Bir sonraki hata incelemesinde öncelik bu gruptur.

## Donanım kararı ve sıradaki adım

Bu ara ölçekli deney yerel RTX 4060 üzerinde tamamlandı. Bu çalışma için ücretli bulut donanımına ihtiyaç çıkmadı; şu aşamada Colab satın almak gerekmiyor. Tam eğitimdeki süreyi ayrıca ölçeceğiz. Her epoch için veri yükleme ve eğitim işlem süreleri `history.json` içinde; bunlar ayrıntılı profiler ölçümü değil, yaklaşık duvar saati ölçümleridir.

Sonraki adım sınıf hatalarını inceleyip aynı veri yükleme düzeniyle kapsamı büyütmek ve eğitim durdurma/model seçme protokolünü korumak. LLM açıklama aşaması henüz yapılmadı.

## Dosyaları kullanma

`04_graphsage_buyuk_deneme.ipynb` kayıtlı sonuçları okur; yeniden eğitim başlatmaz. Şu an tekrar çalıştırman gerekmiyor. `train.py` GraphSAGE tanımı için yanındaki `../graphsage_pilot/train_pilot.py` dosyasını kullanır; iki klasör birlikte tutulmalı. `prepare.py` mevcut veri tabanını, `train.py` tamamlanmış sonucu ezmez. Yeniden deney için ayrı klasör/çıktı konumu kullanın.
