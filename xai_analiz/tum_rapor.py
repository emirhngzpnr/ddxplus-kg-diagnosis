import json,html
from pathlib import Path
from collections import defaultdict,Counter
D=Path(__file__).resolve().parent
def read(f):return json.loads((D/f).read_text(encoding='utf-8-sig'))
o=read('tum.json');rs=read('vaka.json');meta=read('../metadata/release_evidences.json')
assert len(o)==len(rs)==4583 and not read('kontrol.json')['conflicts']
group=defaultdict(list); freq=[Counter(),Counter(),Counter()]
for r in rs:
 x=o[r['id']];t=r['target'];b,p=x['base']
 g=2 if t.startswith('Chronic') else int(b!=t)
 codes={v.split('_@_')[0] for v in r['tokens']}
 assert codes==set(x)-{'base'}
 freq[g].update(codes)
 for k in codes:
    w,s=x[k];group[k].append((g,b!=w,w==t,abs(p-s)))
def summary(k):
 a=group[k]
 return [k,len(a),sum(f for g,f,y,d in a),sum(g==1 and y for g,f,y,d in a),sum(g==0 and not y for g,f,y,d in a),sum(g==2 and not y for g,f,y,d in a),round(100*sum(d for g,f,y,d in a)/len(a),4)]
rows=sorted(map(summary,group),key=lambda r:(-r[2],-r[-1],r[0]))
print(len(rows),sum(r[1] for r in rows),rows[:10])
def label(k):return k+' · '+meta[k]['question_en']
def table(head,rows):
 return '<table><tr>'+''.join('<th>'+v+'</th>' for v in head)+'</tr>'+''.join('<tr>'+''.join('<td>'+html.escape(str(v))+'</td>' for v in row)+'</tr>' for row in rows)+'</table>'
