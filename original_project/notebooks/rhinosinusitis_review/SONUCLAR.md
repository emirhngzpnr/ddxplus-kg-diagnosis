# Akut rinosinüzit: tam modelin hata incelemesi ve tek deney önerisi

22 Ekim 2026. Tam eğitimde seçilen 1. epoch GraphSAGE modeli kullanıldı. Yalnız mevcut eğitim ve doğrulama verisi incelendi; test açılmadı. Eski model değiştirilmedi. Yeni tam eğitim henüz başlatılmadı.

## İnceleme sonucu

Tam doğrulamadaki 1.866 akut ve 2.717 kronik rinosinüzit kaydı yeniden modelden geçirildi. İki sınıfın tahmin dağılımları, tam eğitimin kaydedilmiş karışıklık matrisiyle birebir eşleşti. Böylece 338 akut hata tek tek kayıt kimlikleriyle çıkarıldı.

| Doğrulama grubu | Kayıt | Doğru ilk öneri | Yanlış ilk öneri |
|---|---:|---:|---:|
| Akut, E_91 veya E_209 kayıtlı | 1.244 | 1.244 | 0 |
| Akut, bu iki kod da kayıtlı değil | 622 | 284 | 338 |
| Kronik | 2.717 | 2.716 | 1 |

E_91 ateş sorusu, E_209 aşıların güncel olması sorusudur. “Kayıtlı değil” ifadesi hastada kesinlikle yok anlamına gelmez. Bu iki kodu seçme gerekçesi, kaynak hastalık sözlüğündeki akut/kronik bağlantı farkıdır. Bunun klinik tanı kuralı olduğu iddia edilmiyor.

Akut sınıfında %81,89 olan genel recall, iki kodu taşımayan grupta yalnız **284/622 = %45,66**. Bütün 338 akut hata bu grupta. Dolayısıyla bütün akut sınıfını tek bir başarı oranıyla değerlendirmek sorunun yerini gizliyor.

## Eğitimde bu hastalar var mı?

| Eğitim grubu | Kayıt |
|---|---:|
| Akut, E_91 veya E_209 kayıtlı | 9.186 |
| Akut, bu iki kod da kayıtlı değil | 4.392 |
| Kronik | 20.579 |

Model zor akut grubu hiç görmemiş değil; 4.392 örnekle karşılaştı. Ancak benzer kod yapısındaki kronik kayıtlar yaklaşık 4,69 kat fazla. Bu oran tek başına neden kanıtlamaz; gruptaki örneklerin öğrenme kaybında daha fazla ağırlık almasını kontrollü olarak sınamayı gerekçelendirir.

Yaş ortalamaları zor akut eğitim grubunda 39,77, kronikte 40,56. Bu basit ortalamalar belirgin bir yaş ayrımı göstermiyor; yaşın tüm etkisini dışlamaz. Eğitimde yaş/cinsiyet çıkarılıp yalnız token listesine bakıldığında iki etiketin paylaştığı bir token kümesi var. Bu, tüm model girdileri aynı demek değildir ve etiket değiştirmek için gerekçe değildir.

## Cevap değerlerinde fark var mı?

Evet. Yalnız soru kodları değil, cevap değerleri de incelendi. Örnekler tamamen bu sentetik verinin gözlemleridir:

- Ağrı şiddeti E_56=8: zor akut eğitim grubunda 648 kayıt, kronik eğitimde 0. Yanlış akut doğrulama grubunda 0, doğru zor akut grubunda 83 kayıt.
- Ağrı şiddeti E_56=7: zor akut eğitimde 637, kronik eğitimde 0. Yanlış akut doğrulamada 3, doğru zor akut grubunda 87 kayıt.
- E_182 (yeşilimsi/sarımsı burun akıntısı): zor akut eğitimde yaklaşık %81,35, kronikte %66,57.

Dolayısıyla ateş/aşı kodları olmayınca bütün bilgiler eşit hale gelmiyor. Modelin başka cevap değerlerinden yararlanabileceği örüntüler de var; bunları yeni klinik kurallara veya elle tanı atamaya dönüştürmüyoruz. E_56=7 taşıyan 3 hatalı kayıt, ayırıcı bir örüntü mevcut olduğunda da modelin yanlış sıralayabildiğini gösteriyor. Ayrıntılı tüm token oranları outputs/token_comparison.json içinde.

