from pathlib import Path
import nbformat
BASE=Path(__file__).resolve().parent
md=nbformat.v4.new_markdown_cell;code=nbformat.v4.new_code_cell
nb=nbformat.v4.new_notebook()
nb.cells=[
md('''# 03 - GraphSAGE: ilk sayısal graf ve küçük eğitim denemesi

Bu notebook tamamlanmış küçük denemenin sonuçlarını okur ve modelin bir hasta üzerinde çalışmasını tekrar doğrular. Varsayılan olarak yeniden eğitim başlatmaz.

**Kapsam:** Yalnız bilgi grafı tabanlı GraphSAGE. MLP ve alternatif model karşılaştırması yok. Test kümesi kullanılmadı. Dengeli küçük örneklemdeki ölçümler nihai model başarısı değildir.'''),
code('''from pathlib import Path
import sys, json
import pandas as pd
import torch
BASE=Path.cwd()
if not (BASE/'train_pilot.py').exists(): BASE=BASE/'graphsage_pilot'
assert (BASE/'train_pilot.py').exists()
sys.path.insert(0,str(BASE))
from train_pilot import Encoder, KGGraphSAGE, read
results=read(BASE/'outputs/results.json')
print('Donanım:'); print(read(BASE/'hardware.json'))
print('Çalışan ortam:'); print(results['environment'])
print('Eğitilebilir parametre:',results['parameters'])'''),
md('''## 1. Neden bu boyut?

16 GB RAM ve 8 GB VRAM için küçük başlangıç: 64 boyutlu temsil, 3 katman, batch=16, 5 epoch.
Her hastalık için eğitimden 32, doğrulamadan 8 kayıt seçildi. Her bölümün tamamı üzerinden sınıf içi reservoir örneklemesi yapıldı; yeniden train/test bölmesi oluşturulmadı.

Eğitim 1.568, doğrulama 392 kayıttır. Nadir sınıflar bu pilotta eşit temsil edilir; bu dağılım orijinal hasta dağılımından farklıdır.'''),
code('''display(pd.DataFrame([results['config']]).T)
print(read(BASE/'data/sampling.json'))'''),
md('''## 2. Modelin gördüğü sayılar

- Hasta: yaş / 100 ve M/F göstergeleri. 100 sabit bir ölçektir; testten hesaplanmaz.
- Bulgu kavramı: öğrenilebilir kimlik temsili ve öykü göstergesi.
- Gözlem: soru-değer çiftinin öğrenilebilir temsili, bulgu kimliği, default ve öykü göstergeleri, varsa metadata aralığına göre ölçeklenmiş sayısal cevap.
- Hastalık kavramı: bütün hastalarda aynı 49 kimliğin öğrenilebilir temsilleri.

Default gözlemler korunur fakat pozitif gözlemlerden ayrı bir özellikle işaretlenir. INITIAL_EVIDENCE bu ilk modelde kullanılmaz. Gerçek tanı ve ayırıcı tanı dağılımı giriş özelliklerine eklenmez.'''),
code('''encoder=Encoder(BASE/'data')
records=read(BASE/'data/train.json')
record=records[0]
graph=encoder.graph(record)
print(graph)
print('Hasta özellikleri:',graph['patient'].x)
print('İlk gözlem özellikleri:',graph['observation'].x[:5])
assert 'y' not in graph['patient']
print('Hedef yalnız etiketleme aşamasında eklenir:',record['target'])'''),
md('''## 3. Mesaj yönleri ve GraphSAGE

Her ilişki için ayrı SAGEConv kullanılır; komşular ilişki içinde ortalamayla, ilişki çıktıları da ortalamayla birleştirilir. Üç katman uygulanır. ReLU ve dropout kullanılır.

Hasta-gözlem, gözlem-bulgu, hastalık-bulgu ve geçerli grup ilişkilerine ters yönler de eklenir. Böylece **hastalık → bulgu → gözlem → hasta** yolu üç katmanda hasta çıktısına katkı verebilir.

Bu, ilişki bazlı GraphSAGE uyarlamasıdır; R-GCN değildir. Çıktı katmanının doğrusal olması ayrı bir MLP karşılaştırması yapıldığı anlamına gelmez.

Resmi metadata içindeki E_16 tür farkı kaynak ilişki adlarında korunur; bulunmayan beş grup ucuna kenar eklenmez.'''),
code('''display(pd.DataFrame([{'kaynak':a,'ilişki':b,'hedef':c,'kenar':graph[a,b,c].edge_index.shape[1]} for a,b,c in graph.edge_types]))
print('Doğrulama kontrolleri:',results['checks'])'''),
md('''## 4. Eğitimde ne oldu?

Hedef PATHOLOGY, kayıp çapraz entropi, optimizasyon AdamW. Model seçimi bu küçük doğrulama grubunda en düşük kayba göre yapıldı. Test skoru üretilmedi.
CUDA işlemleri nedeniyle tohum sabit olsa da bit düzeyinde aynı sonuç garanti edilmez.'''),
code('''display(pd.DataFrame(results['history']))
display(pd.DataFrame([results['before_training'],results['best_validation']],index=['eğitim öncesi','seçilen epoch']))
print('Seçilen epoch:',results['best_epoch'])
print('Eğitim ve son değerlendirme süresi (sn):',round(results['training_seconds'],1))
print('PyTorch en yüksek tahsisli VRAM (MiB):',round(results['peak_allocated_vram_mib'],1))'''),
md('''## 5. Kaydedilen modeli yükleme ve 49 skor üretme

Aşağıdaki örnek eğitim grubundandır; bağımsız başarı ölçümü olarak kullanılmaz. Softmax değerleri normalize model skorlarıdır, klinik olasılık garantisi değildir.'''),
code('''device=torch.device('cuda' if torch.cuda.is_available() else 'cpu')
checkpoint=torch.load(BASE/'outputs/best_model.pt',map_location=device,weights_only=True)
model=KGGraphSAGE(encoder,graph.edge_types).to(device)
model.load_state_dict(checkpoint['model_state']);model.eval()
with torch.no_grad():
    scores=model(graph.to(device)).softmax(1)[0].cpu()
print('Çıktı boyutu:',tuple(scores.shape))
display(pd.DataFrame({'hastalık':encoder.classes,'model_skoru':scores.numpy()}).sort_values('model_skoru',ascending=False).head(5))'''),
md('''## 6. Dosyalar ve tekrar çalıştırma

- outputs/best_model.pt: seçilen model ve sınıf/kod sözlükleri.
- outputs/results.json: ölçümler, ortam ve kontroller.
- outputs/validation_predictions.json: 392 doğrulama kaydının skorları; sütun sırası feature_schema.json içindeki classes sırasıdır.
- data/train.json ve data/validate.json: seçilen kayıtlar ve özgün bölüm/satır kimlikleri.

Tam pilotu yeniden eğitmek istersen bu klasörde `python train_pilot.py` komutunu çalıştırabilirsin. Bu işlem mevcut pilot çıktılarını yeniler. Şu an yeniden çalıştırman gerekmiyor.

Sonraki aşama: pilotun hata dağılımını incelemek, veri yüklemeyi daha büyük eğitim altkümesine taşımak ve doğrulama protokolünü sabitlemek. Bu küçük deneyden nihai tanı başarısı sonucu çıkarılmamalı.''')]
nb.metadata={'kernelspec':{'display_name':'Python 3 (ipykernel)','language':'python','name':'python3'}}
nbformat.write(nb,BASE/'03_graphsage_ilk_egitim.ipynb')
print('Notebook oluşturuldu.')
