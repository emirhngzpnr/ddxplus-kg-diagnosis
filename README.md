# DDXPlus — Bilgi Grafı Tabanlı GraphSAGE Tanı Önerisi

Bilgisayar mühendisliği bitirme projesi. Sentetik hasta semptomları ve öyküsünden 49 hastalığı sıralar.

## Danışman raporları ve Aralık 2026 güncellemesi

[Proje raporu PDF](docs/danisman/DDXPlus_Nihai_Proje_Raporu.pdf) · [Word](docs/danisman/DDXPlus_Nihai_Proje_Raporu.docx) · [Etkileşimli rapor ve altı graf](docs/danisman/DDXPlus_Nihai_Proje_Raporu.html) · [Graf ve etiket sunumu](docs/danisman/DDXPlus_Graf_Etiket_Tasarimi.pptx) · [Diğer belgeler](docs/danisman)

**Kasım raporundan sonraki çalışma** → [Aralık XAI sonuçları ve çalıştırma adımları](xai_analiz/README.md). 4.583 doğrulama hastasında 78.569 soru çıkarma deneyi tamamlandı. Tahmine duyarlılık analizi yapıldı. Bağımsız test ve LLM açıklamaları bekliyor.

HTML dosyalarını indirip tarayıcıda açın. Raporları incelemek için kurulum gerekmez.

## Buradan başlayın

1. [Deney günlüğü ve karşılaştırmalar](docs/DENEY_GUNLUGU.md): ne yaptık, neden yaptık, neyi seçtik?
2. [Kurulum ve örnek tahmin](docs/KURULUM.md): başka bilgisayarda model nasıl çalıştırılır?
3. [Model tasarımı](experiments/graphsage_residual/MODEL_TEKNIK_NOTU.md): graf, özellikler, katmanlar, eğitim ayarları.
4. [Overfitting denetimi](experiments/overfitting_audit/RAPOR.md) ve [sınıf metrikleri](experiments/overfitting_audit/SINIF_METRIKLERI.md).

## Güncel seçilen model

Üçüncü büyük eğitim: 3 katmanlı, 64 boyutlu residual GraphSAGE; 331.185 parametre. Minimum doğrulama kaybıyla epoch 4 seçildi. Eğitim 1.020.077, doğrulama 132.448 kayıt. Top-1 %99,6814 (422 yanlış), Top-3 132.447/132.448, akut rinosinüzit recall %82,48. Bunlar geliştirme doğrulaması sonuçlarıdır; bağımsız test veya klinik başarı değildir.

## Dosya haritası

- runtime/: taşınabilir seçilen model ve CPU tahmin komutu.
- metadata/: modelin kullandığı DDXPlus sözlükleri, sınıf sırası ve hash manifesti.
- examples/: sentetik eğitim kaydından örnek girdi.
- docs/: kurulum, ilerleme ve ortak çalışma rehberi.
- experiments/: deney/rapor arşivi ve sayısal kanıtlar.
- original_project/: ilk proje kodlarının arşiv kopyası.
- artifacts/: yerel ağırlık dosyası; Git dışında.

Eski eğitim betikleri henüz tümüyle taşınabilir değildir. Bu sürüm kod/sonuç incelemesi ve seçilmiş modelle tahmin için hazırlanmıştır. LLM açıklama aşaması tamamlanmamıştır. Veri seti ve sanal ortam repoda bulunmaz. Metadata kaynağı: [DDXPlus](https://github.com/mila-iqia/ddxplus).
