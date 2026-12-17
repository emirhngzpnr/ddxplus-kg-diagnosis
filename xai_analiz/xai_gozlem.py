from pathlib import Path
import sys,json,html,torch
D=Path(__file__).resolve().parent
R=D.parent
sys.path.insert(0,str(R))
from runtime.inference import prepare_patient,predict_patient,DEFAULT_CHECKPOINT
from runtime.model import KGGraphSAGE
from runtime.report_visuals import observation_rows
esc=html.escape
data=[]
page="""<!doctype html><meta charset=utf-8><title>GraphSAGE | Gözlem duyarlılığı</title><style>body{max-width:1080px;margin:4% auto;font:17px/1.55 Segoe UI;color:#18354b;padding:20px}table{border-collapse:collapse;width:100%;font-size:15px}td,th{padding:10px;text-align:left;border-bottom:1px solid #cad9df}th{background:#163953;color:white}tr:nth-child(even){background:#eff6f8}h2{margin-top:48px;color:#00685e}small{display:block;color:#526678}b{color:#00685e}</style><h1>GraphSAGE tahminleri hangi gözlemlere duyarlı?</h1><p>DDXPlus · Doğrulama · Residual GraphSAGE · 4. epoch</p><p>Her satırda tek bir kayıtlı cevap çıkarıldı ve graf yeniden kuruldu. Yaş, cinsiyet, diğer cevaplar ve model ağırlıkları sabit kaldı. Çıkarma işlemi “hayır” anlamına gelmez. İlk tahminin skoru, değişiklik sonrası da aynı sınıf için ölçüldü.</p><p>Fark = ilk skordan yeni skor çıkarılarak hesaplanan yüzde puan. Pozitif fark, cevap çıkarıldığında skorun düştüğünü gösterir. Satırlar mutlak farka göre sıralıdır. Son sütun gerçek tanının yeni sırasıdır. Skorlar klinik olasılık değildir.</p><p>Üç amaçlı örnek genel performansı temsil etmez. Bağımlı soruların tek tek çıkarılması tutarsız kayıtlar oluşturabilir. Sonuçlar model duyarlılığını gösterir, klinik neden veya bağımsız katkı kanıtı sunmaz.</p>"""
with torch.inference_mode():
 for i in range(1,4):
    path=R/f'patients/hasta_{i}.json'
    ref=predict_patient(path)
    p,e,g=prepare_patient(path)
    m=KGGraphSAGE(e,g.edge_types)
    m.load_state_dict(torch.load(DEFAULT_CHECKPOINT,map_location='cpu',weights_only=True)['model_state'])
    m.eval()
    z=m(g)[0]; a=int(z.argmax()); base=float(z.softmax(0)[a])
    assert e.classes[a]==ref['top5'][0]['disease'] and abs(base-ref['top5'][0]['score'])<1e-6
    raw=json.loads(path.read_text(encoding='utf8')); t=e.classes.index(raw['target'])
    rank=lambda y:y.argsort(descending=True).tolist().index(t)+1
    assert rank(z)==[1,2,6][i-1]
    rows=[]
    for j,r in enumerate(observation_rows(p,e)):
        x=dict(p,tokens=p['tokens'][:j]+p['tokens'][j+1:])
        gg=e.graph(x)
        assert gg.num_edges==g.num_edges-4
        y=m(gg)[0]; s=float(y.softmax(0)[a]); b=int(y.argmax())
        rows.append(dict(token=r['Token'],question=r['Soru / bulgu (metadata)'],answer=r['Kayıtlı cevap'],score=s,drop_pp=100*(base-s),winner=e.classes[b],true_rank=rank(y),true_score=float(y.softmax(0)[t]),logits=y.tolist()))
    rows.sort(key=lambda r:-abs(r['drop_pp']))
    data.append(dict(id=raw['id'],target=raw['target'],prediction=e.classes[a],score=base,rank=rank(z),logits=z.tolist(),classes=e.classes,rows=rows))
    flips=sum(r['winner']!=e.classes[a] for r in rows)
    print(i,flips,[(r['token'],round(r['drop_pp'],5),r['winner'],r['true_rank']) for r in rows[:4]],flush=True)
    page+=f"""<h2>Vaka {i} · {raw['id']}</h2><p>İlk tahmin <b>{e.classes[a]}</b> ({base:.9g}). Gerçek tanı {raw['target']} ({rank(z)}. sıra). {len(rows)} denemenin {flips} tanesinde ilk tahmin değişti.</p><table><tr><th>Çıkarılan cevap ve soru</th><th>İlk sınıfın yeni skoru</th><th>Fark (puan)</th><th>Yeni ilk tahmin</th><th>Gerçek sıra</th></tr>"""
    for r in rows:
        page+=f"""<tr><td>{esc(r['token'])} · {esc(str(r['answer']))}<small>{esc(r['question'])}</small></td><td>{r['score']:.7g}</td><td>{r['drop_pp']:+.5g}</td><td>{esc(r['winner'])}</td><td>{r['true_rank']}</td></tr>"""
    page+='</table>'
assert sum(len(c['rows']) for c in data)==60
(D/'duyarlilik.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
(D/'duyarlilik.html').write_text(page,encoding='utf8')
