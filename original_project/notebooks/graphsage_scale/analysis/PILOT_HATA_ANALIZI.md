# Pilot hata analizi

392 doğrulama kaydında 25 yanlış ilk öneri var. Aşağıdaki adlar veri setindeki özgün hastalık adlarıdır.

| Gerçek tanı | İlk öneri | Hata sayısı |
|---|---|---:|
| Chronic rhinosinusitis | Acute rhinosinusitis | 8 |
| Unstable angina | Stable angina | 8 |
| Possible NSTEMI / STEMI | Stable angina | 4 |
| Acute laryngitis | Viral pharyngitis | 2 |
| Bronchitis | Spontaneous rib fracture | 1 |
| Pericarditis | Myocarditis | 1 |
| URTI | Chagas | 1 |

Kronik rinosinüzit ve kararsız anjina sınıflarının her birinde 8 doğrulama kaydının tamamının ilk önerisi yanlış. Toplam yüksek doğruluk bu sınıf sorunlarını gizliyor. Top-3 içinde bulunmaları ilk sıradaki hatayı ortadan kaldırmaz.

Bu tablo hataların nedenini kanıtlamaz. Küçük eğitim örneklemi, kayıtların ortak özellikleri veya modelin temsil kapasitesi etkili olabilir. Kaynak kayıtlardaki sorular ve cevaplar pilot_error_records.json içinde çözümlendi; modelin kararını hangi bulgunun belirlediği henüz ölçülmedi.

## Chronic rhinosinusitis → Acute rhinosinusitis

Bu hata grubunda en sık kaydedilen gözlemler (nedensel açıklama değildir):

- 8/8: Do you have pain somewhere, related to your reason for consulting? → 1
- 8/8: Have you traveled out of the country in the last 4 weeks? → N (default cevap)
- 7/8: Do you feel pain somewhere? → mouth
- 7/8: Do you feel pain somewhere? → forehead
- 7/8: Do you feel pain somewhere? → cheek(L)

## Unstable angina → Stable angina

Bu hata grubunda en sık kaydedilen gözlemler (nedensel açıklama değildir):

- 8/8: Do you have pain somewhere, related to your reason for consulting? → 1
- 8/8: Does the pain radiate to another location? → thyroid cartilage
- 8/8: Do you have diabetes? → 1
- 8/8: Do you exercise regularly, 4 times per week or more? → 1
- 8/8: Have you traveled out of the country in the last 4 weeks? → N (default cevap)

## Possible NSTEMI / STEMI → Stable angina

Bu hata grubunda en sık kaydedilen gözlemler (nedensel açıklama değildir):

- 4/4: Do you have pain somewhere, related to your reason for consulting? → 1
- 4/4: Do you feel pain somewhere? → lower chest
- 4/4: Does the pain radiate to another location? → thyroid cartilage
- 4/4: Are you experiencing shortness of breath or difficulty breathing in a significant way? → 1
- 4/4: Do you have high cholesterol or do you take medications to treat high cholesterol? → 1

## Acute laryngitis → Viral pharyngitis

Bu hata grubunda en sık kaydedilen gözlemler (nedensel açıklama değildir):

- 2/2: Do you have pain somewhere, related to your reason for consulting? → 1
- 2/2: Characterize your pain: → burning
- 2/2: Do you feel pain somewhere? → tonsil(L)
- 2/2: Do you feel pain somewhere? → palace
- 2/2: Do you feel pain somewhere? → under the jaw

## Bronchitis → Spontaneous rib fracture

Bu hata grubunda en sık kaydedilen gözlemler (nedensel açıklama değildir):

- 1/1: Do you have pain somewhere, related to your reason for consulting? → 1
- 1/1: Characterize your pain: → sensitive
- 1/1: Characterize your pain: → burning
- 1/1: Do you feel pain somewhere? → side of the chest(R)
- 1/1: Do you feel pain somewhere? → side of the chest(L)

## Pericarditis → Myocarditis

Bu hata grubunda en sık kaydedilen gözlemler (nedensel açıklama değildir):

- 1/1: Have you recently had a viral infection? → 1
- 1/1: Have you ever had a pericarditis? → 1
- 1/1: Do you have pain somewhere, related to your reason for consulting? → 1
- 1/1: Characterize your pain: → sharp
- 1/1: Do you feel pain somewhere? → breast(R)

## URTI → Chagas

Bu hata grubunda en sık kaydedilen gözlemler (nedensel açıklama değildir):

- 1/1: Have you been in contact with a person with similar symptoms in the past 2 weeks? → 1
- 1/1: Do you attend or work in a daycare? → 1
- 1/1: Have you had significantly increased sweating? → 1
- 1/1: Do you have pain somewhere, related to your reason for consulting? → 1
- 1/1: Characterize your pain: → tedious
