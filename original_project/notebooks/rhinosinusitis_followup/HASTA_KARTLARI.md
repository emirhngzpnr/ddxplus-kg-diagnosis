# Akut rinosinüzit hasta kartları

22 Ekim 2026. Sentetik geliştirme doğrulaması. Kayıtlar değiştirilmedi; klinik yorum değil, kayıt ve tahmin incelemesidir. Test açılmadı.

## Düzelen 11 akut hata

### validate:9158

Yaş: 50; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.625712); Acute rhinosinusitis (0.374137)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.972322); Chronic rhinosinusitis (0.027323)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_7 | How intense is the pain? | 7 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:9984

Yaş: 62; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.596061); Acute rhinosinusitis (0.403858)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.552309); Chronic rhinosinusitis (0.447651)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:19603

Yaş: 36; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.678748); Acute rhinosinusitis (0.321211)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.551723); Chronic rhinosinusitis (0.445865)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:20531

Yaş: 46; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.746389); Acute rhinosinusitis (0.253532)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.501481); Chronic rhinosinusitis (0.498346)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:34324

Yaş: 53; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.695719); Acute rhinosinusitis (0.304246)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.982102); Chronic rhinosinusitis (0.017519)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_7 | How intense is the pain? | 7 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:34984

Yaş: 16; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.831501); Acute rhinosinusitis (0.168451)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.566072); Chronic rhinosinusitis (0.433539)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:99064

Yaş: 24; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.782745); Acute rhinosinusitis (0.217196)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.549595); Chronic rhinosinusitis (0.450308)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:116509

Yaş: 17; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.681287); Acute rhinosinusitis (0.318681)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.515402); Chronic rhinosinusitis (0.484468)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_4 | Have you traveled out of the country in the last 4 weeks? | North America |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:122999

Yaş: 26; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.776074); Acute rhinosinusitis (0.223902)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.540091); Chronic rhinosinusitis (0.459880)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:129277

Yaş: 14; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.869651); Acute rhinosinusitis (0.130304)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.514055); Chronic rhinosinusitis (0.485827)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:130297

Yaş: 21; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.569827); Acute rhinosinusitis (0.429852)

Ağırlıklı model ilk iki: Acute rhinosinusitis (0.984532); Chronic rhinosinusitis (0.015043)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_7 | How intense is the pain? | 7 |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

## Devam eden 327 akut hata

### validate:387

Yaş: 79; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887958); Acute rhinosinusitis (0.112022)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.730800); Acute rhinosinusitis (0.268906)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:2988

Yaş: 41; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.906538); Acute rhinosinusitis (0.093458)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.762216); Acute rhinosinusitis (0.237643)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:3277

Yaş: 32; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.924499); Acute rhinosinusitis (0.075500)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.762114); Acute rhinosinusitis (0.237747)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:3539

Yaş: 27; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.860209); Acute rhinosinusitis (0.139643)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.716504); Acute rhinosinusitis (0.282279)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:4283

Yaş: 49; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.866776); Acute rhinosinusitis (0.133152)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.725412); Acute rhinosinusitis (0.274132)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:5662

Yaş: 46; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881130); Acute rhinosinusitis (0.118828)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.751220); Acute rhinosinusitis (0.248558)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:5766

Yaş: 26; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.854050); Acute rhinosinusitis (0.145780)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.596273); Acute rhinosinusitis (0.400969)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:6205

Yaş: 54; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.884974); Acute rhinosinusitis (0.115005)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.599045); Acute rhinosinusitis (0.400861)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:6260

Yaş: 37; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.884832); Acute rhinosinusitis (0.115154)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.643698); Acute rhinosinusitis (0.356098)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:6474

Yaş: 27; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.888319); Acute rhinosinusitis (0.111658)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727546); Acute rhinosinusitis (0.272185)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:6565

Yaş: 63; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.857049); Acute rhinosinusitis (0.142830)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.654311); Acute rhinosinusitis (0.345282)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:6668

Yaş: 24; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.882522); Acute rhinosinusitis (0.117462)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.688041); Acute rhinosinusitis (0.311366)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:6699

Yaş: 28; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.865635); Acute rhinosinusitis (0.134303)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.658830); Acute rhinosinusitis (0.340619)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:6707

Yaş: 42; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.876843); Acute rhinosinusitis (0.123116)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.678015); Acute rhinosinusitis (0.321305)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:6736

Yaş: 45; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.751591); Acute rhinosinusitis (0.248308)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.611641); Acute rhinosinusitis (0.387993)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_4 | Have you traveled out of the country in the last 4 weeks? | North America |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:6841

Yaş: 9; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.890453); Acute rhinosinusitis (0.109537)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.715257); Acute rhinosinusitis (0.284344)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:7287

Yaş: 36; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.905745); Acute rhinosinusitis (0.094243)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.756466); Acute rhinosinusitis (0.243288)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:7382

Yaş: 2; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.893080); Acute rhinosinusitis (0.106895)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.728173); Acute rhinosinusitis (0.270824)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:8877

Yaş: 78; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.800749); Acute rhinosinusitis (0.199228)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.527976); Acute rhinosinusitis (0.471723)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:9192

Yaş: 8; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.894768); Acute rhinosinusitis (0.105215)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.734251); Acute rhinosinusitis (0.265456)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:9437

Yaş: 46; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.879143); Acute rhinosinusitis (0.120827)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.717769); Acute rhinosinusitis (0.281573)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:11155

Yaş: 48; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.872091); Acute rhinosinusitis (0.127748)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727693); Acute rhinosinusitis (0.272020)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:11250

Yaş: 50; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.875791); Acute rhinosinusitis (0.124163)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.716886); Acute rhinosinusitis (0.282602)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:11405

Yaş: 32; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.914651); Acute rhinosinusitis (0.085347)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.774512); Acute rhinosinusitis (0.225411)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:11409

Yaş: 19; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.870425); Acute rhinosinusitis (0.129521)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.684457); Acute rhinosinusitis (0.314918)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:11511

Yaş: 20; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.904786); Acute rhinosinusitis (0.095209)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.745988); Acute rhinosinusitis (0.253783)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:12213

Yaş: 8; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.874625); Acute rhinosinusitis (0.125339)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.637621); Acute rhinosinusitis (0.362061)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:12344

Yaş: 13; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.840183); Acute rhinosinusitis (0.159438)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.643058); Acute rhinosinusitis (0.356225)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:12659

