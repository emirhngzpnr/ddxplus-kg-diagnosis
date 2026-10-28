# İlk aşama tamamlandı: veri doğrulama ve örnek bilgi grafı

20 Ekim 2026

## Ne yaptım?

Mevcut `01_data_exploration.ipynb` dosyasının kaynak hücrelerini inceledim. Orijinal notebook'u değiştirmedim. Üç hasta arşivinin resmi İngilizce DDXPlus yayınına ait olduğunu MD5 karşılaştırmasıyla doğruladım. Hastalık sözlüğünü yedekleyip resmi İngilizce v2 ile değiştirdim. Tüm hasta kayıtlarını kod ve değer geçerliliği açısından taradım. İlk hastayı çözümlenmiş tabloya ve bilgi grafı prototipine dönüştürdüm.

Yeni çalışma `02_veri_dogrulama_ve_ilk_graf.ipynb` dosyasıdır. Python araçları, resmi referans dosyaları ve denetim çıktıları aynı klasörde bulunur.

Doğrulama: Yeni notebook'un 8 kod hücresi Jupyter çekirdeğinde baştan sona hatasız çalıştırıldı. Çözümleyici ve graf için 5 test geçti: ikili bulgu, varsayılan değer, geçersiz kod/değerlerin reddi, sayısal değer ve gerçek tanı değiştirilince grafın değişmemesi.

## Önceki notebook değerlendirmesi

İlk hücrelerde dosyaları yüklemen, metadata sayımı, `ast.literal_eval` kullanımı ve `_@_` ayırıcıyla kodları çözmen doğru başlangıçlar. Son tablo hücresinde ikili bulguyu “evet / mevcut” olarak ele alman da uygun.

Eksik kalan noktalar:

1. Bazı hücrelerde `metadata.get(..., {})` bilinmeyen kodları yalnızca boş metne dönüştürüyor. Yeni çözümleyici bu durumda hata veriyor.
2. Kategorik/çoklu seçim değerleri `possible-values` ile doğrulanmıyordu. Şimdi geçersiz bir değer reddediliyor.
3. `default_value` kontrolü yoktu. Bu nedenle kayıtta yer alan bir varsayılan değer pozitif semptom gibi yorumlanabilirdi.
4. Semptom/öykü sözlüğü ile hastalık ilişkilerinin kod uyumu kontrol edilmiyordu.
5. Hücreler arasında tekrar yükleme ve önceki hücre değişkenlerine bağımlılık var. Yeni notebook yukarıdan aşağı tek akış olarak düzenlendi.

Orijinal notebook'un kodunu inceledim; eski hücre çıktılarını yeni denetimin kanıtı olarak kullanmadım.

## Dosya uyumsuzluğu nasıl çözüldü?

Resmi İngilizce yayın: https://figshare.com/articles/dataset/DDXPlus_Dataset_English_/22687585/2

| Dosya | Sonuç |
|---|---|
| Eğitim ZIP'i | Resmi dosyayla bayt düzeyinde aynı |
| Doğrulama ZIP'i | Resmi dosyayla bayt düzeyinde aynı |
| Test ZIP'i | Resmi dosyayla bayt düzeyinde aynı |
| Evidence JSON'u | Bayt düzeyi farklı; parse edilmiş JSON içeriği aynı |
| Eski conditions JSON'u | İçerik farklı; 223 ilişki anahtarı `E_...` sözlüğüne doğrudan çözümlenmiyordu |
| Yeni conditions JSON'u | Resmi İngilizce v2 ile bayt düzeyinde aynı; çözülemeyen bulgu anahtarı yok |

Eski dosya şu adla saklandı:

`data/raw/release_conditions.before_english_v2_20261020.json`

Güncel dosya aynı alışılmış konumda:

`data/raw/release_conditions.json`

Hasta ZIP'leri ve evidence dosyası değiştirilmedi. Hastalık ilişkileri için elle tahmini bir kod eşlemesi yapılmadı; resmi dosya kullanıldı. Eski dosyanın hangi indirme/düzenleme adımından geldiğini mevcut bilgilerden kesin belirleyemiyoruz.

## Tüm veri üzerinde doğrulananlar

| Bölüm | Hasta | Hastalık | Bulgu tokenı | Varsayılan token |
|---|---:|---:|---:|---:|
| Eğitim | 1.025.602 | 49 | 20.195.118 | 2.194.463 |
| Doğrulama | 132.448 | 49 | 2.667.166 | 289.290 |
| Test | 134.529 | 49 | 2.697.504 | 291.931 |

