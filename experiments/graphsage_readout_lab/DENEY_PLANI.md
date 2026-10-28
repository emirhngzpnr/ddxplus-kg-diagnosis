# GraphSAGE gözlem özeti deneyleri

23 Ekim 2026. Amaç: akut–kronik ayrımını başka hastalıkları bozarak değil, daha yararlı temsiller öğrenerek geliştirmek. Tam eğitilmiş üç model ve durdurulan örnekleme klasörü değiştirilmedi. Bu deneyler bağımsız yeni modellerdir. Uzun pilot eğitimler henüz başlatılmadı.

## İlk denetimin sonucu

Yalnız yeni fit bölümündeki 27.320 akut/kronik graf incelendi. Kayıttaki tokenların gözlem kimliklerinden eksiksiz geri çözüldüğü, gözlem sayısı, soru bağlantısı, hasta bağlantısının ters yönü, varsayılan/öykü bayrakları ve sayısal ölçekleme kontrol edildi. Bu kontroller geçti. Bunlar bütün olası yazılım kusurlarının yokluğunu kanıtlamaz. 31.580 varsayılan gözlem korundu. Bir soruya en çok beş cevap verildiği görüldü.

Fit verisinde yalnız ortak cevapları taşıyan 1.801 akut hasta, 10.382 kronik hasta ile token Jaccard benzerliği üzerinden karşılaştırıldı. Her akut için en benzer kronik seçildi. Ortalama en yakın benzerlik 0,8304; bir çiftte token kümeleri tamamen aynı. Örnek: akut train:1011079, 71 yaş kadın; kronik train:62004, 42 yaş erkek. Bu kayıtlar demografileri dahil aynı girdi değildir. Token benzerliği klinik eşdeğerlik veya nedensel açıklama değildir. Bu sonuçlar, kayıtların örtüşmesinin dikkate alınmasını gerektirir; modelin daha fazla iyileşemeyeceğini kanıtlamaz.

## Beş koşul

Tüm koşullar aynı bilgi grafı ve aynı üç katmanlı GraphSAGE'i kullanır. Örnek ağırlığı veya dengesiz örnekleme yoktur. Değişen, son tanı katmanına verilen bilgidir.

| Kısa ad | Son sınıflandırıcıya giren bilgi | Sınanan fikir |
|---|---|---|
| baseline | Son hasta vektörü | Bu yeni veri ayrımındaki referans |
| late_mean | Hasta vektörü + son gözlem vektörlerinin ortalaması | Cevap temsilini doğrudan tahmine ulaştırmak |
| late_meanmax | Hasta + son gözlemlerin ortalaması ve boyut başına maksimumu | Ortalamada zayıflayan sinyalleri de taşımak |
| early_meanmax | Hasta + ilk gözlem vektörlerinin ortalaması ve boyut başına maksimumu | GraphSAGE öncesindeki öğrenilen cevap bilgisini ayrıca korumak |
| question_mean | Hasta + önce soru içinde, sonra sorular arasında ortalanan son gözlemler | Ek gözlem özetinde çok cevaplı soruların ağırlığını azaltmak |

`question_mean` yalnız son ek özeti değiştirir; mevcut GraphSAGE mesajlaşmasındaki çok cevap etkisini tamamen ortadan kaldırdığı iddia edilmez. Maksimum havuzlama en önemli semptomu seçmek değildir; öğrenilmiş vektörün her boyutundaki maksimumu alır. Hiçbiri bağımsız MLP veya bilgisiz graf karşılaştırması değildir; tamamı bilgi grafı üzerinde GraphSAGE modelidir.

Parametre sayıları: baseline 331.185; late_mean/question_mean 334.321; late_meanmax/early_meanmax 337.457. Ek başlık boyutu büyür, bu fark sonuçlarla birlikte raporlanır. Ortak embedding ve GraphSAGE ağırlıklarının başlangıç değerlerinin birebir aynı olduğu kontrol edildi.

## Veri ve adil karşılaştırma

