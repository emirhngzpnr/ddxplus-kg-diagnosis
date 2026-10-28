# Ayrı deney: önceki düğüm bilgisini koruyan GraphSAGE

22 Ekim 2026. Deney hazır, tam eğitim başlatılmadı. Önceki kabul edilen model `graphsage_full/outputs/best_model.pt` olarak korunur.

## Ne değişiyor?

Mevcut GraphSAGE, her katmanda yeni düğüm temsilini komşuluk işleminin çıktısından oluşturuyor. Bu deneyde aynı katmanın çıktısı ile düğümün katman öncesi temsilinin ortalamasını alıyoruz:

`yeni = dropout(ReLU((GraphSAGE(önceki, kenarlar) + önceki) / 2))`

Bu ek bağlantıya residual (artık/atlama) bağlantısı denir. Mevcut SAGEConv zaten kök düğümün dönüştürülmüş bilgisini kullanır. Eklediğimiz yol, onun yanında önceki temsili doğrudan taşır. Bu nedenle önceki modelin düğüm bilgisini hiç kullanmadığı söylenemez.

Hipotez: Birden fazla katmanda işlem gören cevap ayrıntılarını korumak, ortak cevaplardan oluşan akut–kronik vakaların ayrımını kolaylaştırabilir. Hata incelemesi bilgi kaybının gerçekleştiğini kanıtlamaz. Bu, ayrı bir kontrollü deneydir; iyileşme garantisi yoktur.

Graf şeması, girdiler, 3 katman, 64 boyut, parametre sayısı, batch=16, öğrenme oranı=0.001 ve veri ayrımı aynı. Önceki ağırlıklandırma kullanılmaz; kayıp orijinal modeldeki gibi ağırlıksız çapraz entropidir. Model sıfırdan, seed=42 ile eğitilir. Eski checkpoint üzerinde fine-tuning yapılmaz. GraphSAGE kullanmaya devam ederiz; ayrı MLP veya bilgisiz graf modeli oluşturulmaz.

## Başlatma

Bu klasördeki `baslat.cmd` dosyasına çift tıkla. Python proje `.venv` ortamından çağrılır. CMD içinde başka bir yol yazmana gerek yok.

- Eğitim: 1.020.077 kayıt. Doğrulama: 132.448 kayıt.
- En çok 5 epoch. Doğrulama kaybı iki epoch iyileşmezse erken durur.
- Minimum ağırlıksız doğrulama kaybı, en iyi modeli seçer.
- Test verisi okunmaz.
- Sonuçlar yalnız bu deneyin `outputs` klasörüne yazılır.
- Kesilirse aynı başlatıcı son checkpoint'ten devam eder. Aynı anda iki kez çalıştırma.
- Başarılı bitişten sonra karşılaştırma otomatik çalışır: `outputs/comparison.json`.

## Kabul ölçütleri

Orijinal modele karşı akut recall en az 2 yüzde puan artsın; kronik recall ve akut precision en az %99,5 olsun; iki sınıfın ortalama F1'ı yükselsin; genel macro-F1 en fazla 0,001 düşsün; Top-3 en az %99,99 olsun. Bu ölçütler önceki deneyle aynıdır. Geçilse bile model otomatik olarak eskisinin yerine konmaz; genel sınıf değişimleri incelenir. Aynı geliştirme doğrulamasının tekrar kullanılması bağımsız test kanıtı sağlamaz.

## Kontrol edildi

`check_result.json`: ileri geçiş boyutu ve sonlu değerler, etiketin çıktıyı etkilememesi, hastalık embedding'inden hasta çıktısına gradyan yolu, aynı parametre sayısı, 32 eğitim/32 doğrulama kaydıyla bir epoch çalışma ve eski checkpoint hash'inin korunması. Bu küçük kontrol başarı oranı değerlendirmesi değildir. Tam eğitim henüz yapılmadı.

## Kod

- `residual_model.py`: yalnız değişen ileri geçiş.
- `train_residual.py`: orijinal tam eğitim akışından türetilen bağımsız, devam edilebilir eğitim.
- `compare_results.py`: önceden belirlenen karşılaştırma ölçütleri.
- `baseline_validation.json`: orijinal modelin doğrulama matrisi.

Kaynak: proje içindeki `graphsage_pilot/train_pilot.py`, `graphsage_full/train_full.py` ve yeni hata incelemesi. Bu deney belirli bir makalenin yeniden üretimi olarak sunulmamalıdır.
