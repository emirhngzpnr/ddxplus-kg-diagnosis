# Seçilen üçüncü büyük model: residual GraphSAGE

24 Ekim 2026. Bu not seçilen best_model.pt dosyasının epoch, config ve model_state alanları ile model kodu ve best_validation.json sonuçlarına dayanır. Yeni eğitim yapılmadı; model değiştirilmedi.

## Kod ve çıktı haritası

- Graf oluşturma, özellik kodlama ve temel GraphSAGE katmanları: `C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks\graphsage_pilot\train_pilot.py`. Encoder ve KGGraphSAGE sınıfları. Klasördeki pilot adı yanıltıcı olmamalı: seçilen model de bu ortak kodu kullanır.
- Seçilen modelin ileri hesaplaması: `C:\Users\EMİRHAN\Documents\ChatGPT\Bitirme Projesi\graphsage_residual\residual_model.py`. Temel sınıftan kalıtım alır; tek başına bütün mimariyi içermez.
- Eğitim, doğrulama ve checkpoint seçimi: aynı klasörde `train_residual.py`.
- Eğitilmiş ağırlıklar: aynı klasörde `outputs\best_model.pt`.
- Sonuçlar: `outputs\best_validation.json`, `outputs\results.json`; deney kimliği: `outputs\identity.json`.
- Tam veri hazırlama: `C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks\graphsage_full\prepare_full.py`.

## Problem ve veri

49 hastalık arasında tek etiketli sınıflandırma yapılır. Model yaş, cinsiyet ve kayıtta bulunan semptom/öykü cevaplarını kullanır. Çıkıştaki 49 skor sıralanarak ilk 3 veya ilk 5 hastalık önerilir. DIFFERENTIAL_DIAGNOSIS dağılımını öğrenmek üzere eğitilmiş bir model değildir; hedef PATHOLOGY etiketidir.

Resmî eğitim bölümü 1.025.602 kayıttır. Yaş, cinsiyet ve sıralanmış gözlem tokenları üzerinden doğrulama girdileriyle aynı olan 5.525 eğitim kaydı çıkarılınca 1.020.077 kayıt kalmıştır. Doğrulama bölümü 132.448 kayıttır. Test bölümü 134.529 kayıttır ve model eğitimi/değerlendirmesinde kullanılmamıştır. İlk veri envanterinde test dosyasına şema ve sayım amacıyla bakılmış olması, test üzerinde model değerlendirmesi yapılmasıyla karıştırılmamalıdır.

## Hasta grafı

Her hasta için ayrı bir heterojen graf oluşturulur. Hastalar arasında mesajlaşma bağlantısı yoktur. Her grafın dört düğüm türü vardır:

| Tür | Sayı | Başlangıç gösterimi |
|---|---:|---|
| patient | 1 | Yaş/100, erkek ve kadın göstergeleri; Linear(3,64) |
| observation | Kayıttaki cevap sayısı | Token embedding + evidence embedding + dört özellikten doğrusal izdüşüm |
| evidence | 223 | Öğrenilebilir evidence embedding + öykü göstergesinin izdüşümü |
| disease | 49 | Öğrenilebilir hastalık embedding |

972 farklı cevap/token için embedding tablosu vardır. E kodu soruyu/bulguyu, V kodu kategorik cevap değerini temsil eder; bunlar dil modeli tokenları değildir. Sayısal veya kategorik cevaplar kodlayıcıda ayrıştırılır. Observation özellikleri: varsayılan cevap mı, öykü bilgisi mi, ölçeklenmiş sayısal değer ve sayısal cevap mı. Sayısal değer ölçeklemesinde açıklama dosyasındaki olası değer aralığı kullanılır. Kayıtta olmayan bulgu otomatik olarak negatif sayılmaz; kayıtlı varsayılan cevaplar korunur.

Beş bağlantı ailesi ve tersleri toplam 10 yönlü ilişki türüdür:

1. Hastalık → semptom evidence: 605 bağlantı.
2. Hastalık → öykü evidence: 283 bağlantı.
3. Evidence → ilişkili ana soru evidence: 14 bağlantı.
4. Observation → ait olduğu evidence.
5. Patient → kayıtlı observation.

İlk üç ilişki DDXPlus açıklama dosyalarından gelir ve bütün hasta graflarında bulunur. Bunlar dışarıdan eklenmiş bir klinik ontoloji veya nedensellik kanıtı değildir. Terslerle birlikte 1.804 sabit kenar bulunur. N gözlemli bir graf toplam 273+N düğüm ve 1.804+4N yönlü kenar içerir. Örneğin 19 cevap için 292 düğüm ve 1.880 kenar.

Bütün 49 hastalık düğümü her grafın içinde bulunur. Hastanın doğru tanısına özel bir kenar eklenmez. PATHOLOGY yalnızca kayıp hesabındaki hedeftir; INITIAL_EVIDENCE ve DIFFERENTIAL_DIAGNOSIS girdi olarak kullanılmaz. Metadata içinde hedefi bulunmayan beş code_question referansı bağlantıya çevrilmemiştir.

## Ağ mimarisi

Öğrenilebilir parametre sayısı 331.185; gizli boyut 64; katman sayısı 3; dropout 0,1.

