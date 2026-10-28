# DDXPlus Knowledge Graph Diagnosis

DDXPlus hasta kayıtlarından heterojen bilgi grafı oluşturarak
GraphSAGE ile 49 hastalık arasında tanı sıralaması yapan bitirme projesi.

## Klasörler

- experiments/: Deneyler, analizler ve raporlar.
- original_project/: İlk proje klasöründeki kod ve notebook kopyaları.

## Seçilen model

Üç katmanlı, 64 gizli boyutlu residual GraphSAGE.
Üçüncü büyük eğitimde minimum doğrulama kaybına göre epoch 4 seçildi.

## Sonuçlar

Tam doğrulama Top-1: %99,6814.
Akut rinosinüzit recall: %82,48.
Bunlar geliştirme doğrulaması sonuçlarıdır; bağımsız test sonucu değildir.

## Mevcut paylaşımın durumu

Bu repo mevcut çalışmaların kod ve rapor arşividir.
Bazı betiklerde geliştirme bilgisayarına bağlı dosya yolları bulunur.
Başka bilgisayarda doğrudan çalıştırılabilmesi için yollar ve ortam
kurulumunun ayrıca düzenlenmesi gerekir.

Veri seti, sanal ortam ve model ağırlıkları repoya dahil değildir.
