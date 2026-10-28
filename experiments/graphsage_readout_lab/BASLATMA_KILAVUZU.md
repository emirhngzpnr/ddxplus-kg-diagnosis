# Beş GraphSAGE deneyini başlatma

Bu klasördeki `baslat.cmd` dosyasına çift tıkla. Tek başlatıcı sırasıyla baseline, late_mean, late_meanmax, early_meanmax ve question_mean koşullarını çalıştırır. Bir koşul bitince otomatik sonrakine geçer.

Her koşul en fazla 5 epoch sürer; iki epoch dev kaybı iyileşmezse erken durabilir. Toplam en fazla 25 epoch görmen normal. Toplam süreyi ilk koşulun süresine göre tahmin edebiliriz; şimdiden kesin süre verilmiyor. Tam 1 milyonluk eğitim yerine 51.082 fit kaydı kullanılır.

## Sonuçları nerede göreceğim?

- `outputs/seed_42/comparison.json`: tamamlanan koşulların ortak karşılaştırması.
- `outputs/seed_42/<koşul>/results.json`: seçilen epoch, bütün epochlar ve ölçümler.
- `outputs/seed_42/<koşul>/best_model.pt`: o koşulun en iyi modeli.
- `outputs/seed_42/<koşul>/progress.json`: ilerleme.
- `audit/HASTA_CIFTLERI.md`: benzer akut/kronik eğitim hastaları.
- `DENEY_PLANI.md`: neyi neden değiştirdiğimiz ve değerlendirme kuralları.

Bitince bana “beş deney tamamlandı” demen yeterli; dosyaları karşılaştırabiliriz. İlk tur sonunda seed=17/123 tekrarları veya tam eğitim otomatik başlamaz.

## Kesilirse

Aynı başlatıcıyı yeniden aç. Bitmiş koşulları atlar, yarım koşuyu son kayıt noktasından sürdürür. Kayıt her 500 batch ve epoch sonunda alınır. Aynı anda ikinci bir başlatıcı açma. Eğitim sürerken `train.py`, `models.py`, `common.py`, model bağımlılıkları veya veri dosyalarını değiştirme; kimlik kontrolü değişiklik halinde devam etmeyi reddeder.

## Kodlar

- `models.py`: karşılaştırılan son tahmin temsilleri.
- `train.py`: eğitim, checkpoint, değerlendirme ve karşılaştırma.
- `prepare.py`: yalnız asıl train bölümünden grup temelli ayırım.
- `audit.py`: graf aktarımı ve benzer hasta çiftleri.

Diğer üç büyük model ve durdurduğumuz örnekleme deneyi korunur. Burada kayıp ağırlıklandırma veya zor akutları sık örnekleme uygulanmaz. Resmi test ve doğrulama dosyaları açılmaz. `confirm.json` ilk turda değerlendirilmez.
