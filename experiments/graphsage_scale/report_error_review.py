from pathlib import Path
import json,collections
import nbformat
BASE=Path(__file__).resolve().parent
OUT=BASE/'analysis/error_review_37'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def main():
    cases=read(OUT/'cases_37.json');groups=read(OUT/'group_summary.json');checks=read(OUT/'checks.json')
    text='''# Büyük denemenin 37 hatası: hasta kaydı incelemesi

22 Ekim 2026. İnceleme, 49.977 eğitim kaydıyla eğitilmiş ve 4. epoch'ta seçilmiş GraphSAGE modelinin 10.000 doğrulama kaydındaki 37 yanlış ilk önerisini kapsar. Küçük pilotun 25 hatası bu belgenin konusu değildir. Yeniden eğitim yapılmadı; test verisine erişilmedi.

## Nasıl inceledik?

Kaydedilmiş 10.000 tahminden gerçek tanısı ilk öneriden farklı olan 37 kaydı seçtik. Kayıt kimliği `validate:N`, özgün doğrulama dosyasındaki sıfır tabanlı N. veri satırını gösterir; CSV başlığı bu sayıya dahil değildir. Her kaydı özgün ZIP'teki yaş, cinsiyet, PATHOLOGY ve EVIDENCES ile eşleştirdik. 37'si de eşleşti; gözlem sayıları token sayılarıyla tutarlıydı. Kaydedilen modeli CPU'da yükleyip 37 skor vektörünü sayısal tolerans içinde yeniden ürettik. Böylece yanlış kayıt/tahmin eşleşmesi veya yanlış model dosyası kullanımı bu kontrollerde görülmedi. Bu, modelin bütün temsil tercihlerini doğrulayan bir kanıt değildir.

Bulgu sorularını ve cevapları resmi sözlükten çözdük. Kayıtta olmayan bir kodu “hayır” olarak yorumlamadık. Kayıtlı default cevapları ayrı işaretledik. Hastalıkların bağlantı kümelerini karşılaştırıp hatalı hastaların gözlemlerini aynı hastalıkta doğru tahmin edilen hastalarla karşılaştırdık. Karşılaştırma örneklem içidir; klinik ayırıcı tanı rehberi değildir.

## Ana bulgular

**37 hastanın tamamında gerçek tanı ikinci sırada.** Bu 37 kayıt Top-1 hatasıdır; Top-2 ve Top-3 içinde gerçek tanı vardır. Bu durum yanlış ilk öneriyi ortadan kaldırmaz.

| Gerçek tanı | İlk öneri | Sayı |
|---|---|---:|
| Akut rinosinüzit | Kronik rinosinüzit | 24 |
| Akut larenjit | Viral farenjit | 8 |
| Kararsız anjina | Kararlı anjina | 3 |
| Epiglottit | Akut larenjit | 1 |
| Kronik rinosinüzit | Akut rinosinüzit | 1 |

### 1. Akut rinosinüzit → kronik rinosinüzit: 24 hasta

Resmi metadata'da iki hastalığın 20 ortak bulgu/öykü kodu var. Akut tarafta ayrıca E_91 (ateş) ve E_209 (aşıların güncel olması) bağlantıları bulunuyor. Bu, yalnız bu iki hastalığın sözlük kümeleri arasındaki farktır; bu kodların tıbben yalnız akut rinosinüzite özgü olduğu anlamına gelmez.

- Yanlış sınıflanan 24 hastanın hiçbirinde bu iki kod kayıtlı değil.
- Doğru sınıflanan 128 akut hastanın 54'ünde E_91, 78'inde E_209 kayıtlı.
- Doğru sınıflanan 191 kronik hastanın hiçbirinde bu iki kod kayıtlı değil.

Bu örüntü, hata grubunun kaynak sözlükteki ayırıcı kodları taşımadığını gösteriyor. Kayıtta olmayan ateş/aşı bilgisi sayısallaştırma sırasında kaybolmuş değildir. Aşı gibi bir alanın sentetik veride sınıfla ilişkili olması modelin veri üretim örüntülerinden yararlanabileceğini düşündürür; klinik genellenebilirlik kanıtı değildir. Yalnız bu tabloyla hataların kaçınılmaz olduğunu söyleyemeyiz; yaş ve cevap değerleri de model girdisidir.

Örnek `validate:9192`: 8 yaş, F. Gerçek tanı akut rinosinüzit. Model skoru kronik için 0,6599, akut için 0,3379. Ağrı yeri soru grubunu geçici çıkarınca ilk öneri akut oluyor. Bu bir hassasiyet deneyi; ağrı bilgisini kalıcı silme gerekçesi değildir.

### 2. Akut larenjit → viral farenjit: 8 hasta

Bu iki hastalığın 13 ortak sözlük kodu var. Larenjit tarafında farklı olan E_116 (son iki haftada soğuk algınlığı) ve E_212 (sesin değişmesi/kısılması) bu 8 hastanın hiçbirinde kayıtlı değil. Doğru sınıflanan 240 larenjit hastasında bu kodlar sırasıyla 163 ve 208 kayıtta var. Viral farenjit tarafına özgü dört bağlantı kodu da hata grubunda kayıtlı değil.

Dolayısıyla bu grubun gözlemleri iki sözlüğün ortak kısmına yakın. Ancak modelde yaş ve cevap değerleri de bulunduğundan yalnız kod varlığıyla tam karar açıklaması yapılamaz. `validate:23745` (10 yaş, F) örneğinde viral farenjit skoru 0,9218, gerçek larenjit skoru 0,0627: her hata yakın iki skorla gerçekleşmiyor.

### 3. Kararsız anjina → kararlı anjina: 3 hasta

İki hastalığın 20 ortak sözlük kodu bulunuyor. Kararsız anjina tarafındaki dört ek kodun hiçbiri üç hatalı kayıtta bulunmuyor: E_13 (son iki haftada kötüleşme/daha az eforla belirti), E_14 (istirahatte göğüs ağrısı), E_148 (bulantı), E_50 (artan terleme). Doğru sınıflanan 194 kararsız anjina kaydında bu kodlar sırasıyla 133, 136, 102 ve 110 hastada var.

`validate:10814` (48 yaş, F) için model kararlı anjinaya 0,9649, gerçek kararsız anjinaya 0,0350 skor veriyor. Bu bir yüksek skorlu yanlış ilk öneridir. Softmax skoru doğrulanmış güven/klinik olasılık değildir; ileride tüm doğrulama örnekleminde kalibrasyon incelenmeli.

### 4. Epiglottit → akut larenjit: 1 hasta

`validate:71761`: 3 yaş, M. Epiglottit tarafında bulunan E_194 (nefes alırken tiz ses), E_66 (belirgin nefes darlığı) ve E_78 (aşırı alkol/alkol bağımlılığı sorusu) kayıtta mevcut. Yani bu hata yalnızca ayırıcı kodların eksikliğiyle açıklanamaz. E_78'in bu yaşta kayıtlı olması ayrıca kaynak sentetik verinin klinik makullüğünün değerlendirilmesi gerektiğini gösteren bir denetim işaretidir; kaydı veya etiketi değiştirmedik.

Model akut larenjite 0,8600, epiglottite 0,1393 skor veriyor. E_55 ağrı yeri grubunu geçici çıkarınca epiglottit ilk sıraya geliyor. E_194 çıkarılınca ise larenjit-epiglottit ham skor farkı büyüyor: modelin E_194'e duyarlı olduğu görülüyor, fakat bütün kayıtla doğru sıralamayı kuramıyor. Tek bir örnekten genel özellik silme kararı çıkaramayız.

### 5. Kronik rinosinüzit → akut rinosinüzit: 1 hasta

`validate:113276`: 97 yaş, F. Akut skoru 0,5351, kronik skoru 0,4622. E_91 ve E_209 kayıtta yok. Bu örnek de “kod yoksa daima kronik seçiliyor” gibi basit bir kuralın modelin tamamını açıklamadığını gösteriyor. Kaynak ayırıcı tanı listesinde akut rinosinüzit ağırlığı kronikten yüksek; buna rağmen mevcut eğitim hedefi PATHOLOGY olduğu için ilk öneri hata sayılıyor.

## Kaynaktaki ayırıcı tanı listesi ne gösteriyor?

37 hatanın 33'ünde modelin yanlış ilk önerisi, kaynağın DIFFERENTIAL_DIAGNOSIS listesinde de var. Bu listeyi yalnız hata incelemesinde okuduk; model girdisi olarak kullanmadık. Kaynak ayırıcı tanı dağılımı ile PATHOLOGY etiketi aynı şey değildir; PATHOLOGY her zaman dağılımın en üstündeki hastalık olmak zorunda değildir. Bu 33 kaydı “doğru” ilan etmiyoruz. İleride sıralama hedefinin değerlendirilmesinde kaynak ayırıcı tanısıyla uyum, ayrı bir ölçüm olarak ele alınabilir; etiketler değiştirilmemeli.

## Bulguyu çıkarma deneyi nasıl yorumlanmalı?

Her hastada bir soru koduna ait bütün cevapları sırayla geçici çıkarıp sabit modeli tekrar çalıştırdık. Takip edilen değer, yanlış ilk önerinin ham skoru eksi gerçek tanının ham skorudur. `margin_drop` pozitifse çıkarma işlemi bu farkı küçültmüş, negatifse büyütmüştür. Bu fark softmax olasılığı değildir.

Çıkarma hem graf yapısını hem komşu ortalamalarını değiştirir; alışılmadık veya tutarsız girdiler oluşturabilir. Sonuçlar yerel model hassasiyetidir; klinik nedensellik, kesin karar açıklaması veya bulguyu veriden silme talimatı değildir. Kayıtta olmayan yeni bulgu eklenmedi. Eğitim verisi ve model ağırlıkları değiştirilmedi.

Her hata için iki sınıftan en yakın eğitim kaydı da token kümesi Jaccard benzerliğiyle bulundu. Bu ölçüm, ortak token sayısının birleşimdeki token sayısına oranıdır; klinik benzerlik değildir ve modelin kullandığı bir kNN algoritması değildir. Yaş farkı yalnız eşit benzerliklerde sıralama için kullanıldı; cinsiyet skora katılmadı. Karşılaştırma yalnız kullanılan 49.977 eğitim kaydını kapsar.

## Sonraki kararı nasıl verelim?

1. Mevcut denemeyi sabit tutalım; hatalı kayıtları veya etiketleri sırf skoru artırmak için değiştirmeyelim.
2. Özellikle E_55 gibi çok cevaplı soruların hasta temsilindeki etkisini inceleyelim. Mevcut yapıda her cevap ayrı gözlem düğümüdür; bir sorunun çok sayıda cevabı komşu ortalamasındaki ağırlığını değiştirebilir. Bunun etkisi ayrı, önceden tanımlanmış GraphSAGE deneyiyle sınanabilir; henüz doğrulanmış bir düzeltme değildir.
3. Ayırt edici kodları taşımayan eğitim kayıtlarının sayısını ölçelim. Daha fazla veri her eksik bilgi sorununu çözmeyebilir.
4. Tam eğitim öncesi bölümler arası tekrar denetimini genişletelim. Mevcut 10.000 doğrulama grubunu inceleyerek geliştirme yapıldığından buradaki sonuçları nihai bağımsız başarı olarak sunmayalım; test kapalı kalsın.

## Dosyalar

- `HASTA_KARTLARI_37.md`: her hastanın gerçek etiketi, ilk beş skoru, tüm kayıtlı soruları/cevapları, kaynak ayırıcı tanısı ve hassasiyet özeti.
- `cases_37.json`: bütün sayısal sonuçlar, tüm çıkarma deneyleri ve yakın eğitim kayıtlarının farkları.
- `group_summary.json`: doğru/yanlış gruplardaki sözlük farkı kodlarının sayımları.
- `checks.json`: kaynak eşleşmesi ve model yeniden üretim kontrolleri.
- `../../inspect_errors.py`: analizi yeniden üreten kod; eğitim başlatmaz, bu analiz çıktılarını yeniler.
- `../../05_buyuk_deneme_hata_incelemesi.ipynb`: kayıtlı sonuçları inceleme defteri; eğitim veya hassasiyet deneyini tekrar başlatmaz.
'''
    (OUT/'INCELEME_OZETI.md').write_text(text,encoding='utf-8')
    lines=['# 37 hasta kartı','','Yaş/cinsiyet ve bulgular sentetik kaynak kayıtlardan alınmıştır. Skorlar model softmax skorudur; klinik olasılık değildir. Kayıtta olmayan bilgi hayır olarak yorumlanmaz. Soru ve kategori metinleri anlam kaybını önlemek için kaynak İngilizcesiyle verilmiştir.','']
    for i,d in enumerate(cases,1):
        lines += [f"## {i}. {d['id']}",'',f"Yaş: {d['age']} | Cinsiyet alanı: {d['sex']} | Gerçek tanı: **{d['target']}** | İlk öneri: **{d['predicted']}**",'', '| Sıra | Hastalık | Model skoru |','|---|---|---:|']
        for j,p in enumerate(d['top5'],1):lines.append(f"| {j} | {p['disease']} | {p['score']:.6f} |")
        lines += ['',f"Kaynak INITIAL_EVIDENCE: {d['source_initial_evidence']} (model girdisinde kullanılmadı).",'','### Kayıtlı gözlemler','','| Token | Soru | Cevap | Default | Öykü |','|---|---|---|---|---|']
        for o in d['observations']:lines.append(f"| {o['token']} | {o['question']} | {o['answer']} | {'Evet' if o['default'] else 'Hayır'} | {'Evet' if o['history'] else 'Hayır'} |")
        lines+=['','### Kaynak ayırıcı tanısı','','PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.','', '| Hastalık | Kaynak ağırlığı |','|---|---:|']
        for a,w in d['source_differential']:lines.append(f'| {a} | {w:.6f} |')
        lines+=['','### En büyük üç yerel hassasiyet','','Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.','','| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |','|---|---|---:|---|']
        for s in d['sensitivity'][:3]:lines.append(f"| {s['evidence']} | {s['question']} | {s['margin_drop']:.4f} | {s['winner_after_removal']} |")
        lines+=['','### Token benzerliğiyle yakın eğitim kayıtları','']
        for disease,rows in d['nearest_training_by_token_jaccard'].items():
            for r in rows:lines.append(f"- {disease}: {r['id']}; Jaccard={r['token_jaccard']:.4f}; yaş={r['age']}, cinsiyet={r['sex']}. Yalnız bu hastada: {', '.join(r['only_patient']) or 'yok'}. Yalnız eğitim komşusunda: {', '.join(r['only_neighbor']) or 'yok'}.")
        lines+=['','---','']
    (OUT/'HASTA_KARTLARI_37.md').write_text('\n'.join(lines),encoding='utf-8')
    md=nbformat.v4.new_markdown_cell;code=nbformat.v4.new_code_cell
    n=nbformat.v4.new_notebook(cells=[md('# 05 - Büyük denemenin 37 hatası\nKayıtlı analiz sonuçlarını okur. Eğitim veya hassasiyet deneyini yeniden başlatmaz. Kayıt dışındaki bilgileri tamamlamaz.'),code("from pathlib import Path\nimport json, pandas as pd\nBASE=Path.cwd()\nif not (BASE/'analysis/error_review_37').exists(): BASE=BASE/'graphsage_scale'\nROOT=BASE/'analysis/error_review_37'\ncases=json.loads((ROOT/'cases_37.json').read_text(encoding='utf-8'))\nprint(json.loads((ROOT/'checks.json').read_text(encoding='utf-8')))\ndisplay(pd.DataFrame([{k:d[k] for k in ['id','age','sex','target','predicted','true_rank']} for d in cases]))"),md('## Bir hasta seç\nAşağıdaki kimliği listedeki herhangi bir kimlikle değiştirebilirsin. Sorular ve cevaplar kaynak İngilizcesiyle gösterilir.'),code("patient_id='validate:71761'\nd=next(x for x in cases if x['id']==patient_id)\nprint('Gerçek tanı:',d['target'],'İlk öneri:',d['predicted'])\ndisplay(pd.DataFrame(d['top5']))\ndisplay(pd.DataFrame(d['observations']))"),md('## Kaynak ayırıcı tanı ve model hassasiyeti\nAyırıcı tanı mevcut modelin girdisi değildir. Soru çıkarma, yerel ve yapay bir hassasiyet deneyi; klinik neden açıklaması değildir.'),code("display(pd.DataFrame(d['source_differential'],columns=['hastalık','kaynak_ağırlığı']))\ndisplay(pd.DataFrame(d['sensitivity']))\nprint(d['nearest_training_by_token_jaccard'])"),md('Tüm hastaların okunabilir kartları: analysis/error_review_37/HASTA_KARTLARI_37.md. Yorum ve sınırlar: INCELEME_OZETI.md.')])
    n.metadata={'kernelspec':{'display_name':'Python 3 (ipykernel)','language':'python','name':'python3'}}
    nbformat.write(n,BASE/'05_buyuk_deneme_hata_incelemesi.ipynb')
    print('37 cards, summary and notebook written.')
if __name__=='__main__':main()
