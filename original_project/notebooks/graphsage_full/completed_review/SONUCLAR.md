# Tam GraphSAGE eğitimi sonuç incelemesi

22 Ekim 2026. Kullanıcının başlattığı eğitim tamamlandı. Bu incelemede yeni eğitim veya test değerlendirmesi yapılmadı.

Eğitim: **1,020,077** kayıt. Doğrulama: **132,448** kayıt. Süre: yaklaşık **2 saat 11 dakika** (kaydedilen çalışma süresi; duraklamalar hariç). Kaynak bölümler korundu; doğrulamayla aynı girdiyi taşıyan 5.525 eğitim kaydı dışlandı.

## Seçilen model

- Seçilen epoch: **1**.
- Doğru ilk öneri: **131,994/132,448 (%99.6572)**.
- Yanlış ilk öneri: **454**.
- Kaydedilmiş Top-3 ve Top-5: **%100**.
- Macro-F1: **0.995508**.

Bunlar geliştirme doğrulaması sonuçlarıdır. Bağımsız nihai test sonucu ve klinik başarı iddiası değildir. Önceki 10.000 kayıttaki 37 hata ile buradaki hata sayısı aynı örneklemde hesaplanmadığından doğrudan karşılaştırılmamalıdır.

## Neden 5 yerine 3 epoch? Neden ilk model seçildi?

En fazla 5 epoch ve ardışık 2 epoch doğrulama kaybı iyileşmezse durma kuralı eğitimden önce belirlendi. En düşük doğrulama kaybı ilk epoch’ta elde edildi. İkinci ve üçüncü epoch’ta bu kayıp iyileşmediği için erken durma çalıştı. Bu hata veya yarıda kalma değildir.

| Epoch | Eğitim kaybı | Doğrulama kaybı | Top-1 | Yanlış ilk öneri |
|---|---:|---:|---:|---:|
| 1 | 0.029633 | 0.010456 | %99.6572 | 454 |
| 2 | 0.012112 | 0.010513 | %99.6572 | 454 |
| 3 | 0.011984 | 0.011011 | %99.6685 | 439 |

Üçüncü epoch’ta Top-1 daha yüksek (439 hata), ancak kayıp daha yüksek. Çapraz entropi yalnız ilk sıranın doğru olmasına değil, doğru tanıya verilen skora da duyarlıdır. Önceden belirlenmiş seçim ölçütünü sonuca bakıp değiştirmedik. `best_model.pt` 1. epoch’a, `last_checkpoint.pt` son duruma aittir; aynı dosya değildir.

## En sık karışan hastalıklar

| Gerçek tanı | İlk öneri | Sayı |
|---|---|---:|
| Acute rhinosinusitis | Chronic rhinosinusitis | 338 |
| Unstable angina | Stable angina | 55 |
| Viral pharyngitis | Acute laryngitis | 38 |
| Myocarditis | PSVT | 3 |
| Spontaneous pneumothorax | Boerhaave | 3 |
| Acute laryngitis | Viral pharyngitis | 2 |
| Bronchospasm / acute asthma exacerbation | Larygospasm | 2 |
| Possible NSTEMI / STEMI | Unstable angina | 2 |
| Acute COPD exacerbation / infection | Bronchiectasis | 1 |
| Acute laryngitis | Chronic rhinosinusitis | 1 |
| Bronchiolitis | Croup | 1 |
| Bronchitis | Acute laryngitis | 1 |
| Bronchitis | Acute otitis media | 1 |
| Chronic rhinosinusitis | Acute rhinosinusitis | 1 |
| Croup | Larygospasm | 1 |
| Panic attack | PSVT | 1 |
| Possible NSTEMI / STEMI | Stable angina | 1 |
| Spontaneous pneumothorax | Pulmonary neoplasm | 1 |
| Viral pharyngitis | URTI | 1 |

Akut rinosinüzit için doğru ilk öneri 1528/1866 (%81.89). Genel yüksek oran bütün hastalıklarda aynı başarının elde edildiği anlamına gelmez.

## Doğrulananlar ve sınırlar

Kod, metadata ve hazır veri tabanı özetleri eğitim kimliğiyle eşleşti. Kaydedilen model açıldı ve bir doğrulama girdisinden 49 sonlu skor üretti. Karışıklık matrisinden toplam sayı, Top-1 ve Macro-F1 tekrar hesaplandı. Checkpoint epoch bilgisi, history ve erken durma durumu tutarlı.

132.448 girdinin tamamında tekrar çıkarım yapılmadı. Top-3/5 ve kayıp, eğitim sırasında kaydedilmiş ölçümlerden aktarıldı; karışıklık matrisi bunları tek başına doğrulayamaz. Bu çalışmada test dosyasına erişilmedi. Tarihsel ilk veri denetiminde test yapısının incelendiği önceki raporda açıklanmıştır; model eğitim/test performansı değerlendirmesi yapılmamıştır.

## Sonraki adım

Bu checkpoint ve ayarlar korunarak hasta girdisinden ilk üç öneriyi veren çıkarım arayüzü hazırlanabilir. Ardından hocanın 4. maddesindeki LLM açıklama katmanı, yalnız kayıtlı bulgulara dayalı ve yeni belirti eklenmesini denetleyen biçimde kurulabilir. Skorları artırmak için doğrulama üzerinde sınırsız ayar araması yapılmamalı; test hocanın belirlediği son aşamaya bırakılmalı.

Önceki 37 hasta incelemesi farklı model ve örnekleme aittir; burada aynı hastalar için aynı sıralamanın geçerli olduğu varsayılmamalıdır. Yeni 454 hatanın hasta bazındaki ayrıntılı açıklaması bu raporda yapılmadı; burada sınıf düzeyinde hata dağılımı incelendi.