Toplam 1.292.579 kayıt ve 25.559.788 token kontrol edildi. 2.775.684 token varsayılan değere sahip; bu yüzden varsayılan ayrımı yalnız tek bir örnekte görülen küçük bir ayrıntı değil.

Uygulanan kontrollerde kayıt hatası çıkmadı:

- Beklenen altı sütun.
- Temel tanının 49 hastalık sözlüğüne ait olması.
- Yaşın negatif olmayan tamsayı olması; gözlenen yaş aralığı 0–109.
- Cinsiyet kodlarının M/F olması.
- Evidence listesinin geçerli biçimde çözümlenmesi.
- Tüm tokenların sözlükte bulunması ve değerlerinin izin verilen değerlerle eşleşmesi.
- İlk bulgunun kayıtlı bulgu kodları arasında bulunması.
- Aynı hasta listesinin içinde birebir tekrarlanan token olmaması.

**“Hata çıkmadı” ifadesinin kapsamı bu kontrollerdir.** Klinik doğruluk, bölümler arası tekrarlı hasta girdisi ve tüm ayırıcı tanı dağılımları için doğrulama iddiası değildir. Ayırıcı tanı listelerinin yapısı, hastalık adları, skor aralığı ve toplamı yalnız her bölümün ilk 20 kaydında denetlendi; bu 60 örnekte hata bulunmadı.

49 hastalığın eğitim/doğrulama/test sayıları `outputs/class_counts.csv` dosyasında. Eğitimde URTI 64.368, Bronchiolitis 261 kayıt olduğundan başarıyı yalnız genel accuracy ile değerlendirmemek gerekir.

## Resmi metadata içinde kalan iki istisna

### Eksik üst grup referansları

| Bulgu | Referans verdiği, sözlükte bulunmayan kod |
|---|---|
| E_69 | E_68 |
| E_37 | E_36 |
| E_118 | E_117 |
| E_123 | E_122 |
| E_87 | E_85 |

Bu beş grubun ne olması gerektiğini tahmin etmedim. İlgili bulgular hasta kaydında kullanılabilir; yalnızca doğrulanamayan `detail_of` bağlantıları örnek grafa alınmadı.

### Tür uyuşmazlığı

`E_16` (“Do you feel anxious?”), evidence sözlüğünde `is_antecedent=true`. PSVT ve Panic attack hastalıklarının ilişki listelerinde ise `symptoms` altında bulunuyor.

Örnek graf gözlem/kavram türünü evidence sözlüğünden alır, hastalık ilişkisinin kaynak alanını olduğu gibi saklar. İki kaynağın bu farkı denetim raporunda görünürdür. Bu, iki bozuk hasta kaydı olduğu anlamına gelmez; metadata sınıflandırma farkıdır. Eğitim öncesinde ilişki türlerini nasıl kodlayacağımızı belirlerken dikkate alınmalı.

## İlk hastayı nasıl okumalıyız?

İlk eğitim kaydı 18 yaşında, `SEX=M`. 19 token, 16 farklı evidence/soru alanına karşılık geliyor. Bunun nedeni aynı soruya birden fazla yanıt kodlanabilmesi; örneğin ağrı yerleri ve karakterleri birden fazla token içeriyor.

- 4 öykü/bağlam tokenı.
- 15 semptom/ayrıntı tokenı.
- Bunların içinde 2 varsayılan token.
- 19 tokenı “19 ayrı pozitif semptom” olarak yorumlamak yanlış olur.

Örnek çözümlemeler:

| Token | Yorum |
|---|---|
| E_91 | Ateş sorusuna pozitif yanıt |
| E_79 | Sigara kullanımı sorusuna pozitif yanıt |
| E_222 | Günlük pasif sigara maruziyetine pozitif yanıt |
| E_55_@_V_89 | Ağrı yeri: alın |
| E_56_@_4 | Ağrı şiddeti kodu/değeri: 4 |
| E_57_@_V_123 | “nowhere”; varsayılan değer, ağrı yayılımı pozitif bulgusu değildir |
| E_204_@_V_10 | “N”; varsayılan değer, seyahat etmiş gibi yorumlanamaz |

