# Deneylerin sırası ve kararlar

Bu belge geçmiş koşuları açıklar. Sonuçlar bağımsız test değil geliştirme sonuçlarıdır.

1. Veri inceleme: İngilizce metadata, E/V kodları, sayısal cevaplar ve kaynak ayrımları incelendi.
2. Küçük pilot: 1.568 eğitim / 392 doğrulama; 25 yanlış. Kod ve rapor: [pilot](../experiments/graphsage_pilot/).
3. Ölçek denemesi: 49.977 eğitim / 10.000 doğrulama; 37 yanlış. [Ölçek raporu](../experiments/graphsage_scale/SONUCLAR.md).
4. Tam veri denetimi: doğrulamayla birebir aynı girdiye sahip 5.525 eğitim kaydı dışlandı; 1.020.077 eğitim kaydı kaldı. [Denetim](../experiments/graphsage_audit/SONUCLAR.md).
5. Tam standart, ağırlıklı ve residual modeller eğitildi. Üçü aynı 132.448 doğrulama kaydında karşılaştırıldı:

| Model | Seçilen epoch | Doğrulama | Yanlış | Top-1 | Macro F1 |
|---|---:|---:|---:|---:|---:|
| Tam standart GraphSAGE | 1 | 132448 | 454 | %99.6572 | 0.995508 |
| Ağırlıklı eğitim | 1 | 132448 | 426 | %99.6784 | 0.995397 |
| Residual — seçilen | 4 | 132448 | 422 | %99.6814 | 0.996230 |

6. Ana model olarak üçüncü büyük modelin 4. epoch'u korundu. Ağırlıklı eğitim ve sonraki readout yöntemleri bu modelin içinde değildir.
7. Akut/kronik hataları hasta düzeyinde incelendi. [İnceleme](../experiments/residual_review/SONUCLAR.md), [eğitim altgrubu](../experiments/training_diagnosis/SONUCLAR.md).
8. Örnekleme denemesi akut recall'u artırırken kronik başarıyı bozdu; ana modele alınmadı. [Rapor](../experiments/graphsage_sampling_pilot/outputs/SONUCLAR.md).
9. Readout deneyleri ve üç başlangıçla tekrar: küçük iç dev bölümlerinde yapıldı, tam doğrulamayla doğrudan kıyaslanamaz. Ortalama akut recall kazanımı yaklaşık 0,46 yüzde puan; +2 puan hedefi sağlanmadı. [Tekrar raporu](../experiments/graphsage_readout_lab/outputs/TEKRAR_SONUCLARI.md).
10. Overfitting denetimi: sabit modelle 10.000 eğitim ve 10.000 doğrulama örneğinde ayrı ayrı %99,66. Birebir train/validate girdi örtüşmesi sıfır. Bu, overfitting kesin yok demek değildir. [Rapor](../experiments/overfitting_audit/RAPOR.md), [49 sınıf](../experiments/overfitting_audit/SINIF_METRIKLERI.md).

## Okurken dikkat

Arşiv belgeleri yazıldıkları günün durumunu anlatır; “eğitim henüz başlamadı” gibi eski ifadeler güncel durum değildir. Bazı config alanları hazırlık döneminden kalmıştır; koşunun tamamlanmasını results/history ve çıktılarıyla değerlendirin. Yerel mutlak dosya bağlantıları arkadaşın bilgisayarında çalışmayabilir; repodaki aynı klasör/dosyayı açın.

## Açık işler

- Akut rinosinüzitte %82,48 recall sınırlılığını raporlamak.
- Kayıt dışı bulgu uydurmayan LLM açıklama aşamasını geliştirmek.
- Eğitim/veri hazırlama betiklerini taşınabilir hâle getirmek ve veri edinme talimatlarını tamamlamak.
- Model/kararlar sabitlendikten sonra hocanın test talimatına uygun bağımsız değerlendirme planlamak. Test bu paylaşımda açılmadı.