s="""<!doctype html><meta charset=utf-8><title>Rinosinüzit | Soru duyarlılığı</title><style>body{font:16px/1.55 Segoe UI;color:#17304a;max-width:1150px;margin:4% auto;padding:18px}td,th{padding:9px;text-align:right;border-bottom:1px solid #dde5ee}td:first-child,th:first-child{text-align:left;max-width:410px}th{background:#17304a;color:white}tr:nth-child(even){background:#edf6fa}h2{color:#00685e}table{width:100%;border-collapse:collapse}</style><h1>Rinosinüzit tahminlerini hangi sorular değiştiriyor?</h1>"""
s+=f'<p>Epoch 4 · 1.866 akut ve 2.717 kronik doğrulama kaydı · {len(rows)} farklı soru · {sum(r[1] for r in rows):,} çıkarma deneyi</p><p>Her hastada tek bir sorunun tüm kayıtlı cevaplarını çıkardık. Örneğin birden çok ağrı bölgesi varsa tümü birlikte silindi. Her deneme özgün graf girdisinden başladı. Model ağırlıkları sabit kaldı. İlk tahminleri ve E_58 ile E_59 denemelerini eski sonuçlarla karşılaştırdık.</p>'
head=['Soru','Kayıt','İlk tanı değişti','Akut düzeldi','Akut bozuldu','Kronik bozuldu','Ort. mutlak fark (puan)']
def tab(rr):return table(head,[[label(k),*rest] for k,*rest in rr])
s+='<h2>En fazla ilk tahmin değişikliği görülen 10 soru</h2><p>Sıralama değişen ilk tahmin sayısına göredir. Sık kaydedilen sorular daha çok değişiklik yaratabilir. Son sütun yalnız o sorunun bulunduğu kayıtlarda gerçek sınıfın softmax skorundaki ortalama mutlak değişimi yüzde puanla verir.</p>'+tab(rows[:10])
f=[[k,*[round(100*z[k]/n,2) for z,n in zip(freq,[1539,327,2717])]] for k in group]
f.sort(key=lambda x:(-abs(x[1]-x[2]),x[0]))
print(f[:5])
s+='<h2>Doğru ve hatalı akut tahminler arasındaki farklar</h2><p>Sorunun kayıtta bulunma oranı (%). İlk iki grup arasındaki mutlak farka göre sıralandı. Kayıtlı varsayılan cevaplar dahildir. Bu oranlar belirtinin olumlu cevaplanma oranı değildir.</p>'+table(['Soru','Akut doğru (1.539)','Akut yanlış (327)','Kronik (2.717)'],[[label(k),*rest] for k,*rest in f[:10]])
s+='<h2>Etiket kontrolü ve sınırlar</h2><p>132.448 doğrulama kaydında yaş, cinsiyet ve sıralanmış cevaplar üzerinden 132.232 farklı girdi bulundu. Aynı girdiye farklı gerçek tanı atanmış grup yoktu. Yakın benzerlikler bu kontrolün dışında kalır.</p><p>Bir cevabı silmek “hayır” demek değildir. Bağımlı soruların tek tek silinmesi olağandışı girdiler yaratabilir. Bu sonuçlar sabit modelin duyarlılığını ölçer. Hataların klinik nedenini ya da tekrar eğitimde beklenen başarıyı göstermez. Satırlar aynı hastaları içerebilir. Test kullanılmadı.</p><details><summary>Tüm sorular</summary>'+tab(rows)+'</details>'
(D/'tum_rapor.html').write_text(s,encoding='utf8')
special={'E_56_@_7','E_56_@_8','E_59_@_5','E_59_@_6'}
n=sum(bool(special.intersection(r['tokens'])) for r in rs if r['target'].startswith('Acute'))
print(n,1866-n,327/(1866-n))
assert all(o[r['id']]['base'][0]==r['target'] and r['target'].startswith('Acute') for r in rs if special.intersection(r['tokens']))
extra=f'<h2>Ağrı şiddeti ve başlama hızı</h2><p>E_56 (ağrı şiddeti) 7 veya 8 ya da E_59 (başlama hızı) 5 veya 6 olan {n} ayrı kayıt vardı. Tamamı akut ve doğru tahmin edildi. Kalan {1866-n} akut hastada hata oranı %{32700/(1866-n):.2f}. Bu örüntü iki sınıfın doğrulama kayıtlarıyla sınırlıdır. Tek başına tanı kuralı değildir.</p><p>İlk iki grupta kayıt oranları en fazla ayrışan 10 değerli cevap. Payda ilgili sütundaki tüm hastalardır. Son sütun cevabın bulunduğu akut kayıt sayısıdır.</p>'+table(['Kod','Akut doğru %','Akut yanlış %','Kronik %','Akut sayı'],read('cevaplar.json')[:10])
(D/'tum_rapor.html').write_text(s+extra,encoding='utf8')
flags=special|{'E_209','E_91'}
subset=[r for r in rs if flags.intersection(r['tokens'])]
assert len(subset)==1530 and all(r['target'].startswith('Acute') and o[r['id']]['base'][0]==r['target'] for r in subset)
note='<h2>327 hata hangi grupta toplandı?</h2><p>Aşıların güncel olması (E_209), ateş (E_91), ağrı şiddeti 7–8 veya başlangıç hızı 5–6 cevaplarından en az biri 1.530 akut kayıtta vardı. Hepsi doğru tahmin edildi. Kalan 336 akut hastanın 327’si kronik olarak sınıflandırıldı. Bu dört işaret kronik grupta görülmedi. Bir kodun bulunmaması olumsuz yanıt sayılmadı.</p><p>Bu örüntü aynı doğrulama sonuçları incelenerek bulundu. Sentetik üretim kurallarına bağlı olabilir. Modelin bu kuralı birebir kullandığı gösterilmedi. E_55 silindiğinde 326 akut hata düzelirken 2.232 kronik ve 1 akut doğru tahmin bozuldu. Çoklu cevapların birlikte silinmesi ve bağımlı soruların kalması bu değişimi etkileyebilir.</p>'
(D/'tum_rapor.html').write_text((s+extra).replace('<h2>En fazla',note+'<h2>En fazla'),encoding='utf8')
