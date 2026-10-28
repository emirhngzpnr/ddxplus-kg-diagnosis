# DDXPlus: Literatür ve proje yol haritası

Hazırlanma tarihi: 20 Ekim 2026. İki kişilik bilgisayar mühendisliği bitirme projesi için başlangıç çalışma dosyası.

İlerleme: İlk veri denetimi tamamlandı; hasta arşivleri doğrulandı, eski hastalık sözlüğü yedeklenerek resmi İngilizce v2 ile değiştirildi ve örnek graf hazırlandı. Ayrıntılar `veri_denetimi/OKU_ONCE.md` dosyasında. Aşağıdaki ilk envanterde belirtilen sözlük uyumsuzluğu artık giderilmiştir; resmi metadata içindeki kalan grup/tür istisnaları yeni raporda belgelenmiştir.

Bu dosya hedefli bir ilk literatür taramasıdır; sistematik derleme veya bütün makalelerin satır satır incelemesi değildir. Yayıncı, arXiv ve yazar depolarından künyeler ve ilgili özet/yöntem bilgileri kontrol edilmiştir. GNDP için erişilen kapsam PubMed özeti ve künyesidir. Aşağıdaki tasarım kararları proje önerisidir; deneysel sonuç değildir.

Kapsam düzeltmesi: Hocanın isteği doğrultusunda ekip yalnızca bilgi grafı tabanlı GraphSAGE tanı modelini eğitecek. MLP ve ek bilgi ilişkileri olmayan alternatif graf modellerini hazırlamak ekibin görevi değildir; modeller arası karşılaştırmayı hoca yapacak. İlk yönergedeki kayda dayalı açıklama üretimi proje kapsamında kalır; bunun için ayrı bir LLM eğitimi gerekmemektedir.

## 1. Projenin somut hedefi

Yaş, cinsiyet, semptom ve hastalık öyküsünü yapılandırılmış bir hasta grafına dönüştürmek; GraphSAGE tabanlı modelle hastalıkları sıralamak; ilk üç öneriyi, model açısından etkili bulunan kayıtlı bulgulara dayalı kısa açıklamalarla sunmak.

İlk sürümün kapsamı: yapılandırılmış DDXPlus girdileri, sabit hastalık sınıfları, top-3/top-5 sıralama, bulgu katkısı ve kontrollü açıklama. Serbest metinden semptom çıkarma, görüşme sırasında yeni soru seçme, ilaç/tedavi önerme ve LLM eğitimi ilk sürümün zorunlu parçaları değildir.

Araştırma soruları:

1. Bilgi grafı tabanlı GraphSAGE, kayıtlı semptom ve öyküden gerçek tanıyı ilk üç/beş öneri içinde ne sıklıkla bulabiliyor?
2. Modelin başarısı ve hataları hastalık sınıflarına göre nasıl dağılıyor?
3. Açıklayıcının seçtiği bulgular kaldırıldığında hedef hastalığın skoru anlamlı biçimde değişiyor mu?
4. Dil modeli, kendisine verilen kanıt paketini kayıtta bulunmayan hasta bilgisi eklemeden aktarabiliyor mu?

“DDXPlus üzerinde ilk bilgi grafı çalışması” veya “klinik olarak doğrulanmış sistem” iddiası kullanılmamalıdır. MedRAG gibi yakın çalışmalar vardır [7]; sentetik veri üzerinde başarı gerçek hastalarda doğrulama değildir [1].

## 2. Mevcut dosyalardan doğrulanan durum

İncelenen proje: `C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis`

- `README.md` boş; keşif not defterinde 11 hücre var.
- Eğitim, doğrulama ve test arşivleri mevcut. Yeniden indirmeden önce dosyaların sürüm ve dil uyumu doğrulanmalı.
- Kaynaklar klasöründe bir DDXPlus PDF'si ve dört bağlantı içeren `bitirme.docx` var. Bu bağlantılar aşağıdaki [3], [4], [5], [6] kaynaklarına karşılık geliyor.
- `ddxplus-main.zip` kaynak kodu ve dokümantasyon arşividir; hasta verileri proje içindeki ayrı arşivlerde bulunuyor.

