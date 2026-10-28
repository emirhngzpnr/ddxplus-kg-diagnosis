# GraphSAGE başlangıç denemesi

Bu klasör yalnız bilgi grafı tabanlı GraphSAGE denemesini içerir. MLP veya alternatif model karşılaştırması yapılmaz. Bu deneme tam veri setinde başarı iddiası taşımaz.

## Donanım ve başlangıç seçimi

- AMD Ryzen 7 7435HS, 8 çekirdek / 16 iş parçacığı.
- Yaklaşık 16 GB fiziksel RAM.
- NVIDIA RTX 4060 Laptop GPU, 8188 MiB VRAM.
- Python 3.11.8, projenin mevcut `.venv` ortamı.
- Başlangıç modeli: 64 boyutlu temsiller, 3 GraphSAGE katmanı, batch 16, dropout 0.1.
- AdamW, öğrenme oranı 0.001, weight decay 0.0001, çapraz entropi, 5 epoch.

Bu ayarlar başlangıç hipotezidir. İleride daha büyük örneklemde doğrulama sonuçlarına göre ayarlanacaktır.

## Küçük veri seçimi

Resmi eğitim bölümünün tamamı üzerinde her hastalık için 32, doğrulama bölümünde her hastalık için 8 kayıt reservoir örneklemesiyle seçilir. Eğitim 1568, doğrulama 392 kayıttır. Kayıt kimlikleri özgün bölüm ve sıfır tabanlı satır indeksini içerir.

Orijinal ayrım değişmez. Test dosyası bu aşamada okunmaz. Seçilen iki grubun yaş, cinsiyet ve sıralanmış bulgu tokenlarından üretilen imzaları karşılaştırılmıştır; ortak girdi yoktur. Bu kontrol bütün veri setinde tekrar olmadığı iddiası değildir.

Dengeli örneklem, nadir hastalıkları ilk denemede temsil etmek içindir; doğal hastalık sıklığına göre sonuç vermediği için rapordaki ölçümler nihai değerlendirme olarak kullanılmamalıdır.

## Sayısal özellikler

Hasta: `[yaş/100, M_göstergesi, F_göstergesi]`.

Bulgu: öğrenilen bulgu kimliği temsili ve `is_antecedent` göstergesi.

Gözlem: öğrenilen soru-değer çifti temsili, bulgu kimliği temsili, `[is_default, is_antecedent, ölçekli_sayısal_değer, sayısal_mı]`.

Hastalık: her hastada aynı 49 hastalık kimliği için öğrenilen temsiller. Gerçek tanıya göre düğüm seçimi yapılmaz.

Sayısal cevabın ölçeği metadata içindeki olası değerlerden gelir; yaş için sabit 100 böleni kullanılır. Test verisinden istatistik öğrenilmez. Kategorik ve çoklu cevaplar kendi soru-değer kimlikleriyle korunur. Default gözlemler ayrı bir bayrak taşır. Bu ilk sürüm başlangıç bulgusu alanını kullanmaz.

## İlişkiler ve bilgi akışı

Hastalık-semptom, hastalık-öykü, bulgu-üst bulgu, gözlem-bulgu ve hasta-gözlem ilişkilerinin her biri için ters yön de bulunur: toplam 10 ilişki türü.

Her katmanda ilişki başına ayrı `SAGEConv` vardır. Bir ilişkinin komşuları ortalama ile toplanır; ilişki çıktıları da ortalama ile birleştirilir. Üç katman hastalık → bulgu → gözlem → hasta yolunu mümkün kılar. Bu, heterojen graf üzerinde ilişki bazlı GraphSAGE uyarlamasıdır.

Hasta ve hastalık arasında gerçek tanıyı veren kenar yoktur. `graph()` fonksiyonu hedef etiketi okumaz. `labeled()` fonksiyonu etiketi ayrı `y` alanına koyar; model yalnız özellik ve kenar alanlarını okur.

Resmi sözlükteki beş eksik grup referansı için kenar kurulmaz. E_16'nın kaynaklar arasındaki tür uyuşmazlığı sessizce yeniden etiketlenmez; bulgu türü evidence dosyasından, ilişki adı conditions dosyasından gelir.

## Kontroller

- Hedef etiket değişince özelliklerin değişmemesi.
- Tek hastadan 49 sonlu skor çıkması.
- Hastalık temsillerinden hasta çıktısına sıfır olmayan gradyan: bilgi yolu bağlı mı?
- Eğitim kaybının sonlu kalması; geri yayılım ve optimizasyon.
- En iyi doğrulama kaybındaki modelin kaydedilip yeniden yüklenmesi.

Bu kontroller tıbbi doğruluk veya tüm veri sızıntısı ihtimallerinin elendiği anlamına gelmez. CUDA toplama işlemleri nedeniyle sabit tohum bit düzeyinde determinizm garantisi vermez.

## Çalışma dosyaları

`prepare_pilot.py`: pilot kayıtlarını seçer. Yeniden çalıştırılması örnek dosyalarını yeniler.

`train_pilot.py`: küçük denemeyi eğitir; mevcut pilot sonuçlarını yeniler.

`03_graphsage_ilk_egitim.ipynb`: kaydedilmiş sonuçları açıklar, modeli yükleyip tek örnekte çalıştırır. Yeniden eğitim başlatmaz.

`outputs/best_model.pt`: model durumu, ayarlar, sınıflar ve özellik sözlükleri.

`outputs/results.json`: ortam, epoch ölçümleri, kontrol sonuçları ve bellek/süre ölçümü.

`outputs/validation_predictions.json`: doğrulama skorları. Skor sırası `feature_schema.json` içindeki `classes` listesidir.

`requirements_lock.txt`: çalıştırılan ortamın paket sürümleri.

## Kaynaklar

- GraphSAGE: https://arxiv.org/abs/1706.02216
- PyTorch kurulum: https://pytorch.org/get-started/locally/
- PyG temel kurulum: https://pytorch-geometric.readthedocs.io/en/latest/install/installation.html

Modelin sonuna eklenen doğrusal sınıflandırma katmanı 49 skor üretir; ayrı bir MLP karşılaştırma modeli değildir. LLM açıklama katmanı bu denemenin parçası değildir.
