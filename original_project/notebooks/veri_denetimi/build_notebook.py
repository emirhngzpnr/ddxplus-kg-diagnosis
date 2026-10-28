"""Denetim çıktılarından açıklamalı notebook ve hasta gözlem şeması üretir."""
from pathlib import Path
import csv
import html
import json
import nbformat

ROOT = Path(__file__).resolve().parent
summary = json.loads((ROOT / "outputs/audit_summary.json").read_text(encoding="utf-8"))
with (ROOT / "outputs/first_patient_decoded.csv").open(encoding="utf-8-sig") as f:
    decoded = list(csv.DictReader(f))

# Bu görünüm tam KG'nin yalnız hasta-gözlem bölümüdür.
groups = [[r for r in decoded if r["is_antecedent"] == x] for x in ["True", "False"]]
height = max(len(g) for g in groups) * 86 + 160
cy = height / 2
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="{height}" viewBox="0 0 1500 {height}">',
       '<rect width="100%" height="100%" fill="#f8fafc"/>',
       '<style>text{font-family:Segoe UI,Arial,sans-serif;fill:#172b4d}</style>',
       '<text x="40" y="38" font-size="24" font-weight="bold">İlk hastanın kayıtlı gözlemleri</text>',
       '<text x="40" y="65" font-size="14">Tam bilgi grafının hasta–gözlem görünümü. Gri kutular varsayılan değerlerdir; pozitif bulgu sayılmaz.</text>']
for side, group in enumerate(groups):
    x = 35 if side == 0 else 950
    svg.append(f'<text x="{x}" y="102" font-size="18" font-weight="bold">{"Öykü / bağlam" if side == 0 else "Semptom / ayrıntı"}</text>')
    for i, r in enumerate(group):
        y = 120 + i * 86
        endpoint = x + 515 if side == 0 else x
        svg.append(f'<path d="M750,{cy} L{endpoint},{y+34}" stroke="#b8c6da" fill="none"/>')
        default = r["is_default"] == "True"
        fill = "#e5e7eb" if default else ("#dbeafe" if side == 0 else "#dcfce7")
        title = html.escape(r["question_en"] + " → " + r["answer_en"])
        question = html.escape(r["question_en"][:66] + ("…" if len(r["question_en"]) > 66 else ""))
        answer = html.escape(r["answer_en"][:62])
        svg.extend([f'<g><title>{title}</title><rect x="{x}" y="{y}" width="515" height="70" rx="9" fill="{fill}" stroke="#94a3b8"/>',
                    f'<text x="{x+12}" y="{y+19}" font-size="13" font-weight="bold">{html.escape(r["token"])}{" · DEFAULT" if default else ""}</text>',
                    f'<text x="{x+12}" y="{y+39}" font-size="13">{question}</text>',
                    f'<text x="{x+12}" y="{y+58}" font-size="13">{answer}</text></g>'])
svg.extend([f'<rect x="610" y="{cy-45}" width="280" height="90" rx="15" fill="#183153"/>',
            f'<text x="750" y="{cy-10}" text-anchor="middle" style="fill:white" font-size="22">Hasta train:0</text>',
            f'<text x="750" y="{cy+20}" text-anchor="middle" style="fill:white" font-size="18">18 yaş · SEX=M</text>',
            '</svg>'])
(ROOT / "outputs/first_patient_observations.svg").write_text("\n".join(svg), encoding="utf-8")

