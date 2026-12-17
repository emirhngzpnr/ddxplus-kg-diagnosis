from pathlib import Path
import json,collections
D=Path(__file__).resolve().parent
a,c=[json.loads((D/(x+'.json')).read_text()) for x in ['akut','kronik']]
A,C='Acute rhinosinusitis','Chronic rhinosinusitis'
assert len(a)==1866 and len(c)==2717
s="""<!doctype html><meta charset=utf-8><title>Rinosinüzit | GraphSAGE</title><style>body{max-width:940px;margin:4% auto;font:17px/1.55 Segoe UI;color:#18334a;padding:20px}table{width:100%;border-collapse:collapse}td,th{text-align:right;padding:8px;border-bottom:1px solid #ddd}th{background:#18334a;color:white}tr:nth-child(even){background:#edf6fa}h2{color:#06685c}</style><h1>Akut ve kronik rinosinüzit</h1><p>4.583 doğrulama kaydı · Residual GraphSAGE · Epoch 4</p><p>Her satırda belirtilen cevaplar özgün kayıttan silinerek graf yeniden kuruldu. Diğer cevaplar ve ağırlıklar sabit tutuldu. Hata, 49 sınıf arasında ilk tahminin yanlış olmasıdır.</p>"""
def table(h,rows):
 global s
 s+='<table><tr>'+''.join('<th>'+x+'</th>' for x in h)+'</tr>'
 for row in rows:
    print(*row)
    s+='<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>'
 s+='</table>'
rows=[]
for k in ['base','58','59','both']:
 x=sum(r[k][0]!=A for r in a);y=sum(r[k][0]!=C for r in c)
 rows.append([dict(base='Yok',both='İkisi',**{'58':'E_58','59':'E_59'})[k],x,y,x+y,round(100*(1-y/len(c)),3)])
 print(k,collections.Counter(r[k][0] for r in c))
table(['Çıkarılan','Akut hata','Kronik hata','Toplam hata','Kronik recall %'],rows)
for code,title in [('E_59','Ağrının başlama hızı'),('E_58','Ağrı yerinin tarifindeki kesinlik')]:
 s+=f'<h2>{code} · {title}</h2>'
 def v(r):
    l=[t.split('_@_')[1] for t in r['answers'] if t.startswith(code+'_')]
    assert len(l)<=1
    return l[0] if l else 'Yok'
 rows=[]
 for val in sorted(set(map(v,a+c)),key=lambda z:int(z) if z.isdigit() else 100):
    aa=[r for r in a if v(r)==val];cc=[r for r in c if v(r)==val]
    rows.append([val,len(aa),len(cc),sum(r['base'][0]!=A for r in aa),sum(r[code[2:]][0]!=C for r in cc)])
 table(['Değer','Akut','Kronik','Özgün akut hata','Cevap silinince kronik hata'],rows)
s+='<p>Değerler veri setindeki cevaplardır. Başlama hızı, hastalığın süresini ölçmez. Aynı cevabın iki grupta görülmesi diğer bulguların aynı olduğunu göstermez. Cevabı silmek olumsuz cevap vermekle eşdeğer değildir. Bu işlem alışılmadık girdiler yaratabilir. Bulgular sabit modelin duyarlılığıyla sınırlıdır. Test verisi kullanılmadı.</p>'
(D/'karsilastirma.html').write_text(s,encoding='utf8')
