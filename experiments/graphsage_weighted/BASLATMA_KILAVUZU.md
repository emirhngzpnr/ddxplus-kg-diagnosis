# Kontrollü GraphSAGE denemesi

Bu deney mevcut modelin yerine otomatik geçmez. Yalnız zor akut rinosinüzit örneklerinin eğitim kaybındaki ağırlığı değişir. Eski model ve veri dosyaları korunur. Tam eğitim henüz başlatılmadı.

Bu klasörde **baslat.cmd** dosyasına çift tıkla. Ya da CMD içinde:

```bat
cd /d "C:\Users\EMİRHAN\Documents\ddxplus-kg-diagnosis\notebooks\graphsage_weighted"
"..\..\.venv\Scripts\python.exe" -u train_weighted.py
```

Hazır graphsage_full/data verisini okur; tekrar veri indirmez ve test arşivini açmaz. Yeni model sıfırdan eğitilir. En fazla 5 epoch; ardışık 2 epoch genel doğrulama kaybı iyileşmezse durur. Ekran kartı bulunamazsa durur. Bilgisayarı prize bağla ve uykuya geçmesini önle; önceki tam eğitim yaklaşık 2 saat 11 dakika sürmüştü, bu koşunun süresi garanti değildir.

Yaklaşık 8.000 kayıtta checkpoint alınır. Ctrl+C ile durdurup aynı komutla son kayıt noktasından devam edebilirsin. Aynı anda ikinci koşu başlatma; kod/ayar/veriyi koşu sırasında değiştirme.

Sonuçlar bu klasörün outputs klasöründedir. results.json oluşunca eğitim tamamlanmıştır. Ardından `python compare_results.py` komutu kayıtlı eski/yeni ölçümleri karşılaştırır. Bu komut yeniden eğitim veya test değerlendirmesi yapmaz. Sohbete “ağırlıklı eğitim bitti” yazman da yeterli; sonuçları kontrol edebiliriz.

Ağırlıklar yalnız eğitim kaybında kullanılır. 4.392 zor akut kayıt 2,0; diğer 9.186 akut kayıt yaklaşık 0,521881; diğer hastalıklar 1,0 ağırlık alır. Böylece akut sınıfının ortalama ağırlığı 1 kalır. İyileşme sonucu henüz yoktur.

Teknik kontrol, üç örnek türünde ağırlıkların doğru hesaplandığını ve küçük CPU koşusunda kesintisiz/kesilip devam edilen eğitimin eşleştiğini denetler; bu model başarı testi değildir. launch_check_result.json içinde kayıtlıdır.

Başarı koşulları ve gerekçe, komşu rhinosinusitis_review/SONUCLAR.md dosyasındadır. Kontrol kodu compare_results.py içinde koşullar sonuç görülmeden sabitlenmiştir. Eski model dosyasına yazılmaz.