Yaş: 9; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.936202); Acute rhinosinusitis (0.063795)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.760579); Acute rhinosinusitis (0.239179)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:12964

Yaş: 65; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.893121); Acute rhinosinusitis (0.106870)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.745173); Acute rhinosinusitis (0.254343)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:13019

Yaş: 70; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.869324); Acute rhinosinusitis (0.130632)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.640004); Acute rhinosinusitis (0.359562)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:13060

Yaş: 36; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.878253); Acute rhinosinusitis (0.121656)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.726422); Acute rhinosinusitis (0.273168)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:13269

Yaş: 56; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.913358); Acute rhinosinusitis (0.086634)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.763574); Acute rhinosinusitis (0.236282)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:13712

Yaş: 33; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.833100); Acute rhinosinusitis (0.165944)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.695732); Acute rhinosinusitis (0.302853)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:13880

Yaş: 56; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.877176); Acute rhinosinusitis (0.122781)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.686534); Acute rhinosinusitis (0.312860)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:14119

Yaş: 70; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.839934); Acute rhinosinusitis (0.159823)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.679559); Acute rhinosinusitis (0.320182)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:14794

Yaş: 6; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881248); Acute rhinosinusitis (0.118725)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.739202); Acute rhinosinusitis (0.259930)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_4 | Have you traveled out of the country in the last 4 weeks? | North America |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:15067

Yaş: 57; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.600691); Acute rhinosinusitis (0.399296)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.545826); Acute rhinosinusitis (0.453846)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:15674

Yaş: 23; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.930274); Acute rhinosinusitis (0.069720)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.764390); Acute rhinosinusitis (0.235440)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:17219

Yaş: 33; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.855741); Acute rhinosinusitis (0.143966)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.709378); Acute rhinosinusitis (0.289865)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:17324

Yaş: 56; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.890459); Acute rhinosinusitis (0.109530)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.756942); Acute rhinosinusitis (0.242835)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:17457

Yaş: 37; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.884102); Acute rhinosinusitis (0.115880)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.670257); Acute rhinosinusitis (0.329281)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:17832

Yaş: 32; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.888634); Acute rhinosinusitis (0.111343)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.731296); Acute rhinosinusitis (0.268310)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:18012

Yaş: 22; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.868590); Acute rhinosinusitis (0.131363)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.608245); Acute rhinosinusitis (0.391422)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:19506

Yaş: 102; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.891203); Acute rhinosinusitis (0.108787)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.744213); Acute rhinosinusitis (0.255520)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:19576

Yaş: 16; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.901760); Acute rhinosinusitis (0.098235)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.697965); Acute rhinosinusitis (0.301577)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:20041

Yaş: 70; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.871128); Acute rhinosinusitis (0.128847)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.654646); Acute rhinosinusitis (0.345156)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:20766

Yaş: 66; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.924995); Acute rhinosinusitis (0.075002)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.797026); Acute rhinosinusitis (0.202831)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:21011

Yaş: 67; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.853457); Acute rhinosinusitis (0.146455)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.654855); Acute rhinosinusitis (0.344663)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:21467

Yaş: 26; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.871310); Acute rhinosinusitis (0.128654)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.616295); Acute rhinosinusitis (0.383503)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:21491

Yaş: 6; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.878641); Acute rhinosinusitis (0.121327)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.724967); Acute rhinosinusitis (0.274136)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:21618

Yaş: 29; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.878067); Acute rhinosinusitis (0.121911)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.642058); Acute rhinosinusitis (0.357639)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:21777

Yaş: 77; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.876572); Acute rhinosinusitis (0.123423)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.744377); Acute rhinosinusitis (0.255288)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:21891

Yaş: 12; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.863214); Acute rhinosinusitis (0.136683)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.668545); Acute rhinosinusitis (0.330937)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:21949

Yaş: 18; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.884766); Acute rhinosinusitis (0.115215)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.735718); Acute rhinosinusitis (0.263637)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:22161

Yaş: 71; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.891988); Acute rhinosinusitis (0.108003)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.741068); Acute rhinosinusitis (0.258657)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:22317

Yaş: 44; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.870874); Acute rhinosinusitis (0.129072)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.722446); Acute rhinosinusitis (0.276870)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:22368

Yaş: 54; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.886051); Acute rhinosinusitis (0.113938)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.699792); Acute rhinosinusitis (0.299645)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:22624

Yaş: 56; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.822489); Acute rhinosinusitis (0.177220)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.548225); Acute rhinosinusitis (0.451688)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:22832

Yaş: 11; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.884383); Acute rhinosinusitis (0.115597)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.687914); Acute rhinosinusitis (0.311429)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:22843

Yaş: 8; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.843317); Acute rhinosinusitis (0.155546)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.708925); Acute rhinosinusitis (0.289066)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:23741

Yaş: 8; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.899932); Acute rhinosinusitis (0.100062)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.732714); Acute rhinosinusitis (0.267130)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:24710

Yaş: 8; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.906033); Acute rhinosinusitis (0.093963)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.752939); Acute rhinosinusitis (0.246852)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:24833

Yaş: 62; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887774); Acute rhinosinusitis (0.112213)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.748072); Acute rhinosinusitis (0.251472)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_4 | Have you traveled out of the country in the last 4 weeks? | North America |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:25558

Yaş: 76; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.870116); Acute rhinosinusitis (0.129805)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.697558); Acute rhinosinusitis (0.302076)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:26433

Yaş: 79; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.893615); Acute rhinosinusitis (0.106374)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.757490); Acute rhinosinusitis (0.242347)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:26467

Yaş: 41; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.880165); Acute rhinosinusitis (0.119812)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.709104); Acute rhinosinusitis (0.290524)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:26648

Yaş: 70; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.880562); Acute rhinosinusitis (0.119415)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.684289); Acute rhinosinusitis (0.315523)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:27743

Yaş: 16; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.877417); Acute rhinosinusitis (0.122507)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.708984); Acute rhinosinusitis (0.290486)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:28522

Yaş: 40; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.901906); Acute rhinosinusitis (0.098087)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.763563); Acute rhinosinusitis (0.236300)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:28670

Yaş: 71; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.853606); Acute rhinosinusitis (0.146285)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.636833); Acute rhinosinusitis (0.362704)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:28901

Yaş: 77; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.890285); Acute rhinosinusitis (0.109680)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.709605); Acute rhinosinusitis (0.289752)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:29130

