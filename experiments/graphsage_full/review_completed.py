"""Verify and summarize completed training; no training or test access."""
from pathlib import Path
import sys,json,hashlib,sqlite3,math
import torch,nbformat
SRC=Path(r'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks\graphsage_full')
OUT=Path(__file__).resolve().parent/'completed_review'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2),encoding='utf-8')
def main():
    OUT.mkdir(exist_ok=True);r=read(SRC/'outputs/results.json');identity=read(SRC/'outputs/identity.json');v=read(SRC/'outputs/best_validation.json')
    assert read(SRC/'outputs/progress.json')['phase']=='completed'
    assert r['config']==identity['config'] and not r['test_used']
    assert sha(SRC/'train_full.py')==identity['training_code_sha256']
    assert sha(SRC.parent/'graphsage_pilot/train_pilot.py')==identity['model_code_sha256']
    assert sha(SRC/'data/patients.sqlite')==identity['prepared_data']['database_sha256']
    for name,digest in identity['prepared_data']['metadata_sha256'].items():assert sha(SRC/'data'/name)==digest
    cm=torch.tensor(v['confusion_matrix']);classes=v['classes'];n=int(cm.sum());correct=int(cm.diag().sum());wrong=n-correct
    f1=(2*cm.diag()/(cm.sum(0)+cm.sum(1)).clamp(min=1)).mean().item()
    assert n==132448 and abs(correct/n-r['best_validation']['top1'])<1e-10 and abs(f1-r['best_validation']['macro_f1'])<1e-7
    best=torch.load(SRC/'outputs/best_model.pt',map_location='cpu',weights_only=True)
    last=torch.load(SRC/'outputs/last_checkpoint.pt',map_location='cpu',weights_only=True)
    assert best['epoch']==r['best_epoch']==min(r['history'],key=lambda x:x['validation_loss'])['epoch']
    assert best['classes']==classes and last['state']['history']==r['history'] and last['state']['bad_epochs']==2
    sys.path.insert(0,str(SRC.parent/'graphsage_pilot'));from train_pilot import Encoder,KGGraphSAGE
    enc=Encoder(SRC/'data')
    with sqlite3.connect(f'file:{(SRC/"data/patients.sqlite").as_posix()}?mode=ro',uri=True) as c:
        sample=json.loads(c.execute("SELECT record FROM patients WHERE split='validate' AND idx=0").fetchone()[0])
    g=enc.graph(sample);model=KGGraphSAGE(enc,g.edge_types);model.load_state_dict(best['model_state']);model.eval()
    with torch.no_grad():logits=model(g)
    assert logits.shape==(1,49) and torch.isfinite(logits).all()
    rows=[];pairs=[]
    for i,name in enumerate(classes):
        support=int(cm[i].sum());tp=int(cm[i,i]);pred=int(cm[:,i].sum())
        rows.append({'disease':name,'support':support,'correct':tp,'wrong':support-tp,'recall':tp/support,'precision':tp/pred if pred else 0.,'f1':2*tp/(support+pred) if support+pred else 0.})
        for j,b in enumerate(classes):
            if i!=j and cm[i,j]:pairs.append({'true':name,'predicted':b,'count':int(cm[i,j])})
    pairs.sort(key=lambda x:x['count'],reverse=True);rows.sort(key=lambda x:x['f1'])
    save(OUT/'per_class.json',rows);save(OUT/'confusions.json',pairs)
    checks={'training_and_model_code_hashes_match':True,'prepared_database_and_metadata_hashes_match':True,'completed_status':True,'selected_checkpoint_loads':True,'single_validation_record_forward_shape':[1,49],'confusion_matrix_top1_and_macro_f1_recomputed':True,'n':n,'correct_top1':correct,'wrong_top1':wrong,'best_epoch':best['epoch'],'early_stopping_bad_epochs':last['state']['bad_epochs'],'test_accessed':False,'full_validation_inference_rerun':False,'top3_top5_source':'saved training evaluation, not recoverable from confusion matrix'}
    save(OUT/'verification.json',checks);save(OUT/'results_snapshot.json',r)
    hours=int(r['elapsed_seconds']//3600);minutes=int(r['elapsed_seconds']%3600//60)
    lines=['# Tam GraphSAGE eğitimi sonuç incelemesi','', '22 Ekim 2026. Kullanıcının başlattığı eğitim tamamlandı. Bu incelemede yeni eğitim veya test değerlendirmesi yapılmadı.','',f"Eğitim: **{r['config']['train_n']:,}** kayıt. Doğrulama: **{n:,}** kayıt. Süre: yaklaşık **{hours} saat {minutes} dakika** (kaydedilen çalışma süresi; duraklamalar hariç). Kaynak bölümler korundu; doğrulamayla aynı girdiyi taşıyan 5.525 eğitim kaydı dışlandı.",'','## Seçilen model','',f"- Seçilen epoch: **{r['best_epoch']}**.",f'- Doğru ilk öneri: **{correct:,}/{n:,} (%{100*correct/n:.4f})**.',f'- Yanlış ilk öneri: **{wrong}**.','- Kaydedilmiş Top-3 ve Top-5: **%100**.',f'- Macro-F1: **{f1:.6f}**.','', 'Bunlar geliştirme doğrulaması sonuçlarıdır. Bağımsız nihai test sonucu ve klinik başarı iddiası değildir. Önceki 10.000 kayıttaki 37 hata ile buradaki hata sayısı aynı örneklemde hesaplanmadığından doğrudan karşılaştırılmamalıdır.','', '## Neden 5 yerine 3 epoch? Neden ilk model seçildi?','', 'En fazla 5 epoch ve ardışık 2 epoch doğrulama kaybı iyileşmezse durma kuralı eğitimden önce belirlendi. En düşük doğrulama kaybı ilk epoch’ta elde edildi. İkinci ve üçüncü epoch’ta bu kayıp iyileşmediği için erken durma çalıştı. Bu hata veya yarıda kalma değildir.','', '| Epoch | Eğitim kaybı | Doğrulama kaybı | Top-1 | Yanlış ilk öneri |','|---|---:|---:|---:|---:|']
    for x in r['history']:lines.append(f"| {x['epoch']} | {x['train_loss']:.6f} | {x['validation_loss']:.6f} | %{x['validation_top1']*100:.4f} | {round(n*(1-x['validation_top1']))} |")
    lines+=['','Üçüncü epoch’ta Top-1 daha yüksek (439 hata), ancak kayıp daha yüksek. Çapraz entropi yalnız ilk sıranın doğru olmasına değil, doğru tanıya verilen skora da duyarlıdır. Önceden belirlenmiş seçim ölçütünü sonuca bakıp değiştirmedik. `best_model.pt` 1. epoch’a, `last_checkpoint.pt` son duruma aittir; aynı dosya değildir.','', '## En sık karışan hastalıklar','','| Gerçek tanı | İlk öneri | Sayı |','|---|---|---:|']
    for p in pairs:lines.append(f"| {p['true']} | {p['predicted']} | {p['count']} |")
    acute=next(x for x in rows if x['disease']=='Acute rhinosinusitis')
    lines+=['',f"Akut rinosinüzit için doğru ilk öneri {acute['correct']}/{acute['support']} (%{100*acute['recall']:.2f}). Genel yüksek oran bütün hastalıklarda aynı başarının elde edildiği anlamına gelmez.",'','## Doğrulananlar ve sınırlar','','Kod, metadata ve hazır veri tabanı özetleri eğitim kimliğiyle eşleşti. Kaydedilen model açıldı ve bir doğrulama girdisinden 49 sonlu skor üretti. Karışıklık matrisinden toplam sayı, Top-1 ve Macro-F1 tekrar hesaplandı. Checkpoint epoch bilgisi, history ve erken durma durumu tutarlı.','', '132.448 girdinin tamamında tekrar çıkarım yapılmadı. Top-3/5 ve kayıp, eğitim sırasında kaydedilmiş ölçümlerden aktarıldı; karışıklık matrisi bunları tek başına doğrulayamaz. Bu çalışmada test dosyasına erişilmedi. Tarihsel ilk veri denetiminde test yapısının incelendiği önceki raporda açıklanmıştır; model eğitim/test performansı değerlendirmesi yapılmamıştır.','', '## Sonraki adım','','Bu checkpoint ve ayarlar korunarak hasta girdisinden ilk üç öneriyi veren çıkarım arayüzü hazırlanabilir. Ardından hocanın 4. maddesindeki LLM açıklama katmanı, yalnız kayıtlı bulgulara dayalı ve yeni belirti eklenmesini denetleyen biçimde kurulabilir. Skorları artırmak için doğrulama üzerinde sınırsız ayar araması yapılmamalı; test hocanın belirlediği son aşamaya bırakılmalı.','', 'Önceki 37 hasta incelemesi farklı model ve örnekleme aittir; burada aynı hastalar için aynı sıralamanın geçerli olduğu varsayılmamalıdır. Yeni 454 hatanın hasta bazındaki ayrıntılı açıklaması bu raporda yapılmadı; burada sınıf düzeyinde hata dağılımı incelendi.']
    (OUT/'SONUCLAR.md').write_text('\n'.join(lines),encoding='utf-8')
    lines=['# Hastalık bazında doğrulama sonuçları','','F1 küçükten büyüğe. Recall: gerçek hastalık kayıtlarında ilk önerinin doğru olma oranı.','', '| Hastalık | Kayıt | Doğru | Yanlış | Recall | F1 |','|---|---:|---:|---:|---:|---:|']
    for x in rows:lines.append(f"| {x['disease']} | {x['support']} | {x['correct']} | {x['wrong']} | {x['recall']:.4f} | {x['f1']:.4f} |")
    (OUT/'SINIF_SONUCLARI.md').write_text('\n'.join(lines),encoding='utf-8')
    md=nbformat.v4.new_markdown_cell;code=nbformat.v4.new_code_cell
    nb=nbformat.v4.new_notebook(cells=[md('# 06 - Tam eğitim sonuçları\nKayıtlı sonuçları okur; eğitim veya test değerlendirmesi başlatmaz.'),code("from pathlib import Path\nimport json, pandas as pd\nBASE=Path.cwd()\nREVIEW=BASE/'completed_review'\ndef read(p): return json.loads(p.read_text(encoding='utf-8'))\nr=read(REVIEW/'results_snapshot.json')\nprint('Eğitim:',r['config']['train_n'],'Doğrulama:',r['config']['validation_n'])\ndisplay(pd.DataFrame(r['history']))"),md('Model seçimi doğrulama kaybına göre yapıldı. Üçüncü epoch’un Top-1 değeri daha yüksek olsa da en düşük kayıp birinci epoch’tadır.'),code("print('Seçilen epoch:',r['best_epoch'])\nprint(r['best_validation'])\nprint(read(REVIEW/'verification.json'))"),code("display(pd.DataFrame(read(REVIEW/'per_class.json')))\ndisplay(pd.DataFrame(read(REVIEW/'confusions.json')))"),md('Bunlar geliştirme doğrulaması ölçümleridir; nihai test veya klinik başarı değildir. Top-1 ve Macro-F1 matristen yeniden hesaplandı; tam doğrulama çıkarımı tekrarlanmadı.')])
    nb.metadata={'kernelspec':{'display_name':'Python 3 (ipykernel)','language':'python','name':'python3'}}
    nbformat.write(nb,OUT.parent/'06_tam_egitim_sonuclari.ipynb')
    print(json.dumps(checks));print(json.dumps(acute))
if __name__=='__main__':main()
