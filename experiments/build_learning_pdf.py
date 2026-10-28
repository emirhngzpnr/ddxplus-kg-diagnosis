from pathlib import Path
import re, shutil
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parent
source = Path('C:/Users/EMİRHAN/Desktop/Bitirme-Projesi-Kaynaklar/kaynakca_duzeltilmis.bib')
shutil.copyfile(source, ROOT/'kaynakca.bib')
md = ROOT/'literatur_ve_yol_haritasi.md'
text = md.read_text(encoding='utf-8').replace('Zhihao Han', 'Zhichao Han')
text = text.replace('NeurIPS, Datasets and Benchmarks.', 'NeurIPS 35, Datasets and Benchmarks.')
text = text.replace('54(4), Article 71.', '54(4), 71:1–71:37.')
text = text.replace('** The Web Conference 2025.', '** The Web Conference 2025, 4442–4457. DOI: 10.1145/3696410.3714782.')
text = text.replace('** PMLR 198.', '** PMLR 198, 44:1–44:23.')
md.write_text(text,encoding='utf-8')
pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('ArialBold','C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='ArialBold',italic='Arial',boldItalic='ArialBold')
out=ROOT/'output/pdf'; out.mkdir(parents=True,exist_ok=True)
styles={
 'title': ParagraphStyle('title',fontName='ArialBold',fontSize=23,leading=29,textColor=colors.HexColor('#15324F'),spaceAfter=15),
 'h': ParagraphStyle('h',fontName='ArialBold',fontSize=14,leading=19,textColor=colors.HexColor('#15324F'),spaceBefore=12,spaceAfter=8),
 'p': ParagraphStyle('p',fontName='Arial',fontSize=10.5,leading=16,spaceAfter=9),
 'small': ParagraphStyle('small',fontName='Arial',fontSize=9,leading=13,spaceAfter=8),
 'box': ParagraphStyle('box',fontName='ArialBold',fontSize=10.5,leading=17,textColor=colors.HexColor('#15324F'),alignment=1),
}
story=[]
def p(s,style='p'): story.append(Paragraph(s,styles[style]))
def h(s): p(s,'h')
def box(s):
 t=Table([[Paragraph(s,styles['box'])]],colWidths=[475]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#EAF1F8')),('BOX',(0,0),(-1,-1),0.5,colors.HexColor('#A5BBD1')),('TOPPADDING',(0,0),(-1,-1),12),('BOTTOMPADDING',(0,0),(-1,-1),12)]));story.extend([t,Spacer(1,12)])
def table(rows,widths):
 t=Table([[Paragraph(c,styles['small']) for c in row] for row in rows],colWidths=widths,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#EAF1F8')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),0.4,colors.HexColor('#D4DDE6')),('LEFTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),5)]));story.extend([t,Spacer(1,10)])

p('Bilgi grafından<br/>GraphSAGE ile tanı önerisine','title')
p('DDXPlus bitirme projesi • Öğrenme notu • 21 Ekim 2026','small')
p('Bu not, sohbetimizdeki açıklamayı örneklerle bir araya getirir. Amaç, oluşturduğumuz grafın neyi temsil ettiğini ve GraphSAGE modelinin bu grafı nasıl kullanacağını anlamaktır. Buradaki graf şeması proje tasarımıdır; DDXPlus makalesinin hazır bir GraphSAGE mimarisi değildir.')
h('1. Grafımız iki bilgi katmanını birleştiriyor')
p('<b>Hastaya ait katman:</b> Bu kişinin hangi bulguları, hangi değerlerle kayıtlı? Yaş, cinsiyet, semptomlar ve hasta öyküsü bu taraftadır.')
p('<b>Hastalıklara ait katman:</b> Veri setinin açıklama dosyasında hangi hastalıklar hangi bulgularla ilişkilendirilmiş? İki katman ortak bulgu kavramlarında birleşir.')
box('Hasta → Kayıtlı gözlem → Bulgu kavramı ← Hastalık kavramı')
h('2. Hasta, gözlem ve kavram neden ayrı?')
p('İlk hastanın kaydındaki <b>E_91</b>, ateş sorusuna pozitif yanıtı temsil eder. Grafımızda hasta, bu hastaya ait ateş gözlemi ve ortak ateş kavramı ayrı düğümlerdir.')
box('Hasta → Ateş gözlemi: Evet → Ateş kavramı (E_91)')
p('Ağrı şiddetinde ayrım daha belirgindir: bir hastanın cevabı 4, başka bir hastanın cevabı 7 olabilir. Soru/kavram aynı kalırken hastaya ait gözlem değişir.')
box('Hasta → Ağrı şiddeti gözlemi: 4 → Ağrı şiddeti kavramı (E_56)')
table([['<b>Düğüm</b>','<b>Taşıdığı bilgi</b>'],['Hasta','Yaş ve cinsiyet gibi kişiye ait özellikler.'],['Gözlem','Hastanın cevap değeri ve varsayılan değer durumu.'],['Bulgu kavramı','Sorunun/bulgunun ortak kimliği.']],[115,360])
p('Bu, cevap değerlerini kaybetmemek için seçtiğimiz başlangıç tasarımıdır. GraphSAGE kullanmak için zorunlu olan tek graf biçimi değildir.','small')

story.append(PageBreak())
h('3. E ve V kodlarını nasıl okumalıyız?')
p('<b>E_...</b> bir bulgunun/sorunun kimliğidir. <b>V_...</b> bir cevap değerinin kimliğidir. Kodların anlamını <b>release_evidences.json</b> sözlüğünden öğreniriz. Kimlik numarasının tek başına tıbbi anlamı yoktur.')
table([['<b>Kodlanmış kayıt</b>','<b>Anlamı</b>'],['E_91','Ateş sorusuna pozitif yanıt.'],['E_55_@_V_89','Ağrı yeri sorusu + alın cevabı.'],['E_56_@_4','Ağrı şiddeti sorusu + doğrudan 4 değeri.']],[155,320])
p('<b>_@_</b>, soru kodu ile cevap değerini ayırır. Aynı soru birden fazla cevap alabilir: alın, sağ yanak ve sol şakak ayrı kayıtlar olarak aynı ağrı yeri sorusuna bağlanabilir.')
p('“Token” derken burada hastanın EVIDENCES listesindeki tek bir kodlanmış bulgu kaydını kastediyoruz. Bu kullanım, dil modellerinin metni parçaladığı tokenlarla aynı şey değildir.')
p('<b>Varsayılan değer önemlidir:</b> Her kayıt pozitif semptom değildir. Örneğin E_57_@_V_123, “nowhere” değeridir; bunu “ağrı başka yere yayılıyor” diye yorumlamayız. Eksik bilgiyi de otomatik olarak açık bir “hayır” cevabına çevirmeyiz.')
h('4. Bilgi grafının hastalık tarafı')
p('Resmi hastalık sözlüğündeki ilişkileri “hastalık → ilişkili bulgu” biçiminde ekledik. Bu bağlantı, iki kavramın veri setinin bilgi dosyasında ilişkilendirildiğini söyler; kesin tanı, nedensellik veya nicel olasılık anlamına gelmez.')
box('Hasta bilgisi + Hastalık-bulgu ilişkileri<br/>ortak bulgu kavramlarında buluşur.')
h('5. Gerçek tanıyı neden hastaya bağlamıyoruz?')
p('Eğitim verisinde gerçek tanı bilinir. Ancak “hasta → gerçek tanısı” bağlantısını girdiye eklersek modele cevabı baştan vermiş oluruz. Bu duruma <b>etiket sızıntısı</b> denir.')
p('Prototipimizde 49 hastalık kavramının tamamı aynı statik bilgi katmanında yer alır. Hastanın gerçek tanısına bakarak hastalık düğümü seçmeyiz. <b>PATHOLOGY</b> ve <b>DIFFERENTIAL_DIAGNOSIS</b> hedef alanları, hasta girdisinden ayrı tutulur.')
p('Gerçek tanı, modelin tahminini değerlendirmek ve eğitim hatasını hesaplamak için kullanılır. Grafa cevabı veren bir hasta-tanı kenarı olarak eklenmez.')

story.append(PageBreak())
h('6. GraphSAGE bu yapıda ne yapacak?')
p('Düğümleri sayısal vektörlerle temsil edeceğiz. <b>Vektör</b>, burada bir sayı listesi demektir. GraphSAGE, her düğümün temsilini kendi özellikleri ve komşularından topladığı bilgilerle günceller. Komşuluk birleştirme işleminin parametreleri eğitim sırasında öğrenilir [3].')
box('Düğümün kendi özellikleri + Komşu bilgilerinin özeti<br/>↓<br/>Öğrenilen dönüşüm<br/>↓<br/>Düğümün yeni temsili')
p('Örneğin hasta düğümü, ateş gözlemi, sigara kullanımı ve ağrı şiddeti gibi komşularından bilgi toplayabilir. Amaç yalnızca komşuları saymak değildir; tahmin için yararlı bir hasta temsili öğrenmektir.')
h('7. Bağlantı çizmek, bilginin ulaşmasını garanti etmez')
p('Bizim şemamızda hasta ile hastalık kavramı arasında gözlem ve bulgu düğümleri vardır. Hastalık bilgisinin hastaya ulaşması, <b>mesaj yönlerine ve katman sayısına</b> bağlıdır. JSON içindeki ilişkiler ile modeldeki hesaplama akışını ayrıca tasarlamamız gerekir.')
p('Standart GraphSAGE farklı ilişki türlerini kendiliğinden ayrı anlamlarla işlemez. Türleri özelliklerde temsil etmek veya ilişkilere göre ayrı toplama işlemleri kullanmak bir tasarım kararıdır. Bu karar henüz kesinleşmiş değildir.')
h('8. Hasta temsilinden tanı sıralamasına')
box('Hasta temsili → 49 hastalık için skor → Sıralama → İlk 3 / ilk 5 öneri')
p('Hasta temsilini bir çıktı katmanına vereceğiz. Bu katman her hastalık için skor üretecek. Eğitim sırasında tahminleri gerçek tanıyla karşılaştırıp hatayı hesaplayacağız; geri yayılım ile model ağırlıkları güncellenecek.')
p('Öğrenme, bu güncellemenin çok sayıda eğitim hastası üzerinden tekrarlanmasıdır. Üretilen skorlar, ayrıca doğrulanmadan klinik hastalık olasılığı olarak sunulmamalıdır.')
h('9. Şu anda hangi aşamadayız?')
p('<b>Tamamlanan:</b> Hasta kayıtlarını anlamlandırma ve hastalık-bulgu bilgileriyle birleştiren graf prototipi.')
p('<b>Sıradaki:</b> Düğüm özelliklerini sayısallaştırma; mesaj yönleri, ilişki türleri ve GraphSAGE katmanlarını belirleme; küçük bir eğitim altkümesinde eğitim akışını doğrulama.')
p('<b>Henüz yapılmayan:</b> GraphSAGE eğitimi ve başarı ölçümü. Bu not eğitilmiş bir modelin sonucunu anlatmıyor.')

# Kullanıcının düzelttiği BibTeX dosyasından tüm kaynakları üret.
bib=source.read_text(encoding='utf-8-sig')
entries=[]
for block in re.split(r'(?m)^@',bib)[1:]:
 key=block.split('{',1)[1].split(',',1)[0]
 fields=dict(re.findall(r'^\s*(\w+)\s*=\s*\{(.*)\},?\s*$',block,re.M))
 entries.append((key,{k:v.replace('{','').replace('}','') for k,v in fields.items()}))
assert len(entries)==12
for start in (0,6):
 story.append(PageBreak())
 h('Kaynakça' + (' (devam)' if start else ''))
 if start==0:
  p('Künyeler, kullanıcının sağladığı kaynakca_duzeltilmis.bib dosyasından alınmıştır. [1] veri setinin, [2] bilgi grafı kavramının, [3] GraphSAGE yönteminin temel kaynağıdır. Diğer kayıtlar proje için daha önce seçilen tamamlayıcı okuma listesidir. Projeye özgü graf şeması ve uygulama durumu bu kaynaklardan alınmış deneysel sonuçlar değildir.','small')
 for i,(key,f) in enumerate(entries[start:start+6],start+1):
  authors=f['author'].split(' and ')
  author=authors[0]+' ve diğerleri' if len(authors)>3 else '; '.join(authors)
  venue=f.get('journal',f.get('booktitle', 'arXiv:'+f.get('eprint','')))
  extra=''
  for k,label in [('volume','cilt'),('number','sayı'),('pages','sayfa')]:
   if k in f: extra+=f", {label} {f[k].replace('--','-')}"
  p(f"<b>[{i}] {escape(f['title'])}</b><br/>{escape(author)} ({f['year']}). {escape(venue+extra)}.",'small')
  if 'doi' in f: p('DOI: '+escape(f['doi']),'small')
  p(f'<link href="{escape(f["url"])}" color="#245F8F">{escape(f["url"])}</link>','small')
  story.append(Spacer(1,6))

def footer(c,doc):
 c.setFont('Arial',8);c.setFillColor(colors.HexColor('#60758A'))
 c.drawString(54,30,'DDXPlus | Bilgi grafı ve GraphSAGE | Öğrenme notu')
 c.drawRightString(A4[0]-54,30,str(doc.page))
doc=SimpleDocTemplate(str(out/'DDXPlus_Bilgi_Grafi_ve_GraphSAGE.pdf'),pagesize=A4,rightMargin=54,leftMargin=54,topMargin=42,bottomMargin=48,title='DDXPlus: Bilgi Grafı ve GraphSAGE',author='Proje çalışma notları')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print('PDF oluşturuldu; 12 kaynak düzeltildi.')