- Asıl train bölümünden: 51.082 fit, 6.392 dev, 6.382 confirm.
- Akut/kronik kayıtları korunur; diğer sınıflar fit'te sınıf başına en çok 512, dev/confirm'de 64 örnekle temsil edilir. Toplam 49 sınıf korunur.
- Tam yaş+cinsiyet+sıralı token imzası aynı olan kayıtlar farklı bölümlere dağıtılmaz.
- Asıl validation ve test kullanılmaz. Yeni modeller sıfırdan başlar; önceki checkpoint'ler yüklenmez.
- Dev, epoch/model seçimi için kullanılır. Confirm bu tarama sırasında değerlendirilmez. Finalist belirlenip plan sabitlendiğinde ayrıca incelenir.
- Kaynak train bölümünü önceki büyük modeller kullandığı için bu confirm grubu daha önce hiç kullanılmamış nihai test olarak sunulamaz. Yeni modellerin ağırlık güncellemelerinde kullanılmayan iç kontroldür.
- Veri dağılımı farklı olduğundan pilot skorları önceki tam doğrulama oranlarıyla doğrudan kıyaslanmaz. Beş koşul kendi aralarında karşılaştırılır.

Seed=42, hidden=64, üç katman, dropout=0.1, batch=16, AdamW lr=0.001, weight_decay=0.0001. Her epoch verinin tümü aynı rastgele sırayla birer kez işlenir. En fazla 5 epoch, dev kaybı iki epoch iyileşmezse erken durur. En düşük dev çapraz entropisine ait checkpoint seçilir. Sonuca bakıp seçim kuralını değiştirmiyoruz.

## Önceden belirlenen pilot elemesi

Aynı seed'in baseline sonucuna göre adayın akut recall'ı en az 2 yüzde puan artmalı, kronik recall ve akut precision en fazla 0,2 yüzde puan düşmeli, çiftin ortalama F1'ı yükselmeli, macro-F1 en fazla 0,001 düşmeli ve Top-3 azalmamalı. Bunlar aday eleme ölçütleridir, klinik yeterlilik ölçütü değildir. `comparison.json` her ölçütü ayrı gösterir. Bu aşamada sınıf bazında başka gerilemeler de incelenir; otomatik olarak eski modelin yerine geçilmez.

## Birkaç günlük çalışma sırası

1. Beş koşulu seed=42 ile çalıştırıp aynı dev grubunda karşılaştırma.
2. Fayda gösteren en fazla iki yaklaşımı baseline ile seed=17 ve seed=123 altında tekrarlama. Her kombinasyon ayrı klasöre kaydedilir. Etki tek bir şanslı başlangıca bağlı mı incelenir.
3. Aday/ayarlar sabitlendikten sonra baseline ve finalistleri confirm grubunda bir kez değerlendirme. Başarısızlıkta confirm üzerinde eşik veya ayar araması yapılmaz.
4. Bulgular yeterliyse en güçlü adayı tam veri eğitimine taşıma. Önceki asıl doğrulama sonuçlarıyla karşılaştırma; bütün sınıfları denetleme. Test ancak nihai deney düzeni sabitlendikten sonraki son değerlendirmeye ayrılır.

Bütün varyantları bütün hiperparametrelerle taramak yerine, hangi değişiklik faydalıysa onun üzerinde derinleşeceğiz. Birinci tur fayda göstermezse otomatik büyük eğitime veya çok sayıda yeni denemeye geçilmeyecek.

## Teknik kontroller

`checks.json`: beş koşulda tekil/toplu çıkarım eşdeğerliği, doğru çıktı boyutu ve sonlu değerler, etiket değişiminin forward'u etkilememesi, hastalık embedding'inden hasta çıktısına pozitif gradyan, ortak encoder başlangıçlarının eşitliği. Baseline mevcut orijinal kodla aynı çıktıyı verir.

`smoke_outputs`: 32 eğitim/32 dev kaydıyla her koşulda bir epoch, checkpoint ve karşılaştırma akışı çalıştı. Bu küçük çalışma model başarısı değildir; uzun deney çıktıları `outputs` içine ayrı yazılır.

Kaynaklar yerel proje uygulaması ve eğitimden yapılan denetimlerdir. Bu varyantlar belirli bir makalenin birebir yeniden üretimi olarak sunulmamalıdır.
