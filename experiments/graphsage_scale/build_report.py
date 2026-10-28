from pathlib import Path
import json,nbformat
BASE=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def main():
    r=read(BASE/'outputs/results.json');m=r['best_validation'];o=read(BASE/'outputs/overlap_policy.json')
    text=f'''# Daha büyük GraphSAGE denemesi

## Ne yaptık?

Önce küçük denemenin 25 yanlış ilk önerisini inceledik. Bunların 8'i kronik → akut rinosinüzit, 8'i kararsız → kararlı anjina karışıklığıydı. Ayrıntılar `analysis/PILOT_HATA_ANALIZI.md` ve 25 hastanın çözümlenmiş bulguları `analysis/pilot_error_records.json` içinde. Bunlar hata örüntüleridir; modelin neden hata yaptığının nedensel açıklaması değildir.

Resmi eğitim bölümünden 50.000, doğrulama bölümünden 10.000 kayıt sabit tohumlarla rastgele seçildi. Her hastalıktan eşit sayıda seçilmedi; örneklem özgün sıklıkları yaklaşık koruyor. Seçilmiş doğrulama girdileriyle aynı yaş, cinsiyet ve bulguları taşıyan {o['excluded_training_records']} eğitim kaydı bu deneyden çıkarıldı. Etkin eğitim sayısı {r['config']['train_n']:,}. Hiçbir kaynak kayıt taşınmadı veya değiştirilmedi. Bu kontrol yalnız seçilmiş altkümeleri kapsar.

Hasta kayıtları diskte SQLite içinde tutuluyor. Yükleyici bir hastayı okuyup grafını gerektiğinde oluşturuyor; bütün hasta grafları RAM'de biriktirilmiyor. Örnek indeksleri bellekte tutuluyor. Bu düzen büyütülebilir; tam veri seti çalışması henüz yapılmadı.

Model pilotla aynı 3 katmanlı, 64 boyutlu GraphSAGE mimarisi. Eski ağırlıklar kullanılmadan sıfırdan eğitildi. Batch 16, AdamW, öğrenme oranı 0,001. En fazla 5 epoch, arka arkaya 2 epoch doğrulama kaybı iyileşmezse durma kuralı eğitimden önce belirlendi. Seçim ölçütü en düşük doğrulama çapraz entropi kaybı. Test verisi kullanılmadı. MLP veya başka karşılaştırma modeli eğitilmedi.

## Sonuçlar

- Seçilen epoch: {r['best_epoch']}.
- Top-1: %{100*m['top1']:.2f}.
- Top-3: %{100*m['top3']:.2f}.
- Top-5: %{100*m['top5']:.2f}.
- Macro-F1: {m['macro_f1']:.4f}.
- Doğrulama kaybı: {m['loss']:.4f}.
- Eğitim döngüsü, doğrulamalar ve son tahmin dışa aktarımı: {r['seconds']/60:.2f} dakika.
- İşlem için örneklenmiş en yüksek RAM: {r['peak_sampled_process_ram_mib']:.1f} MiB.
- PyTorch en yüksek tahsisli GPU belleği: {r['peak_torch_allocated_vram_mib']:.1f} MiB.
- PyTorch en yüksek ayrılmış GPU belleği: {r['peak_torch_reserved_vram_mib']:.1f} MiB.

RAM ölçümü 0,2 saniye aralıklarla bu Python işleminden alındı; bilgisayarın toplam RAM kullanımı değildir. GPU sayıları tüm ekran kartı kullanımını veya CUDA bağlamını içermez. Süre kurulum ve veri hazırlığını içermez. Bunlar tam veri seti için kesin süre/bellek tahmini değildir.

## Nasıl yorumlayalım?

Bu sonuçlar 10.000 kayıtlık geliştirme doğrulamasına aittir. Model bu doğrulama ile seçildi; bağımsız nihai test sonucu değildir. Pilotun 392 dengeli kaydıyla örneklem ve dağılım farklı olduğu için iki yüzdeyi doğrudan karşılaştırıp yalnızca veri büyüklüğüne bağlayamayız. Bilgi grafının katkısını tek başına bu deney kanıtlamaz.

Seçilmiş doğrulamada sınıf başına 2–655 kayıt var; eğitimde etkin sınıf sayıları 21–3.199 arasında. Dolayısıyla 10.000 toplam kayıt, her hastalık için bol örnek anlamına gelmiyor. Seçilmiş özgün eğitim altkümesinde 81, doğrulamada 3 ek kayıt aynı girdi imzasını paylaşıyor. Bölüm içindeki bu tekrarlar korundu; 10.000 kaydın tamamının benzersiz hasta girdileri olduğu iddia edilmiyor. Dağılımlar ve tekrar sayıları analysis klasöründe kayıtlı.

Sınıf bazında başarı ve en sık karışan tanılar `analysis/SINIF_SONUCLARI.md`, `scale_per_class.json` ve `scale_confusions.json` içinde. Özellikle az kayıtlı sınıfların ölçümleri daha belirsizdir. Resmi hastalık-bulgu sözlüğü sabit önbilgi olarak kullanılmıştır.

Seçilen modelin 37 yanlış ilk önerisinin 24'ü akut rinosinüzit → kronik rinosinüzit, 8'i akut larenjit → viral farenjit, 3'ü kararsız → kararlı anjina, 1'i epiglottit → akut larenjit ve 1'i kronik → akut rinosinüzit yönündedir. Akut rinosinüzit kayıtlarında ilk öneri başarısı 128/152 (%84,21); genel %99,63 oranı bu sınıfı tek başına anlatmaz. Bir sonraki hata incelemesinde öncelik bu gruptur.

## Donanım kararı ve sıradaki adım

Bu ara ölçekli deney yerel RTX 4060 üzerinde tamamlandı. Bu çalışma için ücretli bulut donanımına ihtiyaç çıkmadı; şu aşamada Colab satın almak gerekmiyor. Tam eğitimdeki süreyi ayrıca ölçeceğiz. Her epoch için veri yükleme ve eğitim işlem süreleri `history.json` içinde; bunlar ayrıntılı profiler ölçümü değil, yaklaşık duvar saati ölçümleridir.

Sonraki adım sınıf hatalarını inceleyip aynı veri yükleme düzeniyle kapsamı büyütmek ve eğitim durdurma/model seçme protokolünü korumak. LLM açıklama aşaması henüz yapılmadı.

## Dosyaları kullanma

`04_graphsage_buyuk_deneme.ipynb` kayıtlı sonuçları okur; yeniden eğitim başlatmaz. Şu an tekrar çalıştırman gerekmiyor. `train.py` GraphSAGE tanımı için yanındaki `../graphsage_pilot/train_pilot.py` dosyasını kullanır; iki klasör birlikte tutulmalı. `prepare.py` mevcut veri tabanını, `train.py` tamamlanmış sonucu ezmez. Yeniden deney için ayrı klasör/çıktı konumu kullanın.
'''
    (BASE/'SONUCLAR.md').write_text(text,encoding='utf-8')
    md=nbformat.v4.new_markdown_cell;code=nbformat.v4.new_code_cell
    n=nbformat.v4.new_notebook(cells=[md('# 04 — Daha büyük GraphSAGE denemesi\nBu notebook kayıtlı sonuçları gösterir. Yeniden eğitim başlatmaz. Test kullanılmadı.'),code("from pathlib import Path\nimport json, pandas as pd\nBASE=Path.cwd()\nif not (BASE/'outputs/results.json').exists(): BASE=BASE/'graphsage_scale'\ndef read(p): return json.loads(p.read_text(encoding='utf-8-sig'))\nr=read(BASE/'outputs/results.json')\ndisplay(pd.DataFrame([r['config']]).T)"),md('## Veri tekrarları\nAynı yaş, cinsiyet ve bulgu listesine sahip eğitim kayıtları seçilmiş doğrulama ile çakışıyorsa eğitimden çıkarıldı. Kaynak bölümler değiştirilmedi.'),code("print(read(BASE/'outputs/overlap_policy.json'))\nprint(read(BASE/'outputs/verification.json'))"),md('## Eğitim turları ve seçilen model\nHer epoch bütün etkin eğitim kayıtlarının bir geçişidir. En düşük doğrulama kaybı model seçimini belirler.'),code("display(pd.DataFrame(r['history']))\nprint('Seçilen epoch:',r['best_epoch'])\nprint('Doğrulama:',r['best_validation'])\nprint('Süre (dakika):',r['seconds']/60)\nprint('İşlem RAM (MiB):',r['peak_sampled_process_ram_mib'])\nprint('PyTorch tahsisli VRAM (MiB):',r['peak_torch_allocated_vram_mib'])"),md('## Hastalık bazında sonuçlar\nRecall, ilgili hastalığa sahip kayıtların kaçında ilk önerinin doğru olduğudur. F1 hem kaçırılan hem yanlış atanan hastalıkları dikkate alır.'),code("table=pd.DataFrame(read(BASE/'analysis/scale_per_class.json'))\ndisplay(table.sort_values('f1'))\ndisplay(pd.DataFrame(read(BASE/'analysis/scale_confusions.json')).head(15))"),md('Bu sonuçlar geliştirme doğrulamasıdır; nihai test veya klinik başarı değildir. Pilotla dağılım farklı olduğundan kontrollü bir başarı karşılaştırması değildir.')])
    n.metadata={'kernelspec':{'display_name':'Python 3 (ipykernel)','language':'python','name':'python3'}}
    nbformat.write(n,BASE/'04_graphsage_buyuk_deneme.ipynb')
if __name__=='__main__':main()