Yaş: 28; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.884571); Acute rhinosinusitis (0.115409)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.734354); Acute rhinosinusitis (0.264950)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:29741

Yaş: 11; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.906386); Acute rhinosinusitis (0.093602)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.765558); Acute rhinosinusitis (0.234153)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:30180

Yaş: 57; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.894562); Acute rhinosinusitis (0.105426)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.747713); Acute rhinosinusitis (0.252087)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:30273

Yaş: 69; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881191); Acute rhinosinusitis (0.118793)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.744187); Acute rhinosinusitis (0.255506)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:30586

Yaş: 38; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.917497); Acute rhinosinusitis (0.082496)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.765410); Acute rhinosinusitis (0.234410)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:30597

Yaş: 70; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.872314); Acute rhinosinusitis (0.127649)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.689979); Acute rhinosinusitis (0.309711)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:32311

Yaş: 54; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.873361); Acute rhinosinusitis (0.126602)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.714266); Acute rhinosinusitis (0.285132)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:32597

Yaş: 20; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.861230); Acute rhinosinusitis (0.138646)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.686191); Acute rhinosinusitis (0.312765)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:32612

Yaş: 12; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.836968); Acute rhinosinusitis (0.162424)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.708144); Acute rhinosinusitis (0.291085)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:32803

Yaş: 9; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.773185); Acute rhinosinusitis (0.226270)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.649254); Acute rhinosinusitis (0.349842)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:32875

Yaş: 58; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.894910); Acute rhinosinusitis (0.105064)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.753343); Acute rhinosinusitis (0.246315)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:32885

Yaş: 22; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.888245); Acute rhinosinusitis (0.111730)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.736336); Acute rhinosinusitis (0.263050)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:33120

Yaş: 68; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.890425); Acute rhinosinusitis (0.109549)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.748986); Acute rhinosinusitis (0.250730)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:33510

Yaş: 47; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.856621); Acute rhinosinusitis (0.143322)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.608321); Acute rhinosinusitis (0.391495)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:33706

Yaş: 79; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.880257); Acute rhinosinusitis (0.119696)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.713568); Acute rhinosinusitis (0.286134)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:33834

Yaş: 57; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.864091); Acute rhinosinusitis (0.135797)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.726045); Acute rhinosinusitis (0.273032)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:34326

Yaş: 20; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.948156); Acute rhinosinusitis (0.051843)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.805176); Acute rhinosinusitis (0.194763)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:34554

Yaş: 10; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.924717); Acute rhinosinusitis (0.075280)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.784876); Acute rhinosinusitis (0.214986)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:34827

Yaş: 55; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.898224); Acute rhinosinusitis (0.101766)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.745807); Acute rhinosinusitis (0.253825)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:35143

Yaş: 27; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881014); Acute rhinosinusitis (0.118966)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.677857); Acute rhinosinusitis (0.321772)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:35270

Yaş: 26; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.909525); Acute rhinosinusitis (0.090472)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.776136); Acute rhinosinusitis (0.223721)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:35724

Yaş: 2; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.879566); Acute rhinosinusitis (0.120390)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727455); Acute rhinosinusitis (0.271912)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:36177

Yaş: 20; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.727591); Acute rhinosinusitis (0.271904)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.526491); Acute rhinosinusitis (0.473354)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:36413

Yaş: 23; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881426); Acute rhinosinusitis (0.118513)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.741295); Acute rhinosinusitis (0.257969)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:36641

Yaş: 72; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.905008); Acute rhinosinusitis (0.094984)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.752142); Acute rhinosinusitis (0.247635)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:37334

Yaş: 28; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.867372); Acute rhinosinusitis (0.132539)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.714053); Acute rhinosinusitis (0.284949)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:37584

Yaş: 49; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.871042); Acute rhinosinusitis (0.128909)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.645957); Acute rhinosinusitis (0.353823)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:37671

Yaş: 37; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.880988); Acute rhinosinusitis (0.118971)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.574383); Acute rhinosinusitis (0.425389)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:38947

Yaş: 71; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.889276); Acute rhinosinusitis (0.110677)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.722783); Acute rhinosinusitis (0.276791)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:39592

Yaş: 22; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.884848); Acute rhinosinusitis (0.115134)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727358); Acute rhinosinusitis (0.272057)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:40687

Yaş: 55; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.893618); Acute rhinosinusitis (0.106369)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.735118); Acute rhinosinusitis (0.264431)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:41554

Yaş: 33; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.870697); Acute rhinosinusitis (0.129262)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.659301); Acute rhinosinusitis (0.340175)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:41561

Yaş: 39; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.865006); Acute rhinosinusitis (0.134910)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.684273); Acute rhinosinusitis (0.315407)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:44894

Yaş: 69; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881195); Acute rhinosinusitis (0.118789)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.735711); Acute rhinosinusitis (0.263922)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:44909

Yaş: 51; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881877); Acute rhinosinusitis (0.118053)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.731447); Acute rhinosinusitis (0.268200)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:45301

Yaş: 10; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.873947); Acute rhinosinusitis (0.126017)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.614233); Acute rhinosinusitis (0.385387)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:45317

Yaş: 3; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.874067); Acute rhinosinusitis (0.125898)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.688565); Acute rhinosinusitis (0.310754)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:45726

Yaş: 70; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.863210); Acute rhinosinusitis (0.136716)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.695857); Acute rhinosinusitis (0.303675)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:46012

Yaş: 63; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.868959); Acute rhinosinusitis (0.130983)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727668); Acute rhinosinusitis (0.271892)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:46687

Yaş: 39; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.884177); Acute rhinosinusitis (0.115784)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.757714); Acute rhinosinusitis (0.241826)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_4 | Have you traveled out of the country in the last 4 weeks? | North America |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:46774

Yaş: 34; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.858348); Acute rhinosinusitis (0.141535)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.686683); Acute rhinosinusitis (0.312711)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:47027

Yaş: 65; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.871662); Acute rhinosinusitis (0.128290)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.737324); Acute rhinosinusitis (0.262289)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:47274

Yaş: 24; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.879232); Acute rhinosinusitis (0.120731)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.730139); Acute rhinosinusitis (0.269193)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:47868

Yaş: 12; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.829793); Acute rhinosinusitis (0.169024)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.667476); Acute rhinosinusitis (0.330870)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:48537

Yaş: 6; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.813099); Acute rhinosinusitis (0.186791)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.518683); Acute rhinosinusitis (0.481066)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:48545