nb = nbformat.v4.new_notebook()
md = nbformat.v4.new_markdown_cell
code = nbformat.v4.new_code_cell
nb.cells = [
    md("""# 02 — DDXPlus veri doğrulama ve ilk hasta grafı

Bu notebook, önceki `01_data_exploration.ipynb` çalışmasının devamıdır.
**Bu aşamada model eğitilmiyor.** Amaç, verinin ne ifade ettiğini doğru çözmek ve GraphSAGE öncesinde güvenilir bir graf şeması elde etmek.

Hedefimiz yalnız bilgi grafı tabanlı GraphSAGE'dir; MLP veya alternatif model eğitimi kapsamda değildir.

## 1. Önceki çalışmanda doğru olanlar

- ZIP'i çıkarmadan okumak, başlangıçta küçük örnek kullanmak.
- `ast.literal_eval` ile listeyi güvenli çözmek.
- `_@_` üzerinden bulgu ile değer kodunu ayırmak.
- `is_antecedent`, `data_type`, `value_meaning` alanlarını kullanmak.

Geliştirdiğimiz noktalar: bilinmeyen kodu sessizce geçmeme, izin verilen değerleri denetleme, varsayılan değeri pozitif bulgudan ayırma, sözlük sürümünü doğrulama ve hedef etiketini graf girdisinden ayırma.
"""),
    code("""from pathlib import Path
import sys, json, ast
import pandas as pd
from IPython.display import display, SVG

BASE = Path.cwd()
if not (BASE / "ddxplus_audit.py").exists():
    BASE = BASE / "veri_denetimi"
assert (BASE / "ddxplus_audit.py").exists(), "Notebook'un bulunduğu klasörden çalıştırın."
sys.path.insert(0, str(BASE))
from ddxplus_audit import read_json, patients, decode_token, make_graph, digest

RAW = Path(r"C:\\Users\\EMİRHAN\\Documents\\ddxplus-kg-diagnosis\\data\\raw")
REF = BASE / "reference"
OUT = BASE / "outputs"
evidences = read_json(REF / "release_evidences.english.json")
conditions = read_json(REF / "release_conditions.english.v2.json")
summary = read_json(OUT / "audit_summary.json")
print("Ham veri:", RAW)
print("Bulgu:", len(evidences), "| Hastalık:", len(conditions))
"""),
    md("""## 2. Dosyalar doğru sürüm mü?

Üç hasta ZIP'inin MD5 değeri resmi İngilizce Figshare dosyalarıyla eşleşti.
Yerel evidence JSON'u, bayt biçimi farklı olsa da JSON içeriği bakımından resmi dosyayla aynı.
Eski hastalık sözlüğünde eski semantik kodlar var; resmi İngilizce v2 sözlüğünün tüm ilişki uçları `E_...` kodlarına çözümleniyor.

Aşağıdaki tarihsel denetim tablosu düzeltme **öncesindeki** yerel dosyaları gösterir. Güncel dosya kontrolü ayrıca yapılır.
Kaynak: https://figshare.com/articles/dataset/DDXPlus_Dataset_English_/22687585/2
"""),
    code("""display(pd.DataFrame(summary["file_checks"]).T)
print("Güncel yerel hastalık sözlüğü resmi v2 ile aynı mı?",
      read_json(RAW / "release_conditions.json") == conditions)
print("Güncel evidence içeriği resmi sürümle aynı mı?",
      read_json(RAW / "release_evidences.json") == evidences)
"""),
    md("""## 3. Denetimin kapsamı

Tüm hasta kayıtlarında şema, yaş/cinsiyet, temel tanı etiketi, bulgu kodları/değerleri, başlangıç bulgusu ve kayıt içi tekrarlı tokenlar kontrol edildi.
Ayırıcı tanı dağılımları yalnız her bölümün ilk 20 kaydında kontrol edildi.
Bölümler arası aynı hasta girdisi taraması ve klinik doğruluk değerlendirmesi henüz yapılmadı.
"""),
    code("""display(pd.DataFrame(summary["splits"]).T)
counts = pd.read_csv(OUT / "class_counts.csv")
display(counts.sort_values("train", ascending=False))
print("Örnek ayırıcı tanı denetimi hataları:", summary["sample_differential_errors"])
"""),
    md("""## 4. Metadata içinde kalan istisnalar

`code_question` bir grup/üst bulgu referansıdır. Beş referans sözlükte bulunmuyor; bu uçlara hayali düğüm eklemiyoruz.
`E_16` bulgusu evidence sözlüğünde antecedent, iki hastalığın ilişkilerinde symptom olarak geçiyor.
Gözlem türünde evidence sözlüğünü kullanıyoruz; hastalık ilişkisinin kaynak alanını değiştirmeden saklıyoruz.
Bu fark model öncesi ilişki kodlama kararında görünür kalmalı.
"""),
    code("""display(pd.DataFrame(summary["official_missing_group_references"]))
display(pd.DataFrame(summary["official_type_conflicts"]))
"""),
    md("""## 5. İlk hastayı çözelim

Hedef alanlarını ayrı tutuyoruz. Yaş ve cinsiyet hasta özellikleri; `EVIDENCES` gözlemler; `INITIAL_EVIDENCE` başlangıç bulgusu.
`PATHOLOGY` ve `DIFFERENTIAL_DIAGNOSIS` model girdisi değildir.
"""),
    code("""patient = next(patients(RAW, "train"))
patient_input = {k: patient[k] for k in ["AGE", "SEX", "EVIDENCES", "INITIAL_EVIDENCE"]}
tokens = ast.literal_eval(patient_input["EVIDENCES"])
decoded = [decode_token(t, evidences) for t in tokens]
table = pd.DataFrame(decoded)
print("Yaş:", patient_input["AGE"], "Cinsiyet:", patient_input["SEX"])
print("Token sayısı:", len(tokens), "Benzersiz soru:", table.evidence_code.nunique())
display(table)
"""),
    md("""## 6. Varsayılan değer neden önemli?

İkili `E_91` tokenı ateş sorusuna pozitif cevap taşır. `E_56_@_4` ağrı şiddetinin 4 olduğunu kodlar.
Ancak `E_57_@_V_123` ve `E_204_@_V_10` bu kayıtta varsayılan değerlerdir.
Bunlardan “ağrı yayılıyor” veya “yurt dışına seyahat etmiş” şeklinde pozitif iddia üretmeyiz.
Eksik kaydı da otomatik olarak açık bir “hayır” cevabına çevirmiyoruz.

`C` türü her zaman anlamsız bir kategori değildir: bazı alanlarda sayısal/ordinal cevap vardır.
"""),
    code("""print("Öykü / bağlam:")
display(table[table.is_antecedent][["token", "question_en", "answer_en", "is_default"]])
print("Semptom / ayrıntı:")
display(table[~table.is_antecedent][["token", "question_en", "answer_en", "is_default"]])
print("Pozitif bulgu gibi yorumlanmaması gereken varsayılanlar:")
display(table[table.is_default][["token", "question_en", "answer_en"]])
"""),
    md("""## 7. İlk bilgi grafı prototipi

Şema: hasta → kayıtlı gözlem → bulgu kavramı; hastalık → ilişkili bulgu; ayrıntı bulgusu → üst bulgu.
Tüm 49 hastalık kavramı her hasta için aynı statik bilgi katmanında yer alır.
Gerçek tanıya bakarak hastalık düğümü veya kenarı seçmiyoruz.

Bu bir JSON graf prototipidir, henüz GraphSAGE tensörü değildir. Düğüm özelliklerinin sayısal kodlanması, varsayılan durumun temsili, mesaj yönleri ve ilişki türlerinin SAGE katmanlarına aktarılması bir sonraki adımdır.
"""),
    code("""graph = make_graph(patient_input, decoded, evidences, conditions)
print("Düğüm:", len(graph["nodes"]), "Kenar:", len(graph["edges"]))
print("Graf türleri:", summary["graph"])
assert not any(edge["source"].startswith("patient:") and
               edge["target"].startswith("disease:") for edge in graph["edges"])
display(SVG(filename=str(OUT / "first_patient_observations.svg")))
"""),
    md("""Şema yalnız hasta–gözlem bölümünü gösterir. Tam graf `outputs/first_patient_graph.json` dosyasındadır.

## 8. Yeniden çalıştırma

Yukarıdaki hücreler kayıtlı tam denetim raporunu okur ve ilk hasta grafını yeniden kurar.
Tam denetimi yeniden yapmak için aşağıdaki hücrede `RUN_FULL_AUDIT = True` yapın.
İlk denetim raporunu korumak için yeni çıktılar ayrı klasöre yazılır.
"""),
    code("""RUN_FULL_AUDIT = False
if RUN_FULL_AUDIT:
    from ddxplus_audit import run
    fresh_summary = run(RAW, REF, BASE / "outputs_rerun")
    print("Yeni denetim tamamlandı.")
else:
    print("Tam tarama bu çalıştırmada tekrarlanmadı; kayıtlı rapor görüntülendi.")
"""),
    md("""## 9. Sonraki teknik adım

1. Sabit sınıf/kavram sözlüklerini oluşturmak.
2. Yaş, cinsiyet, bulgu kimliği, değer ve default durumunu sayısal özelliklere çevirmek.
3. İlişki türlerini koruyan GraphSAGE tasarımını belirlemek.
4. Küçük bir **eğitim** altkümesinde ileri/geri geçişi doğrulamak.
5. Doğrulama ile ayar seçmek; test kümesini bu seçimde kullanmamak.

Literatür okumada öncelik DDXPlus veri bölümüdür. Sonra GraphSAGE'nin komşuluk toplama mekanizması okunabilir.
""")
]
nb.metadata = {"kernelspec": {"display_name": "Python 3 (ipykernel)", "language": "python", "name": "python3"},
               "language_info": {"name": "python", "version": "3"}}
nbformat.write(nb, ROOT / "02_veri_dogrulama_ve_ilk_graf.ipynb")
print("Notebook ve SVG oluşturuldu.")
