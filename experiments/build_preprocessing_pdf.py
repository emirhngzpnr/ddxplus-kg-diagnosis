from pathlib import Path
import json
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'output/pdf/DDXPlus_Veri_Hazirlama_ve_Sayisallastirma.pdf'
OUT.parent.mkdir(parents=True,exist_ok=True)
pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'))
pdfmetrics.registerFont(TTFont('ArialBold','C:/Windows/Fonts/arialbd.ttf'))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='ArialBold',italic='Arial',boldItalic='ArialBold')
navy=colors.HexColor('#15324F')
styles={
'title':ParagraphStyle('title',fontName='ArialBold',fontSize=23,leading=29,textColor=navy,spaceAfter=16),
'h':ParagraphStyle('h',fontName='ArialBold',fontSize=14,leading=19,textColor=navy,spaceBefore=10,spaceAfter=9),
'p':ParagraphStyle('p',fontName='Arial',fontSize=10.5,leading=16,spaceAfter=10),
's':ParagraphStyle('s',fontName='Arial',fontSize=9,leading=13,spaceAfter=6)}
story=[]
def p(t,s='p'):story.append(Paragraph(t,styles[s]))
def h(t):p(t,'h')
def page():story.append(PageBreak())
def table(rows,widths):
    t=Table([[Paragraph(c,styles['s']) for c in row] for row in rows],colWidths=widths,repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#EAF1F8')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.4,colors.HexColor('#D4DDE6')),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]))
    story.extend([t,Spacer(1,10)])

p('DDXPlus: veri hazırlama<br/>ve sayısallaştırma','title')
p('Bitirme projesi uygulama notu | 22 Ekim 2026 | Sürüm 1','s')
p('<b>Proje:</b> Semptom ve Hasta Öyküsünden Bilgi Grafı Tabanlı Açıklanabilir Tanı Önerisi')
p('Bu belge, GraphSAGE eğitiminden önce ve eğitim sırasında uyguladığımız veri kontrollerini, sayısal özellikleri ve graf tasarımını açıklar. Öğretim üyesine yöntem sunumu için hazırlanmıştır. Yapılmış işlemler ile henüz tamamlanmamış kontroller ayrı belirtilmiştir.')
h('1. Ham veriden modele giden yol')
table([['Aşama','Bizim uygulamamız'],['Kontrol ve uyumluluk','Dosya/kod uyumunu ve kayıt alanlarını denetleme.'],['Örnek seçimi ve tekrar kontrolü','Özgün eğitim/doğrulama ayrımını koruma; seçilmiş girdilerin çakışmasını kontrol etme.'],['Sayısallaştırma','Yaş, cinsiyet, cevap değerleri ve kimlikleri sayısal özelliklere dönüştürme.'],['Graf oluşturma','Hasta, gözlem, bulgu ve hastalık düğümlerini ilişkilerle bağlama.'],['Öğrenme','GraphSAGE ile temsilleri öğrenip 49 hastalık için skor üretme.']],[140,335])
h('2. Veri kaynağı ve mevcut bölümler')
p('İngilizce DDXPlus verisi kullanıldı: 1.025.602 eğitim, 132.448 doğrulama ve 134.529 test kaydı; 49 hastalık ve 223 bulgu tanımı. Bunların 110’u semptom, 113’ü hasta öyküsü olarak işaretli. Yeni bir train/test ayrımı oluşturulmadı.')
p('İlk denetimde üç hasta arşivinin dosya özetleri resmi İngilizce sürümle eşleşti. Bulgu sözlüğü farklı dosya biçimlendirmesine rağmen JSON içeriği açısından aynıydı. Önceki hastalık sözlüğündeki kimlikler E_ kodlarıyla uyumlu değildi; yedeği korunup resmi İngilizce v2 sözlüğü kullanıldı. Önceki dosyanın neden farklı olduğu kesin olarak bilinmiyor.')
p('Bu belge, önceki öğrenme notundan sonraki uygulama durumunu anlatır: sayısallaştırma ve iki GraphSAGE denemesi artık tamamlandı. Önceki PDF’nin tarihsel içeriği değiştirilmedi.','s')

page();h('3. Temizlik: neyi kontrol ettik, neyi değiştirdik?')
p('Temizlik, burada bütün eksik veya default cevapları silmek anlamına gelmiyor. Öncelik; kodların çözümlenmesi, kayıtların tutarlılığı ve model girdisinin doğru kurulmasıdır.')
table([['Kontrol / durum','Uygulanan işlem ve sınırı'],['Hasta kayıtları','Bölümlerdeki şema, bulgu/değer kodları, yaş/cinsiyet alanları, PATHOLOGY, başlangıç bulgusunun kayıtta bulunması ve aynı kayıt içindeki birebir token tekrarları denetlendi; bu kontrollerde hata raporlanmadı.'],['Ayırıcı tanı dağılımları','İlk denetimde bölüm başına yalnız ilk 20 dağılım kontrol edildi. Bütün dağılımların kapsamlı denetlendiği iddia edilmez; mevcut model bunları girdi olarak kullanmaz.'],['Eksik grup referansları','Sözlükte hedefi bulunmayan 5 grup bağlantısı kurulmadı. Bu nedenle hasta kayıtları silinmedi.'],['E_16 tür farkı','Evidence ve conditions dosyalarının sınıflandırması farklı. Bulgu özelliği evidence kaynağından, ilişki türü conditions kaynağından alındı; fark kaydedildi.'],['Default cevaplar','Korundu ve is_default göstergesiyle işaretlendi. Eksik bir bulgu otomatik olarak açık bir “hayır” cevabına dönüştürülmedi.']],[130,345])
h('4. Eğitim ve doğrulama tekrarları')
p('Karşılaştırma imzası: <b>yaş + cinsiyet + sıralanmış bulgu tokenları</b>. Bu, aynı kişi kimliğini değil, aynı model girdisini arar. Aynı girdiler farklı sentetik kayıtlarda da bulunabilir.')
p('Küçük denemede seçilen 1.568 eğitim ve 392 doğrulama kaydı arasında ortak girdi yoktu. Büyük denemede seçilen 50.000 eğitim kaydından 23’ü, seçilen doğrulama girdileriyle eşleşti. Bu 23 kayıt yalnız deneyin eğitiminden çıkarıldı: <b>49.977 eğitim ve 10.000 doğrulama</b> kaydı kullanıldı. Kaynak dosyalar değiştirilmedi.')
p('Seçilmiş özgün altkümelerde bölüm içi tekrarlar da vardı: eğitimde 81, doğrulamada 3 ek kayıt aynı imzayı paylaşıyordu; bunlar bölüm içinde korundu. Tüm veri seti için eğitim-doğrulama tekrar denetimi henüz tamamlanmadı.','s')

page();h('5. Verileri hangi sayısal vektörlere çevirdik?')
p('<b>Vektör</b>, bu bağlamda bir sayı listesidir. Bazı özellikleri sabit kurallarla dönüştürdük; kimlik temsillerini ise eğitim sırasında öğrenilen embedding tablolarıyla oluşturduk.')
table([['Düğüm / bilgi','Başlangıç temsili'],['Hasta','[yaş/100, M göstergesi, F göstergesi]. Örnek: 45 yaş ve M için [0.45, 1.0, 0.0].'],['Bulgu kavramı','Bulgu kimliğinin öğrenilebilir temsili + is_antecedent özelliğinin doğrusal dönüşümü.'],['Hastaya ait gözlem','Soru-cevap çifti temsili + bulgu kimliği temsili + dört sayısal özelliğin doğrusal dönüşümü.'],['Gözlemin dört özelliği','[is_default, is_antecedent, ölçeklenmiş sayısal değer, sayısal_mı].'],['Hastalık kavramı','Bütün hasta graflarında aynı 49 hastalık kimliği için öğrenilebilir temsiller.']],[135,340])
h('6. Kod numarası bir büyüklük değildir')
p('E_91 gibi kodlar kimliktir. “91” sayısını bulgunun şiddeti olarak modele vermedik. Kimlik bir embedding tablosundan <b>64 sayılık bir temsile</b> çevrildi. Bu temsil başlangıçta rastgeleydi; eğitim sırasında güncellendi. Her boyuta ayrı bir tıbbi anlam atamıyoruz.')
p('E_... bir soru/bulgu kimliği, V_... bir cevap kategorisinin kimliğidir. Örneğin E_55_@_V_89, ağrı yeri sorusuna “alın” cevabını temsil eder. Soru ve cevabı birlikte tutmak, aynı cevap kodunu bağlamından koparmamayı sağlar.')
h('7. Ölçekleme ve default örneği')
p('Sayısal cevaplarda (değer - minimum) / max(maksimum - minimum, 1) kullanıldı. Minimum ve maksimum metadata’daki olası değerlerden geliyor; testten öğrenilmiyor. Örneğin tanımlı aralık 0-10 ise 4 cevabı 0,4 olur. Bu örnek ölçekleme mantığını gösterir.')
p('E_57_@_V_123 gibi “nowhere” cevabı pozitif yayılım bulgusu olarak yorumlanmaz; gözlem korunur, default özelliği işaretlenir. Sayısal olmayan cevapların sayısal_değer alanı 0’dır; sayısal_mı göstergesi bu durumu gerçek sayısal sıfırdan ayırır.')
p('Yaş/100 sabit bir ölçeklemedir; değerlerin mutlaka 0-1 arasında kalmasını garanti eden kırpma değildir. Başlangıç bulgusu (INITIAL_EVIDENCE) bu ilk modelin girdisine eklenmedi.','s')

page();h('8. Sayısal özellikleri grafa nasıl bağladık?')
p('Her hasta için bağımsız bir graf oluşturuldu. Dört düğüm türü var: hasta, hastaya ait gözlem, bulgu kavramı ve hastalık kavramı. Bulgunun genel anlamı ile hastanın o bulguya verdiği cevap ayrı tutuldu.')
table([['İlişki ailesi','Anlamı'],['Hasta - gözlem','Bu gözlem hangi hastanın kaydında?'],['Gözlem - bulgu','Bu cevap hangi soruya/bulguya ait?'],['Hastalık - semptom','Resmi sözlükteki hastalık-semptom bağlantısı.'],['Hastalık - öykü','Resmi sözlükteki hastalık-öykü bağlantısı.'],['Bulgu - üst bulgu','Hedefi bulunan soru grubu bağlantısı.']],[150,325])
p('Her ilişkiye ters yön eklendi: toplam <b>10 yönlü ilişki türü</b>. Bu bağlantılar kesin tanı veya nedensellik iddiası değil, kaynak sözlükteki ilişkilerin modeldeki temsilidir.')
h('9. Üç katmanlı GraphSAGE')
p('<b>Hastalık → Bulgu → Gözlem → Hasta</b> yolu üç bağlantı içerir. Üç GraphSAGE katmanı bu yol boyunca bilginin hasta temsiline ulaşmasını mümkün kılar. Her ilişki için ayrı SAGEConv kullanıldı; komşular ilişki içinde ortalamayla, ilişki çıktıları da ortalamayla birleştirildi.')
p('Hasta temsili doğrusal çıktı katmanıyla 49 hastalık skoruna dönüştürüldü. Bu çıktı katmanı ayrı bir MLP karşılaştırma modeli değildir. GraphSAGE temsilleri ve embedding tabloları birlikte öğrenildi.')
h('10. Doğru cevabı girişe sızdırmamak')
p('Gerçek tanı PATHOLOGY, yalnız ayrı <b>y etiketi</b> olarak kullanıldı. Hasta ile gerçek tanısı arasında cevap veren bir kenar kurulmadı. Her hasta grafında aynı 49 hastalık kavramı vardı; gerçek tanıya göre düğüm seçilmedi. DIFFERENTIAL_DIAGNOSIS model girdisine eklenmedi.')
p('Kontroller: hedef etiket değiştiğinde graf özellikleri/kenarları değişmedi; tek hastadan 49 sonlu skor üretildi; hastalık temsillerinden çıktıya gradyan ulaştı; toplu graf işleminde kimlikler korundu ve tekli/toplu tahminler tolerans içinde eşleşti. Bunlar bütün olası veri sızıntılarının dışlandığını veya grafın katkısının kanıtlandığını göstermez.','s')

page();h('11. Yapılan denemeler ve henüz yapılmayanlar')
table([['Deneme','Eğitim','Doğrulama','Yanlış ilk öneri'],['Küçük, sınıf dengeli','1.568','392','25'],['Büyük, rastgele örneklem','49.977','10.000','37']],[150,95,110,120])
p('Büyük denemede doğru ilk öneri 9.963/10.000 (%99,63); Top-3 %100 ve Macro-F1 0,9960. Beş tur eğitimin en düşük doğrulama kaybı 4. turda elde edildi ve o model seçildi. Farklı örneklem ve dağılımlar nedeniyle küçük/büyük deneme doğrudan kontrollü bir karşılaştırma değildir.')
p('<b>Test ayrımı:</b> İlk veri denetiminde test dosyasının yapısı ve kodları incelendi; iki model denemesinde test verisi eğitim, model seçimi veya performans ölçümü için kullanılmadı. “Test hiç açılmadı” demek doğru olmaz.')
p('<b>Henüz tamamlanmayanlar:</b> Tüm eğitim-doğrulama tekrar kontrolü, tam veri eğitimi, nihai test değerlendirmesi ve LLM ile açıklama üretimi. Büyük denemenin 37 hatasının 24’ü akut/kronik rinosinüzit karışıklığıdır; ayrıntılı temsil incelemesi sonraki adımdır.')
h('12. Öğretim üyesine kısa anlatım')
p('“Önce DDXPlus kodlarını resmi İngilizce sözlüklerle eşleştirip kayıt tutarlılığını denetledik. Özgün veri ayrımlarını koruduk. Yaş ve cevapları ölçekledik; bulgu, cevap ve hastalık kimliklerini öğrenilebilir vektörlerle temsil ettik. Hasta gözlemlerini hastalık-bulgu bilgisiyle birleştiren heterojen graflar oluşturduk. Gerçek tanıyı girdiden ayrı tutarak ilişki bazlı GraphSAGE eğittik. Seçilmiş altkümelerde tekrar kontrolü yaptık; mevcut sonuçlar nihai test değil, geliştirme doğrulamasıdır.”')
h('13. Kod ve kanıt dosyaları')
p('Aşağıdaki yollar ana projenin <b>notebooks</b> klasörüne göredir. Bu PDF ana projenin <b>reports</b> klasörüne kaydedilmiştir.','s')
table([['Dosya / klasör','İçerik'],['veri_denetimi/outputs/audit_summary.json','İlk veri denetimi; eski sözlük uyumsuzluğu da tarihsel olarak kayıtlı.'],['graphsage_pilot/train_pilot.py','Encoder.graph(): özellikler/kenarlar. KGGraphSAGE: embedding ve GraphSAGE.'],['graphsage_scale/prepare.py ve train.py','Örnek seçimi, tekrar dışlama, SQLite üzerinden ihtiyaç oldukça graf üretimi.'],['graphsage_scale/outputs/','config, overlap_policy, results, verification ve model dosyaları.'],['graphsage_scale/analysis/','Pilot hata kayıtları, sınıf dağılımları ve büyük denemenin hata özeti.']],[245,230])
p('Bu bir proje uygulama kaydıdır. Açıklamalar yerel kod, metadata, denetim ve eğitim çıktılarından hazırlanmıştır; yeni bir literatür taraması değildir. Veri kaynağı: resmi DDXPlus English, Figshare kayıt 22687585, sürüm 2.','s')

def footer(c,doc):
    c.setStrokeColor(colors.HexColor('#D4DDE6'));c.line(55,47,540,47)
    c.setFont('Arial',8);c.setFillColor(navy);c.drawString(55,33,'DDXPlus | Veri hazırlama ve sayısallaştırma | 22 Ekim 2026');c.drawRightString(540,33,str(doc.page))
SimpleDocTemplate(str(OUT),pagesize=A4,rightMargin=60,leftMargin=60,topMargin=48,bottomMargin=60,title='DDXPlus - Veri Hazırlama ve Sayısallaştırma',author='Bitirme Projesi').build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT)