Yaş: 29; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881744); Acute rhinosinusitis (0.118212)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.753348); Acute rhinosinusitis (0.246434)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:49323

Yaş: 40; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.880515); Acute rhinosinusitis (0.119456)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.659067); Acute rhinosinusitis (0.340464)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:49438

Yaş: 29; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.907050); Acute rhinosinusitis (0.092946)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.767231); Acute rhinosinusitis (0.232587)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:49538

Yaş: 63; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.871475); Acute rhinosinusitis (0.128456)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.713233); Acute rhinosinusitis (0.286186)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:49841

Yaş: 59; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.843616); Acute rhinosinusitis (0.155839)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.684547); Acute rhinosinusitis (0.314611)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:50894

Yaş: 69; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.879780); Acute rhinosinusitis (0.120200)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.760262); Acute rhinosinusitis (0.239497)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:51023

Yaş: 25; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.898413); Acute rhinosinusitis (0.101563)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.741922); Acute rhinosinusitis (0.257445)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:51371

Yaş: 4; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.882767); Acute rhinosinusitis (0.117213)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.669542); Acute rhinosinusitis (0.329915)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:51623

Yaş: 2; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.817832); Acute rhinosinusitis (0.182158)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.585454); Acute rhinosinusitis (0.414345)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:51681

Yaş: 11; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.909491); Acute rhinosinusitis (0.090503)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.753983); Acute rhinosinusitis (0.245681)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:51906

Yaş: 17; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.864710); Acute rhinosinusitis (0.135223)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.723866); Acute rhinosinusitis (0.275239)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:51965

Yaş: 73; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.852765); Acute rhinosinusitis (0.147039)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.677370); Acute rhinosinusitis (0.321201)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:52251

Yaş: 7; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.840468); Acute rhinosinusitis (0.159187)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.617691); Acute rhinosinusitis (0.381731)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:52851

Yaş: 7; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.813010); Acute rhinosinusitis (0.186568)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.551025); Acute rhinosinusitis (0.447722)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:54041

Yaş: 77; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.844112); Acute rhinosinusitis (0.155366)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.721019); Acute rhinosinusitis (0.278143)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:54290

Yaş: 40; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.835898); Acute rhinosinusitis (0.163827)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.629454); Acute rhinosinusitis (0.369779)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:54776

Yaş: 28; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.861019); Acute rhinosinusitis (0.138869)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.666031); Acute rhinosinusitis (0.333619)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:54819

Yaş: 19; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.882048); Acute rhinosinusitis (0.117887)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.713518); Acute rhinosinusitis (0.285808)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:56330

Yaş: 64; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.876518); Acute rhinosinusitis (0.123445)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.734773); Acute rhinosinusitis (0.264507)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:56853

Yaş: 21; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.908215); Acute rhinosinusitis (0.091782)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.789087); Acute rhinosinusitis (0.210643)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:57031

Yaş: 27; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.893189); Acute rhinosinusitis (0.106786)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.737737); Acute rhinosinusitis (0.262019)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:57075

Yaş: 37; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.623707); Acute rhinosinusitis (0.376131)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.507345); Acute rhinosinusitis (0.492440)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:57239

Yaş: 25; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.900601); Acute rhinosinusitis (0.099392)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.747798); Acute rhinosinusitis (0.251958)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:57823

Yaş: 37; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.820366); Acute rhinosinusitis (0.179596)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.567068); Acute rhinosinusitis (0.432658)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:58213

Yaş: 18; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.888950); Acute rhinosinusitis (0.111034)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.746877); Acute rhinosinusitis (0.252656)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:58368

Yaş: 6; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.890221); Acute rhinosinusitis (0.109748)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.746803); Acute rhinosinusitis (0.253002)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:58604

Yaş: 16; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.888876); Acute rhinosinusitis (0.111093)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.722000); Acute rhinosinusitis (0.277557)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:59056

Yaş: 2; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.872226); Acute rhinosinusitis (0.127534)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.730252); Acute rhinosinusitis (0.269368)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:59179

Yaş: 53; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.872133); Acute rhinosinusitis (0.127819)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.720128); Acute rhinosinusitis (0.278650)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:59568

Yaş: 47; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.848405); Acute rhinosinusitis (0.151318)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.702665); Acute rhinosinusitis (0.296611)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:60085

Yaş: 32; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.897288); Acute rhinosinusitis (0.102703)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.707159); Acute rhinosinusitis (0.292533)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:60297

Yaş: 55; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.888129); Acute rhinosinusitis (0.111852)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.719220); Acute rhinosinusitis (0.280197)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:60361

Yaş: 31; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.899001); Acute rhinosinusitis (0.100991)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.754232); Acute rhinosinusitis (0.245601)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:60589

Yaş: 20; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.902468); Acute rhinosinusitis (0.097518)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.758904); Acute rhinosinusitis (0.240943)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:61954

Yaş: 99; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.863522); Acute rhinosinusitis (0.136386)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.715826); Acute rhinosinusitis (0.283740)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:62483

Yaş: 10; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.805445); Acute rhinosinusitis (0.194509)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.632131); Acute rhinosinusitis (0.367464)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:62732

Yaş: 23; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887930); Acute rhinosinusitis (0.112054)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.734468); Acute rhinosinusitis (0.264986)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:62959

Yaş: 54; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.870700); Acute rhinosinusitis (0.129255)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.653959); Acute rhinosinusitis (0.345649)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:63014

Yaş: 48; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.892695); Acute rhinosinusitis (0.107266)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.730678); Acute rhinosinusitis (0.268897)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:63386

Yaş: 53; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.888629); Acute rhinosinusitis (0.111341)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.742845); Acute rhinosinusitis (0.256799)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:63556

Yaş: 9; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.892289); Acute rhinosinusitis (0.107697)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.748997); Acute rhinosinusitis (0.250682)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:64347

Yaş: 83; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.915486); Acute rhinosinusitis (0.084507)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.762700); Acute rhinosinusitis (0.237162)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:64593

Yaş: 62; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.879454); Acute rhinosinusitis (0.120521)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.711053); Acute rhinosinusitis (0.288580)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:64656

Yaş: 18; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.794912); Acute rhinosinusitis (0.205066)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.604200); Acute rhinosinusitis (0.395553)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:64906

Yaş: 13; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.874405); Acute rhinosinusitis (0.125543)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.675789); Acute rhinosinusitis (0.323046)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:65388