Yerel ZIP'lerdeki `PATHOLOGY` sütunu tüm satırlar üzerinden yeniden sayıldı:

| Bölüm | Hasta kaydı | Hastalık sınıfı |
|---|---:|---:|
| Eğitim | 1.025.602 | 49 |
| Doğrulama | 132.448 | 49 |
| Test | 134.529 | 49 |
| Toplam | 1.292.579 | 49 |

Yerel sözlükte 223 evidence bulunuyor: 110 semptom, 113 antecedent/öykü öğesi. Türleri 208 ikili, 10 kategorik, 5 çoklu seçim. Bunlar toplam hasta özelliği boyutu değildir: kategorik değerler açıldığında temsil boyutu değişebilir.

Sınıf dengesizliği belirgin: eğitimde URTI 64.368, Bronchiolitis 261 kayıt. Bu nedenle yalnızca genel doğruluk yeterli olmaz; macro-F1 ve sınıf bazlı recall raporlanmalı.

**Öncelikli sorun:** Yerel `release_conditions.json` içindeki 223 benzersiz semptom/öykü anahtarının hiçbiri, `release_evidences.json` içindeki `E_...` anahtarlarıyla doğrudan eşleşmiyor. Hastalık dosyasında Fransızca adlar/eski semantik kodlar, evidence dosyasında İngilizce sürümün kodları görülüyor. Bu durum karışık sürüm olasılığını gösterir; kesin nedeni dosyalar resmi İngilizce yayınla karşılaştırılarak belirlenmeli. Hastalık–bulgu kenarları bu dosyalardan doğrudan kurulmamalı.

