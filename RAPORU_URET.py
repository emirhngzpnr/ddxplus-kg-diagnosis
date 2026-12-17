from pathlib import Path
import json,base64,html,hashlib
import torch
from runtime.inference import prepare_patient,predict_patient
from runtime.model import KGGraphSAGE
from runtime.report_visuals import observation_rows,save_graph,save_score_plot,filtered_graph,chart
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs';OUT.mkdir(exist_ok=True)
def esc(x):return html.escape(str(x),quote=True)
def data_image(p):return 'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
def main():
    manifest=json.loads((ROOT/'patients/manifest.json').read_text(encoding='utf-8'))
    sections=[];summary=[]
    for i,item in enumerate(manifest,1):
        path=ROOT/item['file'];raw=json.loads(path.read_text(encoding='utf-8'))
        patient,encoder,graph=prepare_patient(path)
        pred=predict_patient(path)
        # Target is used only after prediction to determine reference rank.
        ck=torch.load(ROOT/'artifacts/residual_epoch4.pt',map_location='cpu',weights_only=True)
        model=KGGraphSAGE(encoder,graph.edge_types);model.load_state_dict(ck['model_state']);model.eval()
        with torch.inference_mode():ranking=model(graph)[0].argsort(descending=True).tolist()
        rank=ranking.index(encoder.classes.index(raw['target']))+1
        assert pred['top5'][0]['disease']==item['expected_first'] and rank==item['expected_rank'],'Reference prediction changed'
        result={'epoch':pred['epoch'],'top3':pred['top5'][:3],'note':pred['note']}
        folder=OUT/f'hasta_{i}';folder.mkdir(exist_ok=True)
        payload={**result,'id':raw['id'],'reference_target':raw['target'],'reference_rank':rank,'input_sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
        (folder/'tahmin.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding='utf-8')
        graph_path=save_graph(patient,encoder,graph,result,folder/'hasta_grafi.html')
        full_path=save_graph(patient,encoder,graph,result,folder/'hasta_grafi_tam.html',full=True)
        save_score_plot(result,folder/'tani_skorlari_symlog.png')
        chart(result,folder/'tani_skorlari.png')
        nodes,edges,_=filtered_graph(patient,encoder,graph,result)
        n=sum(graph[k].num_nodes for k in graph.node_types);e=sum(graph[k].edge_index.shape[1] for k in graph.edge_types)
        rows=observation_rows(patient,encoder)
        table='<table><thead><tr><th>Token</th><th>Kayıtlı soru</th><th>Cevap</th><th>Tür ve durum</th></tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(v)+'</td>' for v in [r['Token'],r['Soru / bulgu (metadata)'],r['Kayıtlı cevap'],r['Tür']+'; '+r['Durum']])+'</tr>' for r in rows)+'</tbody></table>'
        scores='<table><tr><th>Sıra</th><th>Sınıf</th><th>Model skoru</th></tr>'+''.join(f'<tr><td>{j}</td><td>{esc(x["disease"])}</td><td>{x["score"]:.9g}</td></tr>' for j,x in enumerate(result['top3'],1))+'</table>'
        title=['Doğru akut rinosinüzit tahmini','Akut ve kronik rinosinüzit karışması','İlk beş dışında kalan akut larenjit'][i-1]
        comment=['Gerçek etiket ilk sırada. Çok küçük ikinci ve üçüncü skorlar güçlü alternatif tanı anlamına gelmez.','Model kronik rinosinüziti ilk sıraya koyuyor; gerçek akut etiketi ikinci sırada. Graf bu hatanın nedenini tek başına kanıtlamaz.','Gerçek akut larenjit etiketi altıncı sırada. Sadeleştirilmiş görünümde gerçek tanı düğümü yoktur; tam görünüm 49 hastalığın hepsini içerir.'][i-1]
        full_html=full_path.read_text(encoding='utf-8')
        graph_html=graph_path.read_text(encoding='utf-8')
        sections.append(f'<section id="hasta{i}"><h2>Vaka {i} · {title}</h2><p>Kayıt: {esc(raw["id"])} · Yaş: {patient["age"]} · Cinsiyet: {esc(patient["sex"])}</p><p><strong>Gerçek etiket:</strong> {esc(raw["target"])} · <strong>Gerçek etiket sırası:</strong> {rank}</p><p>{comment}</p><h3>Tahminler</h3>{scores}<img alt="Doğrusal model skorları" src="{data_image(folder/"tani_skorlari.png")}"><details><summary>Çok küçük skorlar için log benzeri ölçek</summary><p>Bu ölçekte çubuk uzunlukları doğrusal olasılık karşılaştırması değildir.</p><img alt="Log benzeri ölçekte skorlar" src="{data_image(folder/"tani_skorlari_symlog.png")}"></details><h3>1. Sadeleştirilmiş hasta grafı</h3><p>Tam graf: {n} düğüm, {e} yönlü kenar. Görünüm: {len(nodes)} düğüm, {len(edges)} çizgi. Tüm kayıtlı gözlemler gösterilir; evidence ve hastalıklar filtrelenir.</p><iframe title="Hasta {i} grafı" sandbox="allow-scripts" srcdoc="{esc(graph_html)}"></iframe><h3>2. Modelin kullandığı tam hasta grafı</h3><p>{n} düğüm ve {e} yönlü kenarın tamamı gösterilir. 223 bulgu ve 49 hastalık düğümü bulunur. Oklar ilişki yönünü gösterir; ters kenarlar korunur. Düğüm listesinden seçim yaparak yakınlaştırabilirsiniz.</p><iframe title="Hasta {i} tam grafı" sandbox="allow-scripts" srcdoc="{esc(full_html)}"></iframe><details><summary>Hastanın tüm kayıtlı cevapları ({len(rows)})</summary>{table}</details></section>')
        summary.append(payload)
        print(f'Vaka {i}: {raw["id"]}; rank={rank}; graph={len(nodes)} nodes/{len(edges)} lines',flush=True)
    report='<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>DDXPlus üç hasta proje raporu</title><style>body{font:17px/1.55 Arial;color:#183047;max-width:1250px;margin:36px auto;padding:0 24px}h1{font-size:34px}h2{margin-top:40px;border-bottom:2px solid #d8e1ea;padding-bottom:12px}h3{margin-top:28px}table{width:100%;border-collapse:collapse;margin:16px 0}th,td{border:1px solid #d6dfe8;padding:10px;text-align:left}th{background:#eaf0f6}img{max-width:100%}iframe{width:100%;height:1170px;border:1px solid #d6dfe8}summary{cursor:pointer;font-weight:bold;padding:12px;background:#edf3f8}nav a{margin-right:24px}small{color:#52657a}section{margin-top:45px} @media print{iframe{display:none}details{display:block}}</style><h1>Bilgi grafı tabanlı tanı önerisi</h1><p>Üç doğrulama hastası üzerinde residual GraphSAGE · 9 Kasım 2026</p><p>Bu rapor kod tarafından üretilir. Seçilen epoch 4 modelinin bir doğru ve iki hatalı tahminini gösterir. Yeni eğitim veya test değerlendirmesi yapılmaz. Vakalar amaçlı seçilmiştir; bu üç örnek üzerinden genel başarı oranı çıkarılmaz.</p><p><strong>Proje durumu:</strong> 1.020.077 eğitim, 132.448 doğrulama kaydı. Tam doğrulama Top-1 %99,6814; akut rinosinüzit recall %82,48. LLM açıklama ve ayırıcı tanı listesi değerlendirmesi tamamlanmadı.</p><p><strong>Yorumlama:</strong> Tahmin tam graf üzerinde yapılır. Görsel kenarlar kayıt ve metadata ilişkileridir; model önem ağırlıkları veya neden açıklaması değildir. Skorlar kalibre klinik olasılık değildir. Gerçek etiket yalnız değerlendirmede kullanılır.</p><nav><a href="#hasta1">Vaka 1</a><a href="#hasta2">Vaka 2</a><a href="#hasta3">Vaka 3</a></nav>'+''.join(sections)+'<h2>Yeniden üretim ve sınırlar</h2><p>Python kodu: RAPORU_URET.py. Girdiler patients/ altında, hasta başına HTML, PNG ve JSON çıktıları outputs/ altında yer alır. Her çalıştırma raporun tüm hasta bilgilerini ve görsellerini birlikte yeniler. Ana HTML görselleri ve graf kaynaklarını kendi içinde barındırır; görüntüleme için internet veya Python gerekmez.</p><p>Doğru ve hatalı akut vakalar önceki doğrulama analizindeki ilgili grupların en küçük kaynak satır indeksidir. Üçüncü vaka tam doğrulamadaki tek Top-5 dışı kayıttır. Seçim rastgele değildir. Referans: DDXPlus, https://github.com/mila-iqia/ddxplus. Kullanılan metadata kaynak koşullarına tabidir.</p></html>'
    (ROOT/'UC_HASTA_RAPORU.html').write_text(report,encoding='utf-8')
    (OUT/'tum_tahminler.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print('Report: '+str(ROOT/'UC_HASTA_RAPORU.html'))
if __name__=='__main__':main()