Yaş: 44; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.893283); Acute rhinosinusitis (0.106702)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.734657); Acute rhinosinusitis (0.265093)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:65431

Yaş: 17; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.875010); Acute rhinosinusitis (0.124956)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.705768); Acute rhinosinusitis (0.293683)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:65630

Yaş: 43; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.913381); Acute rhinosinusitis (0.086613)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.751756); Acute rhinosinusitis (0.248103)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:66388

Yaş: 49; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.870313); Acute rhinosinusitis (0.129634)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.692802); Acute rhinosinusitis (0.306924)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:66651

Yaş: 51; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.882998); Acute rhinosinusitis (0.116984)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.701625); Acute rhinosinusitis (0.297993)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:66696

Yaş: 27; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887271); Acute rhinosinusitis (0.112698)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.725484); Acute rhinosinusitis (0.274177)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:66710

Yaş: 62; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.878565); Acute rhinosinusitis (0.121394)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.715919); Acute rhinosinusitis (0.283543)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:68335

Yaş: 14; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.876053); Acute rhinosinusitis (0.123911)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.653930); Acute rhinosinusitis (0.345238)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:68692

Yaş: 19; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.899528); Acute rhinosinusitis (0.100467)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.757184); Acute rhinosinusitis (0.242617)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:68873

Yaş: 45; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.863928); Acute rhinosinusitis (0.136019)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.642368); Acute rhinosinusitis (0.356727)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:68931

Yaş: 34; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.928934); Acute rhinosinusitis (0.071061)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.768078); Acute rhinosinusitis (0.231620)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:68959

Yaş: 2; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.871984); Acute rhinosinusitis (0.127972)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.664455); Acute rhinosinusitis (0.335244)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:69168

Yaş: 96; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.860273); Acute rhinosinusitis (0.139584)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727829); Acute rhinosinusitis (0.271096)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:69216

Yaş: 5; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.871936); Acute rhinosinusitis (0.127971)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.708871); Acute rhinosinusitis (0.289724)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:69262

Yaş: 32; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887839); Acute rhinosinusitis (0.112108)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.615014); Acute rhinosinusitis (0.384332)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_4 | Have you traveled out of the country in the last 4 weeks? | North America |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:69480

Yaş: 80; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.849281); Acute rhinosinusitis (0.150629)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.597518); Acute rhinosinusitis (0.402004)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:70122

Yaş: 9; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.875603); Acute rhinosinusitis (0.124337)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.730839); Acute rhinosinusitis (0.268882)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:71309

Yaş: 26; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.909250); Acute rhinosinusitis (0.090746)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.753374); Acute rhinosinusitis (0.246403)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:71760

Yaş: 63; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.872783); Acute rhinosinusitis (0.127183)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.664653); Acute rhinosinusitis (0.335085)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:71920

Yaş: 21; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.864711); Acute rhinosinusitis (0.135069)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.741024); Acute rhinosinusitis (0.258033)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:72962

Yaş: 10; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887132); Acute rhinosinusitis (0.112840)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.724699); Acute rhinosinusitis (0.274509)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:73674

Yaş: 13; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.913513); Acute rhinosinusitis (0.086475)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.745676); Acute rhinosinusitis (0.253903)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:73896

Yaş: 67; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.877467); Acute rhinosinusitis (0.122452)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.726136); Acute rhinosinusitis (0.273492)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:73926

Yaş: 23; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.920343); Acute rhinosinusitis (0.079655)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.797336); Acute rhinosinusitis (0.202578)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:73959

Yaş: 51; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.871790); Acute rhinosinusitis (0.128173)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.654316); Acute rhinosinusitis (0.345214)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:74042

Yaş: 25; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881098); Acute rhinosinusitis (0.118869)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.737032); Acute rhinosinusitis (0.262615)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:74067

Yaş: 16; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.868443); Acute rhinosinusitis (0.131501)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.639879); Acute rhinosinusitis (0.359700)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:74935

Yaş: 58; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.853051); Acute rhinosinusitis (0.146753)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.707427); Acute rhinosinusitis (0.291703)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:75107

Yaş: 5; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.858522); Acute rhinosinusitis (0.141354)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.640063); Acute rhinosinusitis (0.359233)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:75937

Yaş: 88; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.886102); Acute rhinosinusitis (0.113841)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.730642); Acute rhinosinusitis (0.269112)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:76844

Yaş: 27; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.882584); Acute rhinosinusitis (0.117395)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727369); Acute rhinosinusitis (0.272038)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:77917

Yaş: 61; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.851355); Acute rhinosinusitis (0.148456)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.714252); Acute rhinosinusitis (0.284842)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:78881

Yaş: 6; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.864050); Acute rhinosinusitis (0.135896)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.639369); Acute rhinosinusitis (0.360296)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:79077

Yaş: 20; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.882310); Acute rhinosinusitis (0.117662)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.758450); Acute rhinosinusitis (0.241119)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:79134

Yaş: 57; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.892749); Acute rhinosinusitis (0.107239)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.748257); Acute rhinosinusitis (0.251547)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:79334

Yaş: 3; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.868310); Acute rhinosinusitis (0.131632)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.668975); Acute rhinosinusitis (0.330126)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:79731

Yaş: 28; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.872367); Acute rhinosinusitis (0.127595)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.683043); Acute rhinosinusitis (0.316192)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:79907

Yaş: 52; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.909169); Acute rhinosinusitis (0.090828)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.759975); Acute rhinosinusitis (0.239898)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:80826

Yaş: 9; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.878011); Acute rhinosinusitis (0.121896)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.707326); Acute rhinosinusitis (0.292198)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:80942

Yaş: 31; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.909980); Acute rhinosinusitis (0.090017)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.776421); Acute rhinosinusitis (0.223458)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:80961

Yaş: 6; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.870498); Acute rhinosinusitis (0.129449)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.628889); Acute rhinosinusitis (0.370209)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:81105

Yaş: 57; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.906789); Acute rhinosinusitis (0.093192)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.761885); Acute rhinosinusitis (0.237909)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:81147

Yaş: 39; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.911791); Acute rhinosinusitis (0.088192)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.738504); Acute rhinosinusitis (0.260834)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:83292

Yaş: 25; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.890780); Acute rhinosinusitis (0.109206)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.753168); Acute rhinosinusitis (0.246583)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:83629

