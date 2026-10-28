# late_mean: üç başlangıçla tekrar sonuçları

24 Ekim 2026. Altı koşunun tamamlanma durumu, matris toplamları ve minimum dev kaybına göre epoch seçimi doğrulandı. Yeni eğitim veya confirm/test değerlendirmesi yapılmadı.

| Seed | Model | Seçilen epoch | Genel yanlış | Akut doğru / 1.317 | Kronik doğru / 2.108 |
|---|---|---:|---:|---:|---:|
| 42 | baseline | 4 | 211 | 1127 | 2092 |
| 42 | late_mean | 5 | 203 | 1134 | 2090 |
| 17 | baseline | 2 | 213 | 1129 | 2090 |
| 17 | late_mean | 5 | 206 | 1128 | 2094 |
| 123 | baseline | 5 | 217 | 1104 | 2107 |
| 123 | late_mean | 5 | 214 | 1116 | 2099 |

late_mean akut doğru sayısını seed=42 için +7, seed=17 için -1, seed=123 için +12 değiştirdi. Ortalama akut recall artışı yaklaşık 0,46 yüzde puan; hedeflenen +2 yüzde puan hiçbir tekrarda sağlanmadı. Seed=123 kronik recall ve akut precision koruma sınırlarını da geçemedi.

Bununla birlikte late_mean tüm üç başlangıçta toplam hata sayısını ve dev kaybını azalttı, akut/kronik çiftinin ortalama F1 değerini yükseltti. Bu küçük genel fayda, akut sorununun çözüldüğü anlamına gelmez. Macro-F1 üç koşunun ikisinde arttı, birinde azaldı.

Aynı dev hastaları tekrar değerlendirildi; sonuçlar yeni bağımsız örneklemler değildir. Üç başlangıç, istatistiksel anlamlılık veya sağlam genelleme kanıtı için yeterli sayılmamalıdır. Başarılar eski tam doğrulamayla doğrudan kıyaslanamaz.

Karar: bu mimariyi akut iyileştirmesi olarak kabul edip tam eğitime taşımak için yeterli kanıt yok. Orijinal ve diğer büyük modeller korunur; ayrılan confirm grubu açılmaz. Yeni deney tasarlanmadan önce ortak bulgulu zor grubun kayıtlardaki ayırt ediciliği değerlendirilmelidir.