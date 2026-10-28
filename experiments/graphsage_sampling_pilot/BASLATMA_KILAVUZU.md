# Dengeli örnekleme pilotu

Tam veri eğitimine geçmeden önce GraphSAGE'in zor akut örneklerden daha iyi öğrenip öğrenemediğini karşılaştırıyoruz. Bu klasördeki `baslat.cmd` dosyasına çift tıklayın.

## İki koşu otomatik çalışır

1. `uniform`: eşit örnekleme olasılığıyla orijinal GraphSAGE.
2. `balanced`: aynı GraphSAGE ve ayarlar, zor akutlar yaklaşık 5,77 kat daha yüksek örnekleme olasılığıyla.

Her koşu 3 epoch, 39.249 eğitim örneklemesi/epoch ve 9.887 iç holdout kaydı kullanır. Toplam 6 epoch görmeniz normaldir. İkisi de sıfırdan seed=42 ile başlar, batch=16, hidden=64, 3 katman, lr=0.001, AdamW ve ağırlıksız cross entropy kullanır. Replacement ile örnekleme yapıldığı için aynı kayıt bir epoch'ta birden fazla kez seçilebilir; tüm farklı kayıtların her epoch görülmesi garanti değildir. Her iki koşulda da aynı örnekleme mekanizması kullanılır.

Veriler yalnız asıl train bölümünden alınmıştır. İç ayırım tam girdi imzasına göre yapılmıştır; fit ile holdout arasında aynı girdi yoktur. Ayırt edici tokenlar ve katsayı yalnız fit verisinden hesaplanır. Asıl validate/test dosyaları okunmaz. İki yeni model, iç holdout verisiyle ağırlık güncellemesi yapmaz. Bu küçük deneyin sınıf dağılımı farklı olduğu için genel doğruluğu önceki tam eğitimlerin %99,6 oranlarıyla karşılaştırmayın.

Bu bir tanısal pilot; eski üç modelin hiçbirinin yerine geçmez. Amaç dengeli örnekleme akut başarısını artırırken kronik ve diğer sınıfları koruyabiliyor mu sorusunu sınamaktır. Sonuca bakmadan yeni bir tam eğitim başlatılmayacak.

## Çıktılar

- `outputs/uniform` ve `outputs/balanced`: ayrı eğitimler.
- `outputs/comparison.json`: her iki koşunun aynı iç holdout üzerindeki sonuçları.
- `data/manifest.json`: sayıların, örnekleme katsayısının ve ayrımın kaydı.
- `smoke_outputs`: 64/64 kayıtla teknik kontrol; gerçek pilot performansı değildir.

Kesinti sonrası aynı dosyayı tekrar açınca en son biten epoch'tan devam eder; kesilen epoch baştan çalışır. Checkpoint her epoch sonunda alınır. Aynı anda iki başlatıcı açmayın. Kod veya veri kimliği değişirse mevcut çıktılara devam etmeyi reddeder. Tamamlanmış koşu tekrar eğitilmez.

Yeni pilot henüz başlatılmadı. Üç mevcut model korunuyor. Kod: `pilot.py`.