Yaş: 65; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.926389); Acute rhinosinusitis (0.073603)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.755495); Acute rhinosinusitis (0.244264)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:83843

Yaş: 37; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.866620); Acute rhinosinusitis (0.133264)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.711308); Acute rhinosinusitis (0.287944)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:84124

Yaş: 50; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.871888); Acute rhinosinusitis (0.128067)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.676539); Acute rhinosinusitis (0.323217)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:84435

Yaş: 54; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.895157); Acute rhinosinusitis (0.104793)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.751820); Acute rhinosinusitis (0.247153)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:84583

Yaş: 58; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.879618); Acute rhinosinusitis (0.120358)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.710409); Acute rhinosinusitis (0.289125)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:84646

Yaş: 58; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.878302); Acute rhinosinusitis (0.121668)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.725451); Acute rhinosinusitis (0.274083)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:84853

Yaş: 60; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.874624); Acute rhinosinusitis (0.125339)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.737118); Acute rhinosinusitis (0.262431)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:85175

Yaş: 39; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.832030); Acute rhinosinusitis (0.167046)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.649011); Acute rhinosinusitis (0.350154)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:85449

Yaş: 65; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.919706); Acute rhinosinusitis (0.080291)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.782128); Acute rhinosinusitis (0.217690)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:85640

Yaş: 22; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.882352); Acute rhinosinusitis (0.117606)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727333); Acute rhinosinusitis (0.272171)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:85741

Yaş: 26; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.893264); Acute rhinosinusitis (0.106725)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.747879); Acute rhinosinusitis (0.251894)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:85824

Yaş: 35; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881980); Acute rhinosinusitis (0.117948)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.721258); Acute rhinosinusitis (0.278369)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:85919

Yaş: 61; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.896926); Acute rhinosinusitis (0.103066)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.758458); Acute rhinosinusitis (0.241405)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:85985

Yaş: 70; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.863344); Acute rhinosinusitis (0.136542)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.716300); Acute rhinosinusitis (0.282911)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:86231

Yaş: 14; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887049); Acute rhinosinusitis (0.112930)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.656868); Acute rhinosinusitis (0.342544)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:87651

Yaş: 22; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.900448); Acute rhinosinusitis (0.099538)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.754793); Acute rhinosinusitis (0.244883)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:89194

Yaş: 6; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.816842); Acute rhinosinusitis (0.182551)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.660736); Acute rhinosinusitis (0.338596)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:89368

Yaş: 18; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.865429); Acute rhinosinusitis (0.134467)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.655365); Acute rhinosinusitis (0.344327)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:89384

Yaş: 9; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.875390); Acute rhinosinusitis (0.124570)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.725173); Acute rhinosinusitis (0.274005)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:89545

Yaş: 71; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.900637); Acute rhinosinusitis (0.099357)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.767274); Acute rhinosinusitis (0.232507)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:89638

Yaş: 38; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.857718); Acute rhinosinusitis (0.142197)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.628992); Acute rhinosinusitis (0.370557)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:89843

Yaş: 50; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.880150); Acute rhinosinusitis (0.119831)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.692508); Acute rhinosinusitis (0.307169)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:89985

Yaş: 95; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.875421); Acute rhinosinusitis (0.124551)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.724160); Acute rhinosinusitis (0.275522)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:90013

Yaş: 26; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.870444); Acute rhinosinusitis (0.129504)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.717646); Acute rhinosinusitis (0.281618)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:90071

Yaş: 38; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.866717); Acute rhinosinusitis (0.133230)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.657933); Acute rhinosinusitis (0.341545)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:90412

Yaş: 35; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.857307); Acute rhinosinusitis (0.142661)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.595090); Acute rhinosinusitis (0.404671)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:90769

Yaş: 47; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.894859); Acute rhinosinusitis (0.105129)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.746884); Acute rhinosinusitis (0.252883)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:91430

Yaş: 45; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.897231); Acute rhinosinusitis (0.102754)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.754920); Acute rhinosinusitis (0.244802)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:91803

Yaş: 74; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.941502); Acute rhinosinusitis (0.058497)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.787388); Acute rhinosinusitis (0.212484)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:92006

Yaş: 74; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.864155); Acute rhinosinusitis (0.135766)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.721356); Acute rhinosinusitis (0.277148)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:92769

Yaş: 100; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.846093); Acute rhinosinusitis (0.153780)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.671427); Acute rhinosinusitis (0.327980)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:93243

Yaş: 37; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.880680); Acute rhinosinusitis (0.119292)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.745372); Acute rhinosinusitis (0.254145)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:93349

Yaş: 44; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.882204); Acute rhinosinusitis (0.117781)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.735607); Acute rhinosinusitis (0.264070)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:94604

Yaş: 18; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.890192); Acute rhinosinusitis (0.109780)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727608); Acute rhinosinusitis (0.272087)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:94832

Yaş: 86; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.959060); Acute rhinosinusitis (0.040939)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.828682); Acute rhinosinusitis (0.171307)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:95279

Yaş: 56; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.921962); Acute rhinosinusitis (0.078036)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.767726); Acute rhinosinusitis (0.232071)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:95370

Yaş: 62; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.836353); Acute rhinosinusitis (0.162910)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.702560); Acute rhinosinusitis (0.296644)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:95460

Yaş: 52; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.857561); Acute rhinosinusitis (0.142352)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.651087); Acute rhinosinusitis (0.348469)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:95484

Yaş: 77; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.894708); Acute rhinosinusitis (0.105281)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.744916); Acute rhinosinusitis (0.254676)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:95568

Yaş: 50; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.881914); Acute rhinosinusitis (0.118066)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.694223); Acute rhinosinusitis (0.305258)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:96467

Yaş: 13; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.866605); Acute rhinosinusitis (0.133346)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.674365); Acute rhinosinusitis (0.324881)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:96816

Yaş: 92; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.905048); Acute rhinosinusitis (0.094947)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.754380); Acute rhinosinusitis (0.245307)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:96934

Yaş: 38; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.894098); Acute rhinosinusitis (0.105889)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.739736); Acute rhinosinusitis (0.259770)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:97626

Yaş: 8; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.892095); Acute rhinosinusitis (0.107890)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.746146); Acute rhinosinusitis (0.253658)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:97704

Yaş: 52; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.877605); Acute rhinosinusitis (0.122347)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.732655); Acute rhinosinusitis (0.266536)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:97836

