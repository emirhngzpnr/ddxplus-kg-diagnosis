from pathlib import Path
import json,shutil,nbformat
BASE=Path(__file__).resolve().parent;EXP=BASE.parent/'graphsage_weighted'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def main():
    full=Path(r'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks\graphsage_full')
    shutil.copy2(full/'outputs/best_validation.json',EXP/'baseline_validation.json')
    weights=read(BASE/'outputs/candidate_loss_weights.json')
    report='''# Akut rinosinüzit: tam modelin hata incelemesi ve tek deney önerisi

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
'''
    (BASE/'SONUCLAR.md').write_text(report,encoding='utf-8')
    (EXP/'BASLATMA_KILAVUZU.md').write_text('''# Kontrollü GraphSAGE denemesi

Bu deney mevcut modelin yerine otomatik geçmez. Yalnız zor akut rinosinüzit örneklerinin eğitim kaybındaki ağırlığı değişir. Eski model ve veri dosyaları korunur. Tam eğitim henüz başlatılmadı.

Bu klasörde **baslat.cmd** dosyasına çift tıkla. Ya da CMD içinde:

```bat
cd /d "C:\\Users\\EMİRHAN\\Documents\\ddxplus-kg-diagnosis\\notebooks\\graphsage_weighted"
"..\\..\\.venv\\Scripts\\python.exe" -u train_weighted.py
```

Hazır graphsage_full/data verisini okur; tekrar veri indirmez ve test arşivini açmaz. Yeni model sıfırdan eğitilir. En fazla 5 epoch; ardışık 2 epoch genel doğrulama kaybı iyileşmezse durur. Ekran kartı bulunamazsa durur. Bilgisayarı prize bağla ve uykuya geçmesini önle; önceki tam eğitim yaklaşık 2 saat 11 dakika sürmüştü, bu koşunun süresi garanti değildir.

Yaklaşık 8.000 kayıtta checkpoint alınır. Ctrl+C ile durdurup aynı komutla son kayıt noktasından devam edebilirsin. Aynı anda ikinci koşu başlatma; kod/ayar/veriyi koşu sırasında değiştirme.

Sonuçlar bu klasörün outputs klasöründedir. results.json oluşunca eğitim tamamlanmıştır. Ardından `python compare_results.py` komutu kayıtlı eski/yeni ölçümleri karşılaştırır. Bu komut yeniden eğitim veya test değerlendirmesi yapmaz. Sohbete “ağırlıklı eğitim bitti” yazman da yeterli; sonuçları kontrol edebiliriz.

Ağırlıklar yalnız eğitim kaybında kullanılır. 4.392 zor akut kayıt 2,0; diğer 9.186 akut kayıt yaklaşık 0,521881; diğer hastalıklar 1,0 ağırlık alır. Böylece akut sınıfının ortalama ağırlığı 1 kalır. İyileşme sonucu henüz yoktur.

Teknik kontrol, üç örnek türünde ağırlıkların doğru hesaplandığını ve küçük CPU koşusunda kesintisiz/kesilip devam edilen eğitimin eşleştiğini denetler; bu model başarı testi değildir. launch_check_result.json içinde kayıtlıdır.

Başarı koşulları ve gerekçe, komşu rhinosinusitis_review/SONUCLAR.md dosyasındadır. Kontrol kodu compare_results.py içinde koşullar sonuç görülmeden sabitlenmiştir. Eski model dosyasına yazılmaz.
''',encoding='utf-8')
    md=nbformat.v4.new_markdown_cell;code=nbformat.v4.new_code_cell
    nb=nbformat.v4.new_notebook(cells=[md('# 07 - Akut rinosinüzit incelemesi\nTam modelin kayıtlı hata analizi. Eğitim veya test çıkarımı başlatmaz.'),code("from pathlib import Path\nimport json,pandas as pd\nBASE=Path.cwd()\ndef read(name): return json.loads((BASE/'outputs'/name).read_text(encoding='utf-8'))\ns=read('summary.json')\ndisplay(pd.DataFrame(s['groups']).T)\nprint(read('candidate_loss_weights.json'))"),code("errors=read('acute_errors_338.json')\ndisplay(pd.DataFrame([{'id':r['id'],'age':r['age'],'sex':r['sex'],'target':r['target'],'prediction':r['prediction'],'true_rank':r['true_rank']} for r in errors]))"),md('## Bir hatanın bütün kayıtlı bulguları\nAşağıdaki hasta kimliğini listedeki başka bir kimlikle değiştirebilirsin. Sorular kaynak İngilizcesiyle gösterilir; kayıtta olmayan bilgi eklenmez.'),code("patient_id=errors[0]['id']\nr=next(x for x in errors if x['id']==patient_id)\nmeta=json.loads((BASE.parent/'graphsage_full/data/release_evidences.json').read_text(encoding='utf-8'))\nrows=[]\nfor t in r['tokens']:\n    parts=t.split('_@_',1); e=parts[0]; value=parts[1] if len(parts)>1 else '1'; m=meta[e]\n    rows.append({'token':t,'question':m['question_en'],'answer':m['value_meaning'].get(value,{}).get('en','Yes' if m['data_type']=='B' else value),'default':str(m['default_value'])==value})\nprint(patient_id,r['age'],r['sex'])\ndisplay(pd.DataFrame(r['top3']))\ndisplay(pd.DataFrame(rows))"),code("features=read('token_comparison.json')\ndisplay(pd.DataFrame([{'token':f['token'],'question':f['question'],'answer':f['answer'],'train_hard_acute_rate':f['train_acute_hard']['rate'],'train_chronic_rate':f['train_chronic']['rate'],'wrong_acute_rate':f['validation_acute_wrong']['rate']} for f in features[:20]]))"),md('Frekans farkları klinik kurallar veya nedensel model açıklaması değildir. Önerilen ağırlıklı kayıp deneyi henüz çalıştırılmadı; baseline korunuyor.')])
    nb.metadata={'kernelspec':{'display_name':'Python 3 (ipykernel)','language':'python','name':'python3'}}
    nbformat.write(nb,BASE/'07_akut_rinosinuzit_incelemesi.ipynb')
    print('Reports and experiment guide created.')
if __name__=='__main__':main()