## Seçilen tek değişiklik: eğitim kaybında alt grup ağırlığı

GraphSAGE mimarisi, özellikler, graf kenarları, veri bölümleri, başlangıç tohumu, optimizer ve eğitim ayarları korunacak. Yeni model sıfırdan eğitilecek. Yalnız eğitim kaybındaki örnek ağırlığı değişecek:

- Zor akut örnek: **2,0**.
- Diğer akut örnek: **0,521881**.
- Diğer bütün hastalıklar: **1,0**.

İkinci katsayı, akut sınıfının toplam ortalama ağırlığını 1'de tutmak için yalnız eğitim sayılarından hesaplandı:

`(13.578 - 2 × 4.392) / 9.186 = 0,521881`

Yani amaç bütün hastalarda daha fazla “akut” demeye zorlamak değil; akut sınıfının kendi içinde zor örneklere daha fazla önem vermek. Bunun kronik yanlışlarını artırması hâlâ mümkün; sonuç kontrol edilecek. İki kat katsayısı önceden sabitlenen tek deney tercihidir; bir katsayı taraması yapılmadı.

Kayıp, `mean(örnek_ağırlığı × çapraz_entropi)` olarak hesaplanır. Tanı etiketi yalnız eğitim kaybı ağırlığını belirlemede kullanılır; hasta girdisine eklenmez. Doğrulama kaybı ve başarı ölçümleri ağırlıksız kalır. GraphSAGE dışında yeni bir karşılaştırma algoritması eğitilmiyor.

## Deney kuralları

Yeni koşu graphsage_weighted klasöründe tutulacak; graphsage_full sonuçları korunacak. 1.020.077 eğitim / 132.448 doğrulama, batch 16, 3 katman, 64 boyut, öğrenme oranı 0,001, dropout 0,1, en fazla 5 epoch ve patience=2 aynı kalacak. Checkpoint seçim ölçütü yine en düşük genel doğrulama kaybı; sonuçtan sonra en uygun epoch seçilerek kıyas yapılmayacak.

Yeni checkpoint'i geliştirme adayı saymak için önceden belirlenen koşullar:

1. Akut recall en az 2 yüzde puan artsın.
2. Kronik recall ve akut precision en az %99,5 olsun.
3. Akut/kronik F1 ortalaması artsın.
4. Genel Macro-F1 en fazla 0,001 azalsın.
5. Top-3 en az %99,99 olsun.

Bu eşikler projenin geliştirme tercihidir; klinik yeterlilik standardı değildir. Bir koşul sağlanmazsa modeli otomatik iyileşmiş kabul etmeyeceğiz. Aynı doğrulama kümesinde geliştirme yapıldığı ve tek tohumlu koşular karşılaştırıldığı için bağımsız test veya istatistiksel üstünlük iddiası olmayacak. Tam %99,63 ara denemesiyle değil, tam veriyle eğitilmiş mevcut modelle karşılaştırılacak.

## Dosyalar ve tekrar üretim

- analyze.py: salt okunur kaynak erişimi ve akut/kronik çıkarımı; yeniden eğitim başlatmaz, analiz çıktılarını yeniler.
- outputs/validation_pair_records.json: 4.583 doğrulama kaydı ve ilk üç skor.
- outputs/acute_errors_338.json: 338 hatanın hasta kimlikleri ve tüm tokenları.
- outputs/token_comparison.json: eğitim ve doğrulama alt gruplarındaki token oranları.
- outputs/candidate_loss_weights.json: yalnız eğitim sayılarından hesaplanan katsayılar.
- 07_akut_rinosinuzit_incelemesi.ipynb: kayıtlı sonuçları gösterir; eğitimi başlatmaz.

Tam denemeyi kullanıcı başlatacak. Başlatma ve kesinti sonrası devam açıklaması graphsage_weighted/BASLATMA_KILAVUZU.md içindedir.