Resmi veri ve alan açıklamaları: [DDXPlus deposu](https://github.com/mila-iqia/ddxplus). İngilizce veri indirme bağlantısı bu depodadır.

## 3. Makale listesi ve projedeki görevleri

Numaralar aşağıdaki giriş taslağında da kullanılır. BibTeX dosyasında aynı sırayı izleyen anlamlı anahtarlar vardır.

### [1] DDXPlus — zorunlu ilk okuma

Arsène Fansi Tchango, Rishab Goel, Zhi Wen, Julien Martel ve Joumana Ghosn (2022). **DDXPlus: A New Dataset For Automatic Medical Diagnosis.** NeurIPS 35, Datasets and Benchmarks.

[Makale](https://arxiv.org/abs/2205.09148) · [PDF](https://arxiv.org/pdf/2205.09148)

Sentetik hasta üretimi, bulgu türleri ve ayırıcı tanı etiketlerinin anlamı için temel kaynak. Önce Bölüm 3, ardından deney düzeni ve değerlendirme ekleri okunmalı. Girişte veri seçimini gerekçelendirir. Ayırıcı tanı dağılımı gerçek hastaya ait kesin olasılık olarak yorumlanmamalı.

### [2] Knowledge Graphs — kavramsal temel

Aidan Hogan ve diğerleri (2021). **Knowledge Graphs.** ACM Computing Surveys, 54(4), 71:1–71:37. DOI: 10.1145/3447772.

[Makale ve açık sürüm](https://arxiv.org/abs/2003.02320)

Varlık, ilişki, şema ve bağlam kavramlarını temellendirir. Giriş ve kuramsal arka plan için kullanılır. Hasta tablosunu grafa çevirmek tek başına dış tıbbi bilgi eklemek anlamına gelmez; grafın hangi ilişkileri ve hangi kaynakları içerdiği açıkça belirtilmeli.

### [3] GraphSAGE — temel model

William L. Hamilton, Rex Ying ve Jure Leskovec (2017). **Inductive Representation Learning on Large Graphs.** NeurIPS 30.

[Makale](https://arxiv.org/abs/1706.02216) · [PDF](https://arxiv.org/pdf/1706.02216)

Komşu özelliklerini örnekleyip birleştirerek yeni düğümler için temsil üretir. Algoritma 1 ve komşuluk toplama bölümleri önceliklidir. Yeni hasta temsiline gerekçe sağlar; makalenin deneyleri tıbbi tanıda üstünlük kanıtı değildir.

### [4] GNDP — hasta grafı ve tanı tahmini

Yang Li, Buyue Qian, Xianli Zhang ve Hui Liu (2020). **Graph Neural Network-Based Diagnosis Prediction.** Big Data, 8(5), 379–390. DOI: 10.1089/big.2020.0070.

[Künye ve özet](https://pubmed.ncbi.nlm.nih.gov/32783631/) · [Yayıncı](https://doi.org/10.1089/big.2020.0070)

Tıbbi bilgi ile ardışık hasta graflarını birleştiren uzamsal-zamansal model önerir. Hasta grafı motivasyonu için uygundur. DDXPlus tekil hasta vakaları, bu çalışmadaki zaman sıralı EHR ziyaretleriyle aynı veri yapısı değildir. Tam metin elde edilmeden katman ve deney ayrıntıları aktarılmamalı.

### [5] Refining Diagnosis Paths — açıklanabilir tıbbi graf

Niclas Heilig, Jan Kirchhoff, Florian Stumpe, Joan Plepi, Lucie Flek ve Heiko Paulheim (2022). **Refining Diagnosis Paths for Medical Diagnosis based on an Augmented Knowledge Graph.** SeWeBMeDA atölyesine kabul edilmiş çalışma; arXiv:2204.13329.

[Makale](https://arxiv.org/abs/2204.13329) · [PDF](https://arxiv.org/pdf/2204.13329)

RDF2vec ile bilgi grafını zenginleştirirken açıklanabilir tanı yollarını korumayı araştırır. “Graf neden açıklamaya yardımcı olabilir?” sorusu için uygundur. GraphSAGE veya DDXPlus yöntemi değildir; kavramsal karşılaştırma kaynağıdır.

### [6] GNNExplainer — model kararını açıklama

Rex Ying, Dylan Bourgeois, Jiaxuan You, Marinka Zitnik ve Jure Leskovec (2019). **GNNExplainer: Generating Explanations for Graph Neural Networks.** NeurIPS 32.

[Makale](https://arxiv.org/abs/1903.03894) · [PDF](https://arxiv.org/pdf/1903.03894)

Tahminde etkili altgrafı ve özellikleri belirlemeye çalışır. Model açıklamasının yöntem kaynağıdır. Ürettiği maskeler klinik neden-sonuç ilişkisi değildir. Basit bulgu maskeleme deneyiyle karşılaştırılmalı; sonradan yazılan akıcı bir açıklama, model sadakatinin ölçümü yerine geçmez.

### [7] MedRAG — projeye en yakın güncel karşılaştırmalardan biri

Xuejiao Zhao, Siyan Liu, Su-Yin Yang ve Chunyan Miao (2025). **MedRAG: Enhancing Retrieval-augmented Generation with Knowledge Graph-Elicited Reasoning for Healthcare Copilot.** The Web Conference 2025, 4442–4457. DOI: 10.1145/3696410.3714782.

[Makale](https://arxiv.org/abs/2502.04413) · [PDF](https://arxiv.org/pdf/2502.04413) · [Yazarların kodu](https://github.com/SNOWTEAM2023/MedRAG)

Bilgi grafı, hasta kaydı getirme ve LLM yaklaşımını birleştirir; DDXPlus üzerinde de değerlendirilmiştir. İlgili çalışmaların öncelikli kaynağıdır. Sizin tasarımınızda sıralayıcı GraphSAGE, dil modeli ise açıklama katmanıdır. Farklı altküme/girdi/görev koşullarındaki başarı yüzdeleri doğrudan kıyaslanmamalı. Hazır grafın kaynağı ve oluşturulurken hangi verinin kullanıldığı kontrol edilmeden deneylere alınmamalı.

### [8] GraphFramEx — açıklamayı ölçme

Kenza Amara, Rex Ying, Zitao Zhang, Zhichao Han, Yinan Shan, Ulrik Brandes, Sebastian Schemm ve Ce Zhang (2022). **GraphFramEx: Towards Systematic Evaluation of Explainability Methods for Graph Neural Networks.** PMLR 198, 44:1–44:23.

[Makale](https://arxiv.org/abs/2206.09677) · [Yayımlanmış PDF](https://proceedings.mlr.press/v198/amara22a/amara22a.pdf)

Açıklamaların gerekli ve yeterli bilgi taşımasını, modele sadakatini değerlendirmek için çerçeve sunar. Deney bölümünde yararlanılmalı. Çalışmanın düğüm sınıflandırma kapsamı dikkate alınarak hasta-grafı sınıflandırmasına uyarlama açıkça anlatılmalı.

### [9] On Faithfulness and Factuality — kayda sadık metin

Joshua Maynez, Shashi Narayan, Bernd Bohnet ve Ryan McDonald (2020). **On Faithfulness and Factuality in Abstractive Summarization.** ACL, 1906–1919. DOI: 10.18653/v1/2020.acl-main.173.

[Makale](https://aclanthology.org/2020.acl-main.173/) · [PDF](https://aclanthology.org/2020.acl-main.173.pdf)

Kaynağa dayalı metin üretiminde desteklenmeyen bilgi sorununu inceler. “Kayıtta olmayan bulgu eklenmeyecek” gereksinimini değerlendirme ölçütüne dönüştürmek için yararlıdır. Tıbbi tanı çalışması değildir; kavramı bu projeye uyarlıyoruz.

### [10] Dual-Inf — açıklanabilir ayırıcı tanı

Shuang Zhou, Mingquan Lin, Sirui Ding, Jiashuo Wang, Canyu Chen, Genevieve B. Melton, James Zou ve Rui Zhang (2025). **Explainable differential diagnosis with dual-inference large language models.** npj Health Systems, 2, 12. DOI: 10.1038/s44401-025-00015-6.

[Açık makale](https://www.nature.com/articles/s44401-025-00015-6)

Tanı doğruluğunun yanında açıklamayı değerlendiren yakın bir çalışmadır; Open-XDDx ve Dual-Inf yaklaşımını sunar. Girişte açıklama gereksinimi ve ilgili çalışmalar için uygundur. DDXPlus/GraphSAGE çözümü değildir. Hastalıkla ilişkili genel semptomları geri çağırması, bu semptomları sizin hastanızda varmış gibi yazmak için gerekçe oluşturmaz.

### [11] GRAM — destekleyici sağlık literatürü

Edward Choi, Mohammad Taha Bahadori, Le Song, Walter F. Stewart ve Jimeng Sun (2017). **GRAM: Graph-based Attention Model for Healthcare Representation Learning.** KDD, 787–795. DOI: 10.1145/3097983.3098126.

[Açık makale](https://pmc.ncbi.nlm.nih.gov/articles/PMC7954122/)

Tıbbi ontoloji hiyerarşisini hasta kayıtlarıyla birleştirir. Sağlıkta ilişkisel bilgi kullanımı için destekleyici kaynak. Yöntemi GraphSAGE değildir ve dikkat ağırlıkları tek başına nedensel açıklama sayılmamalı.

### [12] RAG — isteğe bağlı arka plan

Patrick Lewis ve diğerleri (2020). **Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks.** NeurIPS 33.

[Makale](https://arxiv.org/abs/2005.11401)

Dış kaynaktan bilgi getirerek üretim yapmak araştırılır. MedRAG'ı anlamak için yararlıdır. Sadece hasta JSON'unu LLM'ye vermek, orijinal RAG mimarisini uygulamak anlamına gelmez. İlk sürüm için ek arama altyapısı zorunlu değildir.

## 4. Okuma sırası ve iki kişilik çalışma

İlk hafta herkes [1], [3] ve [7]'yi okumalı. Ardından:

- Kişi A: [2], [4], [11]; veri sözlüğü, graf şeması, GraphSAGE eğitim hattı.
- Kişi B: [5], [6], [8], [9], [10]; açıklama yöntemi ve değerlendirme.
- [12] ihtiyaç oldukça okunmalı.

Her makale için yarım–bir sayfalık not: problem; veri; girdi/çıktı; yöntem; değerlendirme; sınırlılık; bizim projeye alınacak fikir; kullanılacak iddia ve sayfa/bölüm. Okunmayan makaleyi okunmuş gibi sunmayın. Başka makaleden aktarılan iddia için mümkünse asıl çalışmayı açın.

## 5. Önerilen 10 haftalık yol haritası

Takvim tahminidir; teslim tarihine göre sıkıştırılabilir. Her aşama ölçülebilir bir çıktı ile kapanmalı.

| Hafta | İş | Çıktı / geçiş koşulu |
|---|---|---|
| 1 | Öncelikli makaleler, problem tanımı, giriş taslağı | Kaynak–iddia tablosu ve araştırma soruları |
| 2 | İngilizce dosya uyumu, kod çözümleme, dağılım ve tekrar denetimi | Veri sözlüğü; 49 hastalık için üç ayrı bölümde sayılar; çözülemeyen kod raporu |
| 3 | Graf şeması, küçük örnek dönüşümü, veri sızıntısı denetimi | Elle doğrulanmış 20 hasta grafı ve dönüşüm kodu |
| 4 | Küçük eğitim altkümesinde GraphSAGE eğitim hattını doğrulama | Çalışan ileri/geri geçiş, kayıp takibi ve model kaydetme |
| 5–6 | GraphSAGE prototipi, doğrulama ile ayar seçimi | Kaydedilmiş model, deney yapılandırması, top-k sonuçları |
| 7 | Bulgu maskeleme ve uygun GNN açıklayıcısı | Her öneri için bulgu katkısı, açıklama sadakati ölçümü |
| 8 | Önce şablon, sonra hazır LLM ile açıklama | Kanıt kimlikli çıktı, desteklenmeyen ifade denetimi |
| 9 | Hata inceleme, sabitlenmiş modelle test ve tahmin dışa aktarımı | GraphSAGE ölçümleri, sınıf bazlı sonuçlar ve hocaya teslim paketi |
| 10 | Demo, yöntem/sonuç yazımı ve sunum | Çalıştırma yönergesi, rapor, örnek çıktılar |

## 6. Önerilen teknik tasarım ve karar kapıları

### Veri

Girdiler: AGE, SEX, EVIDENCES; INITIAL_EVIDENCE gerekiyorsa ayrı bir özellik olarak değerlendirilebilir. PATHOLOGY ve DIFFERENTIAL_DIAGNOSIS hedef bilgisidir; model girdisine ve açıklama istemine konmamalı.

`E_..._@_...` kodlarını soru ve değer olarak ayırın. Değerin anlamını metadata ile çözün. Özellikle ağrı yeri/şiddeti gibi değerleri tek “semptom var” bayrağına indirgemeyin.

Bulunmayan, açıkça olumsuz ve varsayılan/uygulanamaz değerlerin anlamını veri dokümantasyonundan tanımlayın. Canlı arayüzde kullanıcının belirtmediği bulguya otomatik olarak “yok” demeyin.

Eğitim/doğrulama/test ayrımı korunmalı. Ölçekleme ve veriden öğrenilen ilişkiler sadece eğitim bölümünden türetilmeli. Bölümler arası aynı girdili vakalar ve çelişkili etiketler ayrıca raporlanmalı; resmi ayrım sessizce değiştirilmemeli.

### Graf

Başlangıç için her hasta ayrı bir küçük graf olsun. Merkezde hasta, çevresinde gözlem düğümleri; gözlemler semptom/öykü türünü, soru kimliğini ve değeri taşısın. Yaş ve cinsiyet hasta özellikleri olabilir. Soru grubu ilişkileri ancak metadata ile doğrulanırsa eklenmeli.

Örnek ilişkiler: hasta → semptom gözlemi; hasta → öykü gözlemi; gözlem → bulgu kavramı. Kullanılan ilişki türleri ve kaynakları belgelenmeli. Hastalık kavramları ve dış bilgi katmanı eklenirse bunların kaynakları ayrıca gösterilmeli.

İlk GraphSAGE denemesi için iki katman ve hasta düğümünden sınıflandırma başlangıç hipotezidir. Vanilla GraphSAGE ilişki türlerini kendiliğinden ayırt etmez: türleri özelliklerde kodlamak veya ilişki bazlı ayrı SAGE toplama işlemleri tasarlamak gerekir. Bunlar farklı deneyler olarak kaydedilmeli.

**Etiket sızıntısı:** Hasta grafına gerçek tanıya giden kenar ekleyip sonra tanıyı tahmin etmeyin. Hastalık–bulgu ilişkisi eğitim verisinden çıkarılacaksa yalnızca eğitim bölümü kullanılmalı. Hastaları ortak düğümler üzerinden tek bir global grafa bağlayan alternatif, test bilgisinin eğitim mesajlarına karışmaması açısından ayrıca tasarlanmalı.

Bilgi grafında kullanılan kavramların, ilişki türlerinin ve kaynaklarının açıkça belgelenmesi gerekir. Yıldız biçimli hasta–bulgu grafına hangi ek bilgi ilişkilerinin dahil edileceği eğitimden önce tanımlanmalı. Alternatif modellerle karşılaştırma hocanın sorumluluğundadır.

### Eğitim ve değerlendirme

İlk model PATHOLOGY için çapraz entropiyle eğitilip sınıf skorlarıyla sıralama üretebilir. Bu, ayırıcı tanı dağılımını öğrenmekle aynı görev değildir. İkinci deneyde DIFFERENTIAL_DIAGNOSIS dağılımı için ek soft-label kaybı düşünülebilir; hedeflerin tutarlılığı önce kontrol edilmeli.

Birincil ölçümler: top-1/top-3/top-5 accuracy (gerçek PATHOLOGY'nin ilk k öneride bulunması), macro-F1, sınıf bazlı recall. Ayırıcı tanı listesine göre precision/recall veya sıralama ölçümü ayrı başlıkta ve açık eşik tanımıyla verilmeli. Softmax skorlarına doğrudan “klinik olasılık” denmemeli.

Kaynaklar elverirse GraphSAGE eğitimini üç rastgele tohumla tekrarlayıp ortalama ve standart sapma raporlamak önerilir; bu, farklı model aileleri hazırlamak anlamına gelmez. Son test değerlendirmesi GraphSAGE ayar seçimi bittikten sonra yapılmalı. Bugünkü satır/sınıf envanteri model seçimi değildir.

MLP, bilgi ilişkileri çıkarılmış graf modelleri ve ayrı ablasyon modelleri bu teslimin zorunlu işleri değildir. Açıklamayı değerlendirmek için eğitilmiş modelin girdilerine uygulanan bulgu maskeleme kontrolleri yapılabilir.

Hocaya karşılaştırma için teslim: GraphSAGE ağırlıkları, model yapılandırması, bağımlılık sürümleri, rastgele tohumlar, ön işleme/graf oluşturma kodu, sınıf sırası ve veri sürümü bilgisi. Her test kaydı için sabit kimlik (örneğin bölüm adı + özgün satır indeksi), gerçek etiket, tüm sınıf skorları ve top-3/top-5 tahminleri verilmelidir. Gerçek etiket yalnız değerlendirme çıktısında tutulmalı; model girdisine katılmamalıdır. Kullanılan girdi alanları ve ölçüm tanımları da teslim paketinde yer almalıdır.

### Açıklama

Akış: hasta kaydı → graf → GraphSAGE sıralaması → hedef sınıf için etkili bulgular → kanıt paketi → LLM → çıktı doğrulama.

Kanıt paketi; ilk üç model önerisini, kayıtlı bulguları, bulgu kimliklerini ve açıklayıcıdan gelen katkıları içermeli. LLM'ye “yalnızca bunları kullan” demek yeterli garanti değildir.

Çıktıdaki her hasta iddiasını kanıt kimliğine bağlayın. Kaynakta yokluk, değer, zaman veya şiddet bilgisi desteklenmiyorsa ifadeyi reddedin. Başarısız çıktıda doğrulanmış şablona dönün. LLM tanı sırasını değiştirmemeli ve hastalıkla genel olarak ilişkili bir semptomu hastada varmış gibi eklememeli.

Açıklamanın iki ayrı ölçümü:

1. Model sadakati: seçilen bulguları kaldırma/yalnızca onları tutma deneyleri; açıklama boyutu ve kararlılık.
2. Kayıt sadakati: desteklenmeyen hasta iddialarının oranı, yanlış değer/olumsuzluk oranı, kanıt bağlantısı doğruluğu.

GNN açıklaması klinik nedensellik kanıtı değildir. DDXPlus'ta uzman yazımı açıklama hedefi varmış gibi davranılmamalı; otomatik denetim yanında önceden tanımlanmış örneklemde insan değerlendirmesi kullanılmalı.

Hazır LLM seçimi RAM/VRAM, dil ihtiyacı ve gecikme ölçümlerinden sonra yapılmalı. İlk sürümde LLM fine-tuning zorunlu değil. Ekip model eğitiminden önce çalışır bir şablon raporu elde etmeli.

## 7. Giriş için kullanılabilecek kısa başlangıç taslağı

Aşağıdaki metin bir başlangıç taslağıdır; sonuç iddiası içermez. Köşeli numaralar bu dosyanın kaynak listesine gider.

“Semptom ve hasta öyküsünden olası hastalıkların sıralanması, otomatik tanı öneri sistemlerinin temel görevlerinden biridir. DDXPlus, bu görevin araştırılmasına yönelik olarak semptom, öykü, temel tanı ve ayırıcı tanı bilgilerini bir arada sunan sentetik bir veri setidir [1]. Bu çalışmada söz konusu yapılandırılmış kayıtların ilişkisel biçimde temsil edilmesi ve tanı önerilerinin kayıtlı bulgularla ilişkilendirilmesi amaçlanmaktadır.

Bilgi grafları, varlıkları ve aralarındaki ilişkileri açık bir şema altında temsil etmeye olanak tanır [2]. Sağlık alanında ontoloji destekli temsil öğrenimi ve hasta grafları, tıbbi bilgi ile veri temelli tahminin birleştirilmesine yönelik örnekler sunmaktadır [4,11]. Bu projede hasta temsillerini öğrenmek için komşuluk bilgisini birleştiren GraphSAGE yaklaşımı değerlendirilecektir [3].

Tanı sıralamasının yanında, model çıktılarının dayandığı bilgilerin incelenmesi de önem taşır. Açıklanabilir tanı yolları ve GNN açıklama yöntemleri bu amaç için farklı araçlar sağlar [5,6]. Ancak bir açıklamanın anlaşılır olması, model davranışını doğru yansıttığını tek başına göstermez; açıklama sadakati ayrıca ölçülmelidir [8].

DDXPlus üzerinde bilgi grafı ve dil modelini birleştiren MedRAG ile açıklanabilir ayırıcı tanıya odaklanan Dual-Inf, ilişkili araştırma yönlerini göstermektedir [7,10]. Bu projede tanı sıralaması GraphSAGE ile üretilecek, dil modeli ise seçilen kayıtlı bulguları kısa açıklamalara dönüştürecektir. Kaynağa dayalı metin üretiminde desteklenmeyen bilgi oluşabilmesi nedeniyle [9], açıklamaların hasta kayıtlarına sadakati ayrı bir değerlendirme boyutu olarak ele alınacaktır.”

## 8. İlk toplantıya götürülecek somut kararlar

- Modelin görevi tam kayıt üzerinden sabit top-k sıralama mı? Başlangıç önerisi: evet.
- İlk graf temsili hasta başına ayrı graf mı? Başlangıç önerisi: evet; global graf daha sonraki alternatif.
- Bilgi grafında yalnız veri içi ilişkiler mi, dış tıbbi ontoloji de mi kullanılacak? Önce veri içi şema; dış kaynak ayrı ve belgeli deney.
- Başarı ölçütleri: top-3, macro-F1 ve kayıt sadakati birlikte.
- İlk deneyler için süre/donanım bütçesi ve LLM'nin Türkçe açıklama gereksinimi.

Bu maddeler çalışma toplantısında kapsamı netleştirmek içindir. İlk yapılacak iş, kaynak notlarını oluştururken yerel metadata uyumsuzluğunu çözmektir.
