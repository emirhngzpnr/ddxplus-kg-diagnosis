# GraphSAGE pilot sonucu — 21 Ekim 2026

İlk eğitim tamamlandı. Bu çalışma, sayısal özelliklerin ve bilgi grafı üzerindeki GraphSAGE eğitim akışının çalıştığını gösteren bir pilot deneydir. Tam veri seti eğitimi tamamlanmış değildir.

## Ne yaptık?

Projenin mevcut Python ortamına PyTorch 2.7.1 (CUDA 12.8) ve PyTorch Geometric 2.6.1 kuruldu. RTX 4060 Laptop GPU ile gerçek CUDA işlemi doğrulandı; paket bağımlılık kontrolü geçti.

Resmi eğitim bölümünden her hastalık için 32, doğrulama bölümünden 8 kayıt seçildi: toplam 1.568 eğitim, 392 doğrulama kaydı. 49 hastalık temsil edildi. Orijinal bölümler korundu; bu pilotta test verisi okunmadı. Seçilmiş eğitim/doğrulama kayıtları arasında yaş, cinsiyet ve bulgu tokenları aynı olan kayıt bulunmadı. Bu kontrol tüm veri setini kapsamıyor.

Hasta, gözlem, bulgu ve hastalık düğümlerinden oluşan graflarda 10 yönlü ilişki türü kullanıldı. Gerçek tanı grafı kurmak için kullanılmadı; ayrı eğitim etiketi olarak tutuldu. Model 3 GraphSAGE katmanı, 64 boyutlu temsiller ve 331.185 eğitilebilir parametre içeriyor. Batch 16, AdamW, öğrenme oranı 0,001 ve 5 epoch kullanıldı. Ayrı MLP veya başka bir karşılaştırma modeli eğitilmedi.

## Ölçümler

En düşük doğrulama kaybı 5. epoch'ta elde edildi. Bu checkpoint kaydedildi ve yeniden yüklenerek değerlendirildi.

| Ölçüm | Eğitim öncesi | Seçilen model |
|---|---:|---:|
| Top-1 | %1,53 | %93,62 (367/392) |
| Top-3 | %4,85 | %100 (392/392) |
| Top-5 | %8,67 | %100 (392/392) |
| Macro-F1 | 0,00096 | 0,92397 |
| Doğrulama kaybı | 3,8963 | 0,1706 |

Top-3, gerçek tanının ilk üç öneriden biri olmasıdır. Macro-F1, her hastalığın F1 değerinin eşit ağırlıklı ortalamasıdır. Eğitim öncesi satırı aynı modelin rastgele başlangıcıdır; ayrı bir karşılaştırma modeli değildir.

Eğitim döngüsü ve son değerlendirme yaklaşık 17,7 saniye sürdü. Bu süre kurulum, veri seçimi ve graf hazırlığını içermez. PyTorch'un ölçtüğü en yüksek tahsisli GPU tensör belleği 51,1 MiB idi; bu sayı ekran kartının toplam kullanımını, CUDA bağlamını ve ayrılmış önbelleğin tamamını temsil etmez. Tam veri seti için süre/bellek tahmini değildir.

## Kontroller

- Hedef tanıyı değiştirmek graf özelliklerini ve kenarlarını değiştirmedi.
- Çıktı 49 sonlu skordan oluştu; hastalık temsillerinden çıktıya gradyan ulaştı.
- Toplu graf işleminde kategorik kimlikler korundu; tekli ve toplu tahminler tolerans içinde eşleşti.
- Kaydedilen model yeniden yüklendi; doğrulama tahminleri kayıt kimlikleriyle eşleşti.
- 25 kayıtta ilk öneri yanlıştı. Bütün kayıtlar için skorlar `outputs/validation_predictions.json` içinde bulunuyor.

Bu kontroller bilgi grafının başarıya ne kadar katkı verdiğini ölçmez. Bunun için karşılaştırma gerekir; öğretmeninizin üstlendiği karşılaştırma bu pilotun kapsamı dışındadır.

## Bu sonuç nasıl yorumlanmalı?

Her sınıfta yalnız 8 doğrulama kaydı var. Veri sentetik, örneklem dengeli ve model seçimi aynı doğrulama grubu üzerinde yapıldı. Özellikle %100 Top-3 sonucunu genel başarı veya gerçek hastalara ilişkin kanıt olarak sunamayız. Test performansı henüz ölçülmedi. Resmi hastalık-bulgu sözlüğü sabit önbilgi olarak kullanıldı; deney raporunda bu açıkça belirtilmeli.

## Şimdi ne yapmalısın?

`03_graphsage_ilk_egitim.ipynb` dosyasını açıp kayıtlı çıktıları okuyabilirsin. Yeniden eğitim çalıştırmana gerek yok. `train_pilot.py` yeniden çalıştırılırsa pilot sonuçları yenilenir.

Sonraki aşama: 25 yanlış ilk önerinin hastalık ve bulgu dağılımını incelemek, daha büyük eğitim için grafları ihtiyaç oldukça üreten veri yükleyicisine geçmek, daha kapsamlı doğrulama yapmak. Milyonlarca hasta grafını bir kerede RAM'e yüklememeliyiz. Test kümesini model ayarı için kullanmadan nihai değerlendirmeye saklayacağız. LLM ile açıklama üretimi henüz başlatılmadı.
