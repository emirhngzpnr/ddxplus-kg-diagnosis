# Tam GraphSAGE eğitimini başlatma

Hazırlık tarihi: 22 Ekim 2026. Tam eğitim henüz başlatılmadı. 1.020.077 eğitim ve 132.448 doğrulama kaydı diskte hazır. Test arşivi bu hazırlıkta okunmadı; başlatma kodu yalnız train/validate kullanır.

## En kolay yol

Bu klasördeki **baslat.cmd** dosyasına çift tıkla. Projenin `.venv` Python ortamını kullanır; Jupyter açman veya paket kurman gerekmez. Pencere eğitim boyunca açık kalmalı. Sonuçları izlemek için sohbeti açık tutman gerekmez.

Alternatif olarak Windows Komut İstemi'nde (CMD):

```bat
cd /d "C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks\graphsage_full"
"..\..\.venv\Scripts\python.exe" -u train_full.py
```

PowerShell kullanıyorsan:

```powershell
Set-Location 'C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks\graphsage_full'
& '..\..\.venv\Scripts\python.exe' -u train_full.py
```

## Ne çalışacak?

- Mevcut 3 katmanlı, 64 boyutlu, ilişki bazlı GraphSAGE sıfırdan eğitilir. Önceki küçük model ağırlıkları yüklenmez.
- Batch 16, AdamW, öğrenme oranı 0,001, weight decay 0,0001, dropout 0,1.
- En fazla 5 epoch. Ardışık 2 epoch doğrulama kaybı iyileşmezse erken durur.
- En düşük doğrulama kaybındaki model saklanır. Test değerlendirmesi yoktur.
- Tam doğrulama bölümünün girdileriyle eşleşen 5.525 eğitim kaydı hazırlık sırasında dışlandı. Kaynak arşivler değişmedi.
- Hasta grafları gerektiğinde oluşturulur; bir milyon graf aynı anda RAM'e yüklenmez.
- CUDA bulunamazsa tam eğitim CPU'da yanlışlıkla başlamaz; hata vererek durur.

## Ekranda ne göreceksin?

İlk olarak ekran kartının adı görünür. Veri dosyasının bütünlüğü kontrol edilir. Ardından yaklaşık her 8.000 kayıtta epoch, işlenen kayıt sayısı ve süre yazılır. Epoch sonunda `validating 132,448 records...` mesajı gelir. Bu bölümde bir süre yeni mesaj olmaması tek başına hata değildir. Sonrasında doğrulama kaybı, Top-1/3/5 ve Macro-F1 yazılır.

Bu bir milyon kayıtlık çalışmadır; önceki 15 dakikalık ara denemeden belirgin biçimde uzun sürebilir. Kesin süre henüz ölçülmedi; saatler sürebilir. Bilgisayarı prize bağla, eğitim sırasında uykuya geçmesini engelle. Kapak kapanınca uyuyorsa kapağı açık tut. Eğitim için Colab satın almak bu aşamada gerekli değil.

## Durdurma ve devam

Her 500 eğitim grubunda (genellikle 8.000 kayıt) ve epoch sonunda atomik checkpoint yazılır. Model, optimizer, rastgele sayı üreticisinin durumu, epoch ve işlenen kayıt konumu saklanır. Kaydetme sırasında eski sağlam dosya yenisi hazır olana kadar korunur.

Terminalde **Ctrl+C** ile durdurabilirsin. Aynı dosyayı/komutu yeniden çalıştırınca son tamamlanmış checkpoint'ten devam eder. Son kayıt noktasından sonraki işlemler tekrar yapılır; durdurduğun tam saniyeden devam garantisi yoktur. Doğrulama yarıda kalırsa o epoch'un doğrulaması yeniden yapılır.

Aynı anda iki eğitim başlatma. Dosya kilidi ikinci süreci engeller. Kodları, veri dosyalarını veya ayarları koşu sırasında değiştirme; kimlik kontrolü böyle bir değişiklikte devam etmeyi durdurur. Eğitim tamamlandıysa komutu tekrar çalıştırmak sonuçları silip yeni eğitim başlatmaz.

## Sonuçları nerede bulacağım?

Bu klasörün `outputs` alt klasöründe:

| Dosya | İçerik |
|---|---|
| progress.json | Son yazılan ilerleme; `completed` tamamlandığını gösterir. |
| last_checkpoint.pt | Kesinti sonrası devam için son kayıt. |
| best_model.pt | Doğrulama kaybına göre seçilmiş model. |
| history.json | Tamamlanan epoch'ların ölçümleri. |
| best_validation.json | Seçilmiş modelin ölçümleri ve karışıklık matrisi. |
| results.json | Eğitim tamamlandığında oluşan sonuç özeti. |
| identity.json | Ayarlar, veri ve kod kimlikleri. |

Eğitim bitince `results.json` oluştuğunu kontrol et ve sohbetten haber ver. Hata olursa terminaldeki hata metnini paylaş; sonuç dosyalarını silme.

## Başlatma mekanizması nasıl doğrulandı?

Sadece 32 eğitim ve 16 doğrulama kaydıyla CPU üzerinde teknik kontrol yapıldı. Kesintisiz ve kesilip devam ettirilen iki turluk işlemin ağırlıkları ve ölçümleri birebir eşleşti. Tamamlanmış koşunun yanlışlıkla yeniden başlamaması da doğrulandı. Bu kontrol tam eğitim sonucu değildir. CUDA'da bazı işlemler nedeniyle bit düzeyinde aynı sonuç garantisi yoktur. Kontrol raporu `launch_check_result.json` içindedir.

Hazır veri tabanı yaklaşık 427 MiB; modeller ve ara dosyalar için ek boş alan gerekir. `prepare_full.py` veri hazırlığını, `train_full.py` eğitimi yönetir. Veri hazırlığı da işlem kesilirse son kaydedilen bloktan devam edebilir. Tam modelin eğitimini sen başlatacaksın.