Sayısal kodun anlamını aşırı yorumlamıyoruz. Örneğin kayıttaki `3` değerine dokümantasyon kanıtı olmadan “üç gündür” demiyoruz.

## Oluşturulan grafın içeriği

Tam örnek graf 292 düğüm ve 940 yönlü ilişki kaydı içeriyor:

| Düğüm türü | Sayı |
|---|---:|
| Hasta | 1 |
| Gözlem | 19 |
| Semptom kavramı | 110 |
| Öykü/bağlam kavramı | 113 |
| Hastalık kavramı | 49 |

İlişkiler:

- Hasta → gözlem: 19.
- Gözlem → bulgu kavramı: 19.
- Hastalık → ilişkili semptom: 605.
- Hastalık → ilişkili öykü: 283.
- Ayrıntı bulgusu → sözlükte bulunan üst bulgu: 14.

Kayıtlı gözlemler hasta verisinden, hastalık ilişkileri resmi conditions dosyasından, grup ilişkileri evidence dosyasından gelir. Hastalık–bulgu ilişkileri tıbbi nedensellik veya nicel olasılık iddiası değildir.

Bu tasarımda bütün hastalık kavramları aynı statik graf içinde bulunur. Hastanın gerçek tanısını okuyup yalnız o hastalığı grafa eklemiyoruz. Hasta ile gerçek tanısı arasında doğrudan bağlantı yok.

`first_patient_target.DO_NOT_USE_AS_INPUT.json` değerlendirme hedeflerini ayrı tutar. Graf oluşturucusunun çıktısının, yalnız PATHOLOGY değiştirilince değişmediğini test ettim. Bu test tek başına bütün olası veri sızıntılarını dışlamaz; doğrudan etiket kullanımını önleyen tasarımı kontrol eder.

**Bu graf henüz eğitim tensörü değildir.** Özellik kodlama, ilişki türlerinin SAGE katmanlarında kullanılması, mesaj yönleri ve varsayılan gözlemlerin temsili bir sonraki aşamadır. Grafı bütün hastalar için aynı anda belleğe kopyalamak yerine statik kısmı paylaşan veya mini-batch başına oluşturan yaklaşım değerlendirilmelidir.

## JupyterLab'da açma

Yeni notebook:

`C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks\veri_denetimi\02_veri_dogrulama_ve_ilk_graf.ipynb`

JupyterLab zaten açıksa sol dosya panelinde `veri_denetimi` klasörüne girip notebook'u açabilirsin. Baştan çalıştırmak için **Restart Kernel and Run All Cells** kullan.

Notebook hızlı hücrelerde kayıtlı denetim raporunu okur ve ilk hasta grafını yeniden kurar. 1,29 milyon kaydı tekrar taramak istersen son bölümdeki `RUN_FULL_AUDIT` değerini `True` yap. Yeni raporlar `outputs_rerun` klasörüne yazılır; ilk denetim raporu korunur.

Komut isteminden açmak gerekirse:

```bat
cd /d "C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis"
".venv\Scripts\python.exe" -m jupyter lab notebooks
```

Bu komut CMD içindir; PowerShell'de `Set-Location` kullanılır.

## Sonraki adım

Veri uyumluluğu ve çözümleme aşaması tamamlandı. Sonraki iş **GraphSAGE için sayısal graf temsilini hazırlamak**:

1. Hastalık sınıf sırasını ve bulgu kimliklerini sabitlemek.
2. Gözlem değerlerini/default durumunu kaybetmeyen özellikleri tasarlamak.
3. İlişki türlerini kullanan SAGE katmanlarını ve mesaj yönlerini seçmek.
4. Küçük eğitim altkümesinde mini-batch, kayıp ve geri yayılımı doğrulamak.

Henüz model eğitimi veya başarı yüzdesi üretilmedi. Bu aşamanın başarısı, doğru veriyi doğru anlamla modele hazırlamaktır.

## Kaynaklar

- [DDXPlus resmi depo ve alan dokümantasyonu](https://github.com/mila-iqia/ddxplus)
- [İngilizce DDXPlus v2](https://figshare.com/articles/dataset/DDXPlus_Dataset_English_/22687585/2)
- [DDXPlus makalesi](https://arxiv.org/abs/2205.09148)

Tüm yerel sayılar bu klasördeki Python denetiminden elde edilmiştir. Referans klasöründe resmi manifestler ve kullanılan metadata kopyaları saklıdır.
