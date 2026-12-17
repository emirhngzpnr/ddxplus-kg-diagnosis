# GraphSAGE duyarlılık analizi · 17 Aralık 2026

[Üç vaka](duyarlilik.html) · [Akut](akut.html) · [Akut ve kronik](karsilastirma.html) · [22 sorunun tamamı](tum_rapor.html)

HTML dosyalarını indirip tarayıcıda açın. Kasım ayındaki danışman raporunun devamıdır. Model aynı epoch 4 ağırlıklarıyla çalıştı. Test kullanılmadı.

Her denemede bir sorunun tüm cevapları silinerek hasta grafı yeniden kuruldu. 1.866 akut ve 2.717 kronik kayıtta 78.569 deneme yapıldı. En çok ilk tahmin değişikliği görülen sorular aşağıdadır.

| Kod | İlk tahmin değişti | Akut düzeldi | Akut bozuldu | Kronik bozuldu |
|---|---:|---:|---:|---:|
| E_55 | 2559 | 326 | 1 | 2232 |
| E_209 | 293 | 0 | 293 | 0 |
| E_91 | 160 | 0 | 160 | 0 |
| E_56 | 130 | 3 | 127 | 0 |
| E_59 | 114 | 4 | 108 | 2 |

E_209, E_91, E_56 değerleri 7–8 veya E_59 değerleri 5–6 işaretlerinden en az biri bulunan 1.530 akut kaydın tümü doğru tahmin edildi. Kalan 336 akut kaydın 327’si kronik tahmin edildi. Örüntü doğrulama sonuçları incelenerek keşfedildi. Sentetik üretime özgü ilişkiler araştırılmalı. Cevap silmek olumsuz cevap vermekle eşdeğer değildir ve tutarsız girdiler yaratabilir. Bu deney nedensellik veya klinik geçerlilik göstermez.

## Yeniden çalıştırma

[Kurulum ve ayrı aktarılan model dosyası](../docs/KURULUM.md) hazır olduğunda depo kökünde üç vaka için aşağıdaki komutları kullanın. PNG üretimi için Chrome veya Edge gerekir. RAPORU_URET.py yalnız üç vaka HTML dosyasını üretir. Birleşik danışman raporu arşiv sürümüdür.

~~~powershell
python RAPORU_URET.py
python xai_analiz/xai_gozlem.py
~~~

Toplu analiz için proje ön işlemesinden çıkan patients.sqlite dosyasını local_data/ altına yerleştirin. Etkin Python ortamında depo kökünden sırayla çalıştırın. Betikler mevcut rapor çıktılarını günceller.

~~~powershell
python xai_analiz/kontrol.py
python xai_analiz/akut.py
python xai_analiz/kronik.py
python xai_analiz/akut_rapor.py
python xai_analiz/karsilastirma.py
python xai_analiz/cevaplar.py
python xai_analiz/tum.py
python xai_analiz/tum_rapor.py
~~~

kontrol.py doğrulama bölümünden vaka.json üretir. 132.448 kayıtta 132.232 farklı girdi ve farklı etiket taşıyan sıfır ortak girdi bulundu. Birebir eşleşme yakın benzerlikleri kapsamaz.