Yaş: 12; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.865502); Acute rhinosinusitis (0.134419)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.722061); Acute rhinosinusitis (0.277159)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:99375

Yaş: 41; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.862935); Acute rhinosinusitis (0.136991)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.657941); Acute rhinosinusitis (0.341611)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:99694

Yaş: 76; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.867453); Acute rhinosinusitis (0.132461)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.733854); Acute rhinosinusitis (0.265282)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:101006

Yaş: 58; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.891582); Acute rhinosinusitis (0.108407)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.746541); Acute rhinosinusitis (0.253297)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:101582

Yaş: 108; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.883064); Acute rhinosinusitis (0.116878)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.730799); Acute rhinosinusitis (0.268678)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:102009

Yaş: 13; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.860042); Acute rhinosinusitis (0.139774)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.693034); Acute rhinosinusitis (0.305812)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:102904

Yaş: 31; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.900431); Acute rhinosinusitis (0.099561)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.766894); Acute rhinosinusitis (0.232970)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:103056

Yaş: 9; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.902792); Acute rhinosinusitis (0.097195)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.762356); Acute rhinosinusitis (0.237398)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:103365

Yaş: 52; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.867458); Acute rhinosinusitis (0.132489)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.647689); Acute rhinosinusitis (0.351976)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:104384

Yaş: 56; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.877240); Acute rhinosinusitis (0.122734)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.717952); Acute rhinosinusitis (0.281681)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:104485

Yaş: 25; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.849133); Acute rhinosinusitis (0.150642)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.677521); Acute rhinosinusitis (0.321982)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:104517

Yaş: 46; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.867393); Acute rhinosinusitis (0.132526)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.729577); Acute rhinosinusitis (0.269692)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:105334

Yaş: 26; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.866337); Acute rhinosinusitis (0.133586)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.668068); Acute rhinosinusitis (0.330973)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:105385

Yaş: 26; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.862227); Acute rhinosinusitis (0.137659)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.729644); Acute rhinosinusitis (0.269806)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:105431

Yaş: 24; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.874204); Acute rhinosinusitis (0.125745)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.708590); Acute rhinosinusitis (0.290805)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:105701

Yaş: 29; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.865590); Acute rhinosinusitis (0.134337)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.679883); Acute rhinosinusitis (0.319625)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:106489

Yaş: 52; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.880062); Acute rhinosinusitis (0.119906)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.735638); Acute rhinosinusitis (0.263620)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:107805

Yaş: 58; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.879498); Acute rhinosinusitis (0.120477)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.731542); Acute rhinosinusitis (0.268039)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:108842

Yaş: 62; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.938420); Acute rhinosinusitis (0.061579)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.798982); Acute rhinosinusitis (0.200914)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:109285

Yaş: 40; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.882768); Acute rhinosinusitis (0.117216)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.741143); Acute rhinosinusitis (0.258486)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:110135

Yaş: 67; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.501931); Acute rhinosinusitis (0.497703)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.543264); Acute rhinosinusitis (0.456641)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:110650

Yaş: 33; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.875943); Acute rhinosinusitis (0.124024)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.714179); Acute rhinosinusitis (0.285082)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:111142

Yaş: 43; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.867150); Acute rhinosinusitis (0.132764)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.718937); Acute rhinosinusitis (0.280447)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:111198

Yaş: 82; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.900579); Acute rhinosinusitis (0.099414)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.740602); Acute rhinosinusitis (0.259011)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:111580

Yaş: 25; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.890507); Acute rhinosinusitis (0.109474)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.742980); Acute rhinosinusitis (0.256419)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:113094

Yaş: 46; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.869303); Acute rhinosinusitis (0.130622)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.698083); Acute rhinosinusitis (0.301292)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:113198

Yaş: 33; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.890942); Acute rhinosinusitis (0.109041)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.721284); Acute rhinosinusitis (0.278128)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:113538

Yaş: 13; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.873968); Acute rhinosinusitis (0.125988)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.723470); Acute rhinosinusitis (0.275907)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:114051

Yaş: 26; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.822920); Acute rhinosinusitis (0.175230)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.700410); Acute rhinosinusitis (0.298620)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:114128

Yaş: 34; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.907264); Acute rhinosinusitis (0.092730)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.761326); Acute rhinosinusitis (0.238108)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:114423

Yaş: 57; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.886662); Acute rhinosinusitis (0.113285)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727716); Acute rhinosinusitis (0.271946)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:115578

Yaş: 52; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.877354); Acute rhinosinusitis (0.122583)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727059); Acute rhinosinusitis (0.272599)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:116716

Yaş: 56; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.845876); Acute rhinosinusitis (0.153994)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.653938); Acute rhinosinusitis (0.345534)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:117019

Yaş: 48; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.876777); Acute rhinosinusitis (0.123176)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.735441); Acute rhinosinusitis (0.264316)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:117095

Yaş: 26; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.877293); Acute rhinosinusitis (0.122658)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.729953); Acute rhinosinusitis (0.269419)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:117197

Yaş: 14; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887431); Acute rhinosinusitis (0.112555)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.686860); Acute rhinosinusitis (0.312780)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:117599

Yaş: 54; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.861400); Acute rhinosinusitis (0.138424)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.716015); Acute rhinosinusitis (0.282228)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:117776

Yaş: 63; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.940074); Acute rhinosinusitis (0.059925)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.802434); Acute rhinosinusitis (0.197477)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:118058

Yaş: 32; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.856153); Acute rhinosinusitis (0.143723)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.645242); Acute rhinosinusitis (0.354228)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:118220

Yaş: 39; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.915205); Acute rhinosinusitis (0.084792)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.773082); Acute rhinosinusitis (0.226820)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:118309

Yaş: 48; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.854729); Acute rhinosinusitis (0.145088)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.706973); Acute rhinosinusitis (0.292266)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:118855

Yaş: 57; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.912064); Acute rhinosinusitis (0.087933)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.770512); Acute rhinosinusitis (0.229373)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:119192

Yaş: 16; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.907953); Acute rhinosinusitis (0.092042)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.763269); Acute rhinosinusitis (0.236432)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:119201

Yaş: 55; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.890501); Acute rhinosinusitis (0.109481)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.744528); Acute rhinosinusitis (0.255105)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:119214

Yaş: 47; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.917092); Acute rhinosinusitis (0.082905)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.777292); Acute rhinosinusitis (0.222623)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:119418

