from pathlib import Path
from html import escape
import json,re,textwrap,math,subprocess,tempfile,shutil,os
COLORS = {'patient': '#2563eb', 'observation': '#16a34a', 'evidence': '#f59e0b', 'disease': '#dc2626'}
def observation_rows(patient, encoder):
    rows = []
    for index, token in enumerate(patient['tokens']):
        code, sep, value = token.partition('_@_')
        meta = encoder.e[code]
        if not sep:
            value = '1'
        meaning = meta.get('value_meaning', {}).get(value, {})
        answer = meaning.get('en') if isinstance(meaning, dict) else None
        if meta['data_type'] == 'B':
            answer = 'Evet (1)' if value == '1' else 'Hayır (0)'
        elif not answer:
            answer = value  # Sayısal değer veya açıklaması olmayan ham kod.
        default = str(meta['default_value']) == value
        rows.append({'Gözlem': index + 1, 'Tür': 'Hasta öyküsü' if meta['is_antecedent'] else 'Semptom / bulgu',
                     'Kod': code, 'Soru / bulgu (metadata)': meta.get('question_en') or code,
                     'Kayıtlı cevap': answer, 'Ham değer': value,
                     'Durum': 'Kayıtlı varsayılan cevap — olumlu bulgu sayılmadı' if default else 'Kayıtlı cevap',
                     'Token': token})
    return rows

def filtered_graph(patient, encoder, graph, result=None, full=False):
    """Yalnız gerçek kenarlar. Kimlikler HeteroData yerel indekslerini korur."""
    observed_evidence = set(graph['observation'].evidence_id.tolist())
    disease_indices = {encoder.classes.index(r['disease']) for r in result['top3']} if result else set()
    selected = {'patient': {0}, 'observation': set(range(graph['observation'].num_nodes)),
                'evidence': observed_evidence, 'disease': disease_indices}
    if full:
        selected = {kind: set(range(graph[kind].num_nodes)) for kind in graph.node_types}
    rows = observation_rows(patient, encoder)
    nodes, edges = [], []
    ranks = {row['disease']: i+1 for i, row in enumerate(result['top3'])} if result else {}
    for kind, indices in selected.items():
        for position, i in enumerate(sorted(indices)):
            if kind == 'patient':
                label = 'Hasta'; detail = f"Yaş: {patient['age']} | Cinsiyet: {patient['sex']}"
            elif kind == 'observation':
                row = rows[i]; label = f"Gözlem {i+1}: {row['Kayıtlı cevap']}"
                detail = '\n'.join(f'{k}: {v}' for k,v in row.items())
            elif kind == 'evidence':
                code = encoder.codes[i]; meta = encoder.e[code]
                label = f"{code}: {meta.get('question_en') or code}"
                detail = label + '\n' + ('Hasta öyküsü' if meta['is_antecedent'] else 'Semptom / bulgu')
            else:
                name = encoder.classes[i]; label = f'{ranks[name]}. {name}' if name in ranks else name
                detail = f"Aday: {name}\nICD-10: {encoder.c[name].get('icd10-id', 'Belirtilmemiş')}"
            nodes.append({'id': f'{kind}:{i}', 'label': textwrap.shorten(label, width=36, placeholder='…'),
                          'title': escape(detail).replace('\n', '<br>'), 'color': COLORS[kind],
                          'group': kind, 'shape': 'dot', 'size': 22 if kind == 'patient' else 12,
                          'font': {'size': 17},
                          'x': {'patient': -570, 'observation': -190, 'evidence': 190, 'disease': 570}[kind],
                          'y': (position - (len(indices)-1)/2) * (120 if kind == 'disease' else 55)})
            if full:
                radius = {'patient': 0, 'observation': 350, 'evidence': 900, 'disease': 1350}[kind]
                angle = 2 * math.pi * position / max(1, len(indices))
                nodes[-1].update(x=radius*math.cos(angle), y=radius*math.sin(angle))
    if full:
        for (source, relation, target) in graph.edge_types:
            for a, b in graph[source, relation, target].edge_index.t().tolist():
                edges.append({'id': f'edge:{len(edges)}', 'from': f'{source}:{a}', 'to': f'{target}:{b}',
                              'arrows': 'to', 'color': {'color': '#b2bdca', 'opacity': 0.3},
                              'width': 0.5, 'title': escape(f'{source}:{a} — {relation} → {target}:{b}')})
        assert len(nodes) == sum(graph[k].num_nodes for k in graph.node_types)
        assert len(edges) == sum(graph[k].edge_index.shape[1] for k in graph.edge_types)
        return nodes, edges, []
    # Ters çiftler yalnız görünümde tek çizgi olur; ilişki türleri araç ipucunda saklanır.
    grouped = {}
    for (source, relation, target) in graph.edge_types:
        for a,b in graph[source, relation, target].edge_index.t().tolist():
            if a in selected[source] and b in selected[target]:
                src, dst = f'{source}:{a}', f'{target}:{b}'
                key = tuple(sorted((src, dst)))
                grouped.setdefault(key, []).append(f'{source}:{a} — {relation} → {target}:{b}')
    for (src,dst), relations in grouped.items():
        edges.append({'from': src, 'to': dst, 'title': '<br>'.join(escape(x) for x in relations)})
    linked = {e[k] for e in edges for k in ('from', 'to')}
    isolated = []
    for n in nodes:
        if n['group'] == 'disease' and n['id'] not in linked:
            n['title'] += '<br>Bu filtrelenmiş görünümde bağlantısı yok; yapay kenar eklenmedi.'
            n['label'] += '\n(bağlantısız aday)'
            isolated.append(encoder.classes[int(n['id'].split(':')[1])])
    return nodes, edges, isolated

