from pathlib import Path
import json,statistics
D=Path(__file__).resolve().parent
rs=json.loads((D/'akut.json').read_text())
A='Acute rhinosinusitis'
good=[r for r in rs if r['base'][0]==A]
bad=[r for r in rs if r['base'][0]!=A]
s="""<!doctype html><meta charset=utf-8><title>Akut rinosinüzit | Duyarlılık</title><style>body{max-width:980px;margin:5% auto;padding:15px;font:17px/1.55 Segoe UI;color:#17314a}table{border-collapse:collapse;width:100%}th,td{padding:9px;text-align:right;border-bottom:1px solid #ccd}th{background:#153957;color:white}td:first-child,th:first-child{text-align:left}h2{color:#066960}</style><h1>Akut rinosinüzit tahminlerinde ağrı cevaplarının etkisi</h1><p>Residual GraphSAGE · Epoch 4 · 1.866 doğrulama kaydı</p><p>İlk tahminler önceki sonuçlarla birebir eşleşti. 1.539 doğru, 327 yanlış. E_58 ağrının yerinin ne kadar kesin tarif edildiğini, E_59 ağrının ne hızla başladığını sorar. Her denemede belirtilen cevapları orijinal kayıttan çıkarıp grafı yeniden oluşturduk. Kayıtta bulunmayan cevaplar için girdi değişmedi.</p><table><tr><th>Çıkarılan cevap</th><th>Girdi değişti</th><th>Düzelen</th><th>Bozulan</th><th>Akut recall</th></tr>"""
for key,labels in [('58',['E_58']),('59',['E_59']),('both',['E_58','E_59'])]:
 a=sum(r[key][0]==A for r in bad); b=sum(r[key][0]!=A for r in good)
 n=sum(any(t.split('_@_')[0] in labels for t in r['answers']) for r in rs)
 print(key,n,a,b,(1539+a-b)/1866)
 s+=f'<tr><td>{" + ".join(labels)}</td><td>{n}</td><td>{a}</td><td>{b}</td><td>%{100*(1539+a-b)/1866:.2f}</td></tr>'
s+='</table><p>Düzelen sütunu ilk tahmini yanlışken akut sınıfına dönenleri, bozulan sütunu ilk tahmini doğruyken başka sınıfa geçenleri sayar. Başlangıç recall değeri %82,48.</p>'
for code in ['E_58','E_59']:
 s+=f'<h2>{code} cevap dağılımı</h2><table><tr><th>Kayıtlı değer</th><th>İlk tahmin doğru</th><th>İlk tahmin yanlış</th><th>Grup içi hata oranı</th></tr>'
 def val(r):return next((t.split('_@_')[1] for t in r['answers'] if t.startswith(code+'_')),'Yok')
 for v in sorted(set(map(val,rs)),key=lambda x:int(x) if x.isdigit() else 99):
    a,b=[sum(val(r)==v for r in group) for group in [good,bad]]
    print(code,v,a,b)
    s+=f'<tr><td>{v}</td><td>{a}</td><td>{b}</td><td>%{100*b/(a+b):.2f}</td></tr>'
 s+='</table>'
s+='<h2>Yorum sınırı</h2><p>Yalnız gerçek etiketi akut olan kayıtlar incelendi. Kronik hastaların ne kadarının yanlışlıkla akut sayılacağı ölçülmedi. Cevabı silmek negatif cevap vermek anlamına gelmez ve alışılmadık kayıtlar oluşturabilir. Ölçülen değişim model duyarlılığıdır. Klinik neden veya genel performans artışı göstermez. Model yeniden eğitilmedi ve test kullanılmadı.</p>'
(D/'akut.html').write_text(s,encoding='utf8')
