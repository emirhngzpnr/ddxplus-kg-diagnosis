# Beş GraphSAGE readout deneyinin sonuçları

24 Ekim 2026. Seed=42 ilk tarama tamamlandı. Beş koşulun tamamlanma durumu, matris toplamı, Top-1 hesabı ve en iyi epoch seçimi doğrulandı. Resmi doğrulama/test ve ayrılmış confirm grubunda değerlendirme yapılmadı.

| Deney | Epoch / seçilen | Genel yanlış | Akut doğru / 1.317 | Kronik doğru / 2.108 |
|---|---|---:|---:|---:|
| baseline | 5 / 4 | 211 | 1127 | 2092 |
| late_mean | 5 / 5 | 203 | 1134 | 2090 |
| late_meanmax | 5 / 5 | 208 | 1123 | 2096 |
| early_meanmax | 5 / 4 | 205 | 1127 | 2096 |
| question_mean | 5 / 5 | 202 | 1139 | 2086 |

6.392 kişilik dev grubunda tüm koşulların Top-3 başarısı %100. Hiçbir aday önceden belirlenen bütün pilot kabul ölçütlerini geçmedi. Baseline referans koşuludur; kendisine göre iyileşme ölçütlerini geçmemesi başarısız eğitim anlamına gelmez.

question_mean akut doğru sayısını 12 artırdı (+0,91 yüzde puan), kronik doğru sayısını 6 azalttı. Akut precision ve kronik recall düşüşleri belirlenen toleransı aştı. late_mean akut doğru sayısını 7 artırdı (+0,53 yüzde puan), kronik doğru sayısını 2 azalttı; yalnız akut artış hedefi olan +2 yüzde puanı geçemedi. early_meanmax akut sayısını değiştirmeden kronik doğru sayısını 4 artırdı. late_meanmax akut doğru sayısını 4 azalttı.

Zor akut altgrupta 219 hastadan doğru sayıları: baseline 29, late_mean 36, late_meanmax 25, early_meanmax 29, question_mean 41. Kalan zor örneklerde büyük sorun sürüyor.

Karar: tam veri eğitimine otomatik geçilmez, mevcut büyük modeller değiştirilmez ve confirm açılmaz. Planın tekrar aşamasına geçilecekse sınırlı sinyal gösteren late_mean yaklaşımı baseline ile seed=17 ve seed=123 altında karşılaştırılabilir; bu bir kabul kararı değil keşif tekrarları olur. Aynı dev üzerinde tekrar seçim yapılacağı için sonuçlar bağımsız kanıt sayılmaz. Toplu bütün varyant tekrarları şu aşamada gerekçelendirilmedi.

Bu verinin sınıf dağılımı ve sayısı önceki 132.448 kişilik doğrulamadan farklıdır; yüzde başarılar doğrudan kıyaslanmamalıdır. Yeni eğitim başlatılmadı.