ROOT=Path(__file__).resolve().parents[1]
def save_graph(patient,encoder,graph,result,output_path,full=False):
    nodes,edges,isolated=filtered_graph(patient,encoder,graph,result,full=full)
    template=(ROOT/'assets/graph_template.html').read_text(encoding='utf-8')
    template=re.sub(r'nodes = new vis.DataSet\(\[.*?\]\);',lambda _: 'nodes = new vis.DataSet('+json.dumps(nodes,ensure_ascii=True)+');',template)
    template=re.sub(r'edges = new vis.DataSet\(\[.*?\]\);',lambda _: 'edges = new vis.DataSet('+json.dumps(edges,ensure_ascii=True)+');',template)
    if full:
        header = '<section style="padding:16px;font-family:Arial"><h2>Model girdisinin tamamı — tüm düğümler ve yönlü kenarlar</h2><p>Mavi: hasta · Yeşil: gözlem · Turuncu: 223 bulgu · Kırmızı: 49 hastalık</p><p>'+str(len(nodes))+' düğüm; '+str(len(edges))+' yönlü kenar. Ters ilişkiler dahil hiçbir kenar birleştirilmedi. Hastalık düğümleri gerçek etiketten bağımsız olarak her hastada bulunur.</p><p>Yoğun görünümü yakınlaştırın veya listeden düğüm seçin. Bu graf mimari şeması ya da önem analizi değil, modele verilen HeteroData grafının tamamıdır.</p><label>Düğüme git: <select id="node-picker"><option value="">Bir düğüm seçin</option>'+''.join('<option value="'+escape(n['id'])+'">'+escape(n['id']+' — '+n['label'])+'</option>' for n in nodes)+'</select></label></section>'
        template=re.sub(r'<body><section.*?</section>',lambda _: '<body>'+header,template,flags=re.S)
        template=template.replace('container.clientWidth/1800','container.clientWidth/3100')
        template=template.replace('drawGraph();','drawGraph(); document.getElementById("node-picker").addEventListener("change",function(){if(this.value){network.selectNodes([this.value]);network.focus(this.value,{scale:1.1,animation:true});}});')
    path=Path(output_path);path.write_text(template,encoding='utf-8');return path
def chart(result,output_path,symlog=False):
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="430" style="font-family:Arial;background:white">']
    parts.append('<text x="30" y="35" font-size="24">Skor sırasındaki ilk üç sınıf</text>')
    vals=[r['score'] for r in result['top3']];minimum=min([v for v in vals if v>0] or [1e-6])/10
    def scale(v):return math.log10(1+v/minimum)/math.log10(1+1/minimum) if symlog else v
    for j,row in enumerate(result['top3']):
        y=90+j*85;v=row['score']
        parts.append(f'<text x="295" y="{y+26}" font-size="19" text-anchor="end">{escape(row["disease"])}</text><rect x="310" y="{y}" width="{max(0,scale(v))*680}" height="40" fill="#2563eb"/><text x="1005" y="{y+26}" font-size="18">{v:.7g}</text>')
    parts.append('<line x1="310" y1="310" x2="990" y2="310" stroke="#172b42"/>')
    for v in ([0,minimum,math.sqrt(minimum),1] if symlog else [0,.25,.5,.75,1]):
        x=310+680*scale(v);parts.append(f'<text x="{x}" y="337" text-anchor="middle" font-size="16">{v:.2g}</text>')
    label='Log benzeri ölçek; çubuk uzunlukları doğrusal karşılaştırılamaz.' if symlog else 'Model skoru; doğrusal 0–1 ölçek'
    parts.append(f'<text x="310" y="370" font-size="18">{label}</text><text x="30" y="410" font-size="17">Skorlar kalibre klinik olasılıklar değildir.</text></svg>')
    html_path=Path(output_path).with_suffix('.html');html_path.write_text('<!doctype html><meta charset="utf-8"><style>body{margin:0}</style>'+''.join(parts),encoding='utf-8')
    candidates=[os.environ.get('CHROME_PATH',''),r'C:\Program Files\Google\Chrome\Application\chrome.exe',r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',shutil.which('google-chrome'),shutil.which('chromium')]
    browser=next((p for p in candidates if p and Path(p).is_file()),None)
    if not browser:raise RuntimeError('PNG üretmek için Chrome/Edge gerekiyor. CHROME_PATH ayarlanabilir.')
    with tempfile.TemporaryDirectory(prefix='ddx-chart-') as profile:
        subprocess.run([browser,'--headless','--disable-gpu','--hide-scrollbars','--no-first-run','--no-default-browser-check','--user-data-dir='+profile,'--window-size=1200,430','--screenshot='+str(Path(output_path).resolve()),html_path.resolve().as_uri()],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=60)
    assert Path(output_path).is_file()
def save_score_plot(result,output_path):chart(result,output_path,True)