Yaş: 48; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.880763); Acute rhinosinusitis (0.119199)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.730512); Acute rhinosinusitis (0.269183)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:119698

Yaş: 49; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.942777); Acute rhinosinusitis (0.057222)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.793372); Acute rhinosinusitis (0.206555)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:120428

Yaş: 18; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.875009); Acute rhinosinusitis (0.124951)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.719807); Acute rhinosinusitis (0.279270)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:120510

Yaş: 71; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.841248); Acute rhinosinusitis (0.158209)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.644571); Acute rhinosinusitis (0.355045)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:120722

Yaş: 59; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.891712); Acute rhinosinusitis (0.108265)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.720868); Acute rhinosinusitis (0.278737)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:121013

Yaş: 32; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887826); Acute rhinosinusitis (0.112144)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.742830); Acute rhinosinusitis (0.256591)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:121198

Yaş: 63; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.870374); Acute rhinosinusitis (0.129571)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.713675); Acute rhinosinusitis (0.285441)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:121442

Yaş: 39; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.878849); Acute rhinosinusitis (0.121128)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.741722); Acute rhinosinusitis (0.257797)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:121632

Yaş: 36; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.863957); Acute rhinosinusitis (0.136029)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.657520); Acute rhinosinusitis (0.342060)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:121791

Yaş: 60; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.874430); Acute rhinosinusitis (0.125525)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.713329); Acute rhinosinusitis (0.286029)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:123422

Yaş: 45; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.852791); Acute rhinosinusitis (0.147183)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.605397); Acute rhinosinusitis (0.394218)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_4 | How precisely is the pain located? | 4 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:123475

Yaş: 45; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.878732); Acute rhinosinusitis (0.121243)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.655388); Acute rhinosinusitis (0.344305)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:123774

Yaş: 58; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.751471); Acute rhinosinusitis (0.248480)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.569506); Acute rhinosinusitis (0.430392)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:123953

Yaş: 43; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.875964); Acute rhinosinusitis (0.124002)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.733841); Acute rhinosinusitis (0.265636)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:124228

Yaş: 44; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.876659); Acute rhinosinusitis (0.123288)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.733101); Acute rhinosinusitis (0.266067)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:124334

Yaş: 77; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.864187); Acute rhinosinusitis (0.135746)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.689416); Acute rhinosinusitis (0.309877)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:124371

Yaş: 10; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.829973); Acute rhinosinusitis (0.169994)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.618996); Acute rhinosinusitis (0.380747)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:125027

Yaş: 58; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887719); Acute rhinosinusitis (0.112189)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.766088); Acute rhinosinusitis (0.233641)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:125529

Yaş: 55; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.877366); Acute rhinosinusitis (0.122604)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.734374); Acute rhinosinusitis (0.265158)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_6 | How precisely is the pain located? | 6 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:126849

Yaş: 2; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.926399); Acute rhinosinusitis (0.073596)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.755256); Acute rhinosinusitis (0.244400)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:127303

Yaş: 57; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.887773); Acute rhinosinusitis (0.112212)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.737013); Acute rhinosinusitis (0.262528)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:127694

Yaş: 41; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.901248); Acute rhinosinusitis (0.098735)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.768208); Acute rhinosinusitis (0.231636)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_5 | How precisely is the pain located? | 5 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:128276

Yaş: 33; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.870469); Acute rhinosinusitis (0.129448)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.716348); Acute rhinosinusitis (0.282479)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:129404

Yaş: 60; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.866378); Acute rhinosinusitis (0.133537)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.680188); Acute rhinosinusitis (0.319298)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:129586

Yaş: 28; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.914193); Acute rhinosinusitis (0.085804)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.760767); Acute rhinosinusitis (0.238972)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_5 | How intense is the pain? | 5 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:129782

Yaş: 34; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.894806); Acute rhinosinusitis (0.105170)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.747309); Acute rhinosinusitis (0.252308)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_0 | How fast did the pain appear? | 0 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:130283

Yaş: 20; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.863952); Acute rhinosinusitis (0.135966)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.642879); Acute rhinosinusitis (0.356615)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_4 | How intense is the pain? | 4 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_2 | How precisely is the pain located? | 2 |
| E_59_@_1 | How fast did the pain appear? | 1 |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:130964

Yaş: 9; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.874089); Acute rhinosinusitis (0.125868)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.727962); Acute rhinosinusitis (0.271370)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_6 | How intense is the pain? | 6 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_7 | How precisely is the pain located? | 7 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:131282

Yaş: 18; cinsiyet: F. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.865465); Acute rhinosinusitis (0.134478)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.616479); Acute rhinosinusitis (0.383289)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_3 | How fast did the pain appear? | 3 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_116 | Have you had a cold in the last 2 weeks? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_121 | Do you have a deviated nasal septum? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes / present |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:131737

Yaş: 55; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.863991); Acute rhinosinusitis (0.135903)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.726157); Acute rhinosinusitis (0.272989)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) |
| E_56_@_2 | How intense is the pain? | 2 |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_8 | How precisely is the pain located? | 8 |
| E_59_@_4 | How fast did the pain appear? | 4 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.

### validate:131797

Yaş: 42; cinsiyet: M. Gerçek etiket: Acute rhinosinusitis.

Önceki ilk iki: Chronic rhinosinusitis (0.834281); Acute rhinosinusitis (0.164686)

Ağırlıklı model ilk iki: Chronic rhinosinusitis (0.709637); Acute rhinosinusitis (0.288991)

| Token | Soru | Kayıtlı cevap |
|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes / present |
| E_54_@_V_181 | Characterize your pain: | burning |
| E_54_@_V_192 | Characterize your pain: | sharp |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) |
| E_55_@_V_122 | Do you feel pain somewhere? | nose |
| E_56_@_3 | How intense is the pain? | 3 |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead |
| E_57_@_V_122 | Does the pain radiate to another location? | nose |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) |
| E_58_@_3 | How precisely is the pain located? | 3 |
| E_59_@_2 | How fast did the pain appear? | 2 |
| E_79 | Do you smoke cigarettes? | Yes / present |
| E_103 | Have you lost your sense of smell? | Yes / present |
| E_118 | Have you ever had pneumonia? | Yes / present |
| E_120 | Do you have polyps in your nose? | Yes / present |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes / present |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes / present |
| E_201 | Do you have a cough? | Yes / present |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N |

Skorlar model softmax çıktısıdır, kalibre edilmiş klinik olasılık değildir.
