# Arkadaş için kurulum ve ilk çalıştırma

Python 3.11 kullanın. Referans eğitim ortamı Python 3.11.8, PyTorch 2.7.1+cu128, PyG 2.6.1 idi. Aşağıdaki CPU kurulumu tahmin içindir; eğitim GPU ortamını birebir yeniden üretme iddiası yoktur.

```powershell
git clone https://github.com/emirhngzpnr/ddxplus-kg-diagnosis.git
cd ddxplus-kg-diagnosis
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Linux/macOS: venv oluşturmak için python3.11, Python yolu olarak .venv/bin/python kullanın. Paket kurulumunun yeni bilgisayarda ayrıca doğrulanması gerekir.

## Model dosyası

Emirhan'dan `residual_epoch4.pt` dosyasını alın; repoda `artifacts/` klasörü oluşturup içine koyun. Dosya Git'e dahil değildir. Emirhan'ın paylaşım klasöründe hazır bir kopya bulunmaktadır. İstenirse private GitHub Release eki olarak ayrıca paylaşılabilir; bu hazırlık sırasında yüklenmedi.

SHA256: `99b62ef9d0b08596c1906727728d2bc5c769ab35028376341546c4138cf5f187`

```powershell
Get-FileHash artifacts/residual_epoch4.pt -Algorithm SHA256
.\.venv\Scripts\python.exe -m runtime.predict --input examples/patient.json
```

Tahmin CPU üzerinde çalışır; büyük veri setini indirmek veya yeniden eğitmek gerekmez. Örnek kayıt sentetik eğitim bölümünden alınmıştır, performans testi değildir. Girdi yalnız age, sex, tokens alanlarını içerir. Çıktı beş hastalık ve softmax skorudur; kalibre klinik olasılık veya açıklama değildir. Çalıştırıcı checkpoint ve metadata hash'lerini kontrol eder.

## Kodun okunma sırası

1. runtime/base_model.py: Encoder.graph ve temel KGGraphSAGE katmanları.
2. runtime/model.py: seçilen residual ileri hesaplama.
3. runtime/predict.py: dosya doğrulama, ağırlık yükleme, tahmin sıralaması.
4. experiments/graphsage_residual/train_residual.py: gerçek eğitim döngüsünün arşiv kopyası.

Taşınabilir runtime mevcut mimariyi değiştirmez. Arşivdeki eğitim/analiz betikleri bilgisayara özel yollar ve dahil edilmeyen veri dosyalarına bağlı olabilir; onları doğrudan başlatmayın. Tam eğitim yeniden üretimi bu ilk paket kapsamında henüz hazır değildir. Dataset kaynağı: https://github.com/mila-iqia/ddxplus — veri ve metadata için kaynak kullanım koşulları geçerlidir; bu repo üçüncü taraf içerik için yeni lisans vermez.

## Ortak çalışma

```powershell
git pull --ff-only
git switch -c feature/aciklama-modulu
# Kod üzerinde çalış, sonucu kontrol et.
git add runtime docs
git diff --cached
git commit -m "Add record-grounded explanation prototype"
git push -u origin feature/aciklama-modulu
```

GitHub'da Pull Request açın; diğer kişi inceleyince birleştirin. Deney sonuçlarında kullanılan veri bölümü, örnek sayısı, seed, checkpoint ve seçim ölçütü yazılmalı. Yeni sonuçlar ayrı klasöre kaydedilmeli; seçilen checkpoint'in üstüne yazılmamalı. Testi geliştirme kararları için kullanmayın. Çalışmalarınızı bu klon içinde yapın; eski proje klasöründeki değişiklikler otomatik buraya gelmez.