Her katmanda her ilişki için ayrı SAGEConv((64,64),64,aggr='mean') vardır. Komşular ilişki içinde ortalamayla toplanır. HeteroConv ilişkilerden gelen çıktıları da ortalamayla birleştirir. Komşu örneklemesi yapılmaz; grafın mevcut tüm komşuları kullanılır.

Seçilen sürümde güncelleme şöyledir:

```python
messages = layer(x, g.edge_index_dict)
x = {
    k: F.dropout(F.relu((v + x[k]) * 0.5),
                 p=self.dropout, training=self.training)
    for k, v in messages.items()
}
return self.output(x['patient'])
```

Önceki düğüm vektörü ile yeni mesajın ortalaması alınır, ReLU ve dropout uygulanır. Bu residual bağlantı eski gösterimi yeni katmana taşımayı amaçlar; her hastalıkta iyileşme garantisi değildir. Üç katman disease → evidence → observation → patient yolundan bilginin hasta düğümüne ulaşmasını sağlar.

Son hasta vektörü Linear(64,49) ile 49 logit üretir. Hastalık düğümleriyle benzerlik hesabı üzerinden sıralama yapılmaz. Softmax skorları kalibre edilmiş klinik olasılık olarak yorumlanmamalıdır. Daha sonra denenen late_mean, meanmax ve question_mean okuma yöntemleri bu seçilmiş modelde yoktur.

## Eğitim ve seçim

| Ayar | Değer |
|---|---|
| Başlangıç | Rastgele; aynı yarım kalan koşu sürdürülüyorsa checkpoint |
| Tohum | 42 |
| Batch | 16 hasta grafı |
| Optimizer | AdamW |
| Öğrenme hızı | 0,001 |
| Weight decay | 0,0001 |
| Kayıp | Ağırlıksız cross entropy |
| Gradient clipping | Norm üst sınırı 5 |
| Üst epoch sınırı | 5 |
| Early stopping sabrı | 2 |
| Seçim ölçütü | En düşük doğrulama cross entropy |
| Cihaz | CUDA |

Beş epoch tamamlanmış, dördüncü seçilmiştir. Dördüncü epoch doğrulama kaybı 0,00988064, beşinci epoch kaybı 0,01158591'dir. Beşincide 420, dördüncüde 422 yanlış vardır; ancak seçim ölçütü yanlış sayısı değildir. Cross entropy modelin doğru sınıfa ayırdığı olasılığı da dikkate alır. Dolayısıyla daha az yanlış ile daha yüksek kayıp aynı anda mümkündür.

Her 500 batch ve epoch sonunda checkpoint kaydı vardır. Eğitim betiği optimizer ve rastgelelik durumlarıyla aynı koşuyu sürdürmeyi destekler. Bu, modelin kullanım sırasında kendiliğinden öğrenmesi anlamına gelmez.

## Seçilmiş checkpoint'in doğrulama sonuçları

| Ölçüt | Sonuç |
|---|---:|
| Top-1 | %99,6814; 132.026 doğru, 422 yanlış |
| Top-3 | %99,999245; 132.447 doğru |
| Top-5 | %99,999245; 132.447 doğru |
| Macro F1 | 0,996230 |
| Akut rinosinüzit recall | 1.539/1.866 = %82,4759 |
| Kronik rinosinüzit recall | 2.717/2.717 = %100 |

Akut rinosinüzitte 327 kayıt kronik rinosinüzit olarak tahmin edilmiştir. Bir doğrulama kaydında gerçek hastalık altıncı sıradadır. Top-3/Top-5 tam %100 değildir.

## Hocaya anlatım ve sınırlar

Önerilen anlatım: “DDXPlus hasta kayıtlarını dört düğüm türü ve on yönlü ilişki türü içeren bağımsız heterojen graflara dönüştürdük. DDXPlus hastalık–bulgu ilişkilerini grafın sabit bilgi kısmı olarak kullandık. Üç katmanlı, 64 boyutlu residual GraphSAGE ile hasta düğümünü kodlayıp 49 hastalığı sıraladık. Modeli ağırlıksız cross entropy ile eğittik; en düşük doğrulama kaybına sahip dördüncü epoch'u seçtik.”

Bu sonuçlar doğrulama sonuçlarıdır, bağımsız test sonucu değildir. Doğrulama verisi geliştirme kararlarında tekrar kullanılmıştır. Veri sentetiktir; yüksek sonuçlar gerçek hastalarda klinik başarı iddiası oluşturmaz. Akut/kronik ayrımı açık sınırlılıktır. Graf yapısının incelenebilir olması tek başına tahminin nedenini kanıtlayan bir açıklama değildir: bu modelde GNNExplainer veya benzer bir atıf yöntemi uygulanmamıştır. Hasta kayıtlarına bağlı LLM açıklama aşaması ayrıca geliştirilmelidir.

GraphSAGE algoritması ve DDXPlus veri kümesi literatüre dayalı temeldir; dört düğümlü tasarım, 64 boyut, üç katman ve residual güncelleme proje uygulama tercihleridir. Bunlar doğrudan tek bir makalenin birebir mimarisi olarak sunulmamalıdır.
