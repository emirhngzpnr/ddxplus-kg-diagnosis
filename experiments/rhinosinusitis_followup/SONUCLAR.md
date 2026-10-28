# Akut–kronik rinosinüzit: ağırlıklı deney sonrası inceleme

22 Ekim 2026. Referans model korunuyor: `graphsage_full/outputs/best_model.pt`. Bu çalışmada tam eğitim yapılmadı ve test verisi okunmadı. Ağırlıklı modelin 4.583 akut/kronik doğrulama kaydı için tahminleri yeniden üretildi ve kayıtlı karmaşıklık matrisinin ilgili satırlarıyla birebir doğrulandı. Diğer hastalık sınıfları için yeni hasta düzeyi çıkarım bu incelemenin kapsamında değildir.

## Hasta düzeyinde ne değişti?

| Gerçek sınıf | İki modelde doğru | Eski yanlış, yeni doğru | Eski doğru, yeni yanlış | İki modelde yanlış |
|---|---:|---:|---:|---:|
| Akut rinosinüzit | 1.528 | 11 | 0 | 327 |
| Kronik rinosinüzit | 2.716 | 1 | 0 | 0 |

Kalan 327 akut hastanın hepsinde yeni ilk tahmin kronik rinosinüzit. E_91/E_209 kayıtlı olmayan 622 akut örnekte doğru sayısı 284'ten 295'e çıktı. Önceki tüm sınıflardaki 454 yanlışın 426'ya düşmesinin yalnız 12'si bu iki gerçek sınıfta; diğer sınıflardaki hasta geçişleri ayrıca incelenmedi.

Örnek: `validate:387` kaydında eski model akut skoru yaklaşık 0,112, kronik skoru 0,888 üretiyordu. Ağırlıklı model akut skorunu yaklaşık 0,269'a çıkardı ancak kronik yaklaşık 0,731 ile birinci kaldı. `validate:9158` için akut skor yaklaşık 0,374'ten 0,972'ye yükseldi ve hata düzeldi. Bunlar kalibre edilmiş klinik olasılıklar değildir.

## Hatalar hangi cevaplarda yoğunlaşıyor?

Eğitim verisinde yalnızca bu iki hastalık karşılaştırıldığında akut sınıfta gözlenip kronikte hiç gözlenmeyen tokenlar: E_91, E_209, E_56_@_7, E_56_@_8, E_59_@_5, E_59_@_6. Bunlar evrensel veya klinik olarak akut tanısına özgü bulgular değildir. Özellikle E_209 aşılama durumudur; bu ilişki sentetik veri üretiminin özelliği olabilir.

Devam eden 327 akut hatanın hiçbirinde yukarıdaki tokenlar yok. Ağrı şiddeti E_56 cevapları 2–6; ağrının ortaya çıkış hızı E_59 cevapları 0–4 aralığında. Bu değerler kronik eğitim kayıtlarında da görülüyor. E_59 süre değil, ağrının ortaya çıkış hızıdır; E_58 ise ağrının ne kadar kesin lokalize edildiğidir.

Eğitimden belirlenen, yalnız bir sınıfta gözlenmiş tokenların hiçbirini taşımayan grup:

| Bölüm | Akut | Kronik |
|---|---:|---:|
| Eğitim | 2.240 | 12.985 |
| Doğrulama | 336 | 1.698 |

Bu, ortak cevapları taşıyan eğitim grubunda kronik örneklerin yaklaşık 5,8 kat fazla olduğunu gösterir. Tek token frekansı, cevap birleşimlerinin ayırt edilemeyeceğini veya model için teorik bir başarı tavanını kanıtlamaz. 327 hatanın hiçbirinde kronik eğitim kaydıyla tam token kümesi eşleşmesi yok. İncelenen doğrulama grubunun tamamında yaş+cinsiyet+token bakımından eğitimle tam eşleşme bulunmadı. Yaş/cinsiyet dışarıda tutulduğunda eğitimde iki etikette de görülen bir token kümesi var; etiketler değiştirilmedi.

## Yalnız karar eşiğini değiştirmek yeterli mi?

Eski modelin saklanan akut/kronik skorlarından, yalnız gerçek akut/kronik hastalarda duyarlılık hesabı yapıldı. Aşağıdaki eşik, akut skorunun akut+kronik skor toplamına oranına uygulanır. Bu işlem tanısal bir analizdir; yeni bir model eğitimi veya devreye alınmış karar kuralı değildir. Diğer gerçek hastalık sınıfları dahil olmadığı için genel precision/başarı sonucu çıkarılamaz.

| Eşik | Doğru akut / 1.866 | Doğru kronik / 2.717 |
|---|---:|---:|
| 0,50 | 1.528 | 2.716 |
| 0,20 | 1.545 | 2.715 |
| 0,15 | 1.575 | 2.678 |
| 0,10 | 1.811 | 1.679 |

Akut recall'ı yaklaşık %97'ye taşımak mümkün görünse de bu örnekte 1.038 kronik hasta yanlış hale geliyor. Dolayısıyla yalnız akut oranını yükseltmek, projenin toplam başarısını artırmak değildir. Eşik değiştirilmedi ve doğrulama üzerinden bir eşik seçilip kullanıma alınmadı.

## Sonraki kontrollü deney

`graphsage_residual` klasöründe ayrı bir GraphSAGE deneyi hazırlandı. Her katmanda önceki düğüm temsili ile yeni GraphSAGE çıktısı ortalanır. Amaç, cevap ayrıntılarının katmanlar boyunca korunmasını sınamaktır. Eski SAGEConv zaten kök düğüm bilgisini içerir; bu deney ek bir doğrudan yol sağlar. İnceleme, mevcut modelde bilgi kaybı veya aşırı yumuşama gerçekleştiğini kanıtlamaz.

Yalnız bu bağlantı değişir. Graf, boyut, katman sayısı, parametre sayısı, eğitim/doğrulama bölümleri ve orijinal ağırlıksız kayıp korunur. Ağırlıklı deneyin katsayıları taşınmaz. Aynı başlangıç tohumu kullanılır; eski checkpoint değiştirilmez. Tam eğitimi kullanıcı başlatacak. 32/32 kayıtla işlev kontrolü geçti; bu kontrol başarı kanıtı değildir.

Birincil model seçim ölçütü yine minimum doğrulama çapraz entropisidir. Önceki kabul ölçütleri korunur: akut recall +2 yüzde puan, kronik recall ve akut precision en az %99,5, sınıf çiftinin ortalama F1 artışı, genel macro-F1 kaybı en fazla 0,001 ve Top-3 en az %99,99. Sonuçlar bağımsız test değil geliştirme doğrulamasıdır.

## İncelenebilir dosyalar

- `HASTA_KARTLARI.md`: düzelen 11 ve devam eden 327 akut örneğin bütün kayıtlı cevapları, İngilizce sözlük anlamları ve eski/yeni ilk iki skoru.
- `outputs/paired_patient_records.json`: 4.583 örneğin eşleştirilmiş tahminleri.
- `outputs/token_profiles.json`: eğitim ve hata grupları için token sayımları.
- `outputs/diagnostics.json`: eğitim desteği ve eşik duyarlılığı.
- `outputs/summary.json`: geçiş sayıları, kontrol sonuçları, kaynak model SHA-256 değerleri.
- `analyze.py`, `diagnostics.py`: incelemeyi yeniden üretme kodu.

Referans model SHA-256: `552a768b2794f8ba421f4228feed4c8c687d7bc1bb5f2e81d3f17d50f0d96dda`.
