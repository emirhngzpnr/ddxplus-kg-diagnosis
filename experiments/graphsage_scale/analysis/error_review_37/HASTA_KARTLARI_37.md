# 37 hasta kartı

Yaş/cinsiyet ve bulgular sentetik kaynak kayıtlardan alınmıştır. Skorlar model softmax skorudur; klinik olasılık değildir. Kayıtta olmayan bilgi hayır olarak yorumlanmaz. Soru ve kategori metinleri anlam kaybını önlemek için kaynak İngilizcesiyle verilmiştir.

## 1. validate:9192

Yaş: 8 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.659913 |
| 2 | Acute rhinosinusitis | 0.337891 |
| 3 | Viral pharyngitis | 0.000609 |
| 4 | Pulmonary embolism | 0.000367 |
| 5 | Spontaneous pneumothorax | 0.000341 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_56_@_5 | How intense is the pain? | 5 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_5 | How precisely is the pain located? | 5 | Hayır | Hayır |
| E_59_@_3 | How fast did the pain appear? | 3 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Viral pharyngitis | 0.170061 |
| Cluster headache | 0.153010 |
| Bronchitis | 0.143276 |
| URTI | 0.122844 |
| Acute laryngitis | 0.113008 |
| Acute rhinosinusitis | 0.088584 |
| Chagas | 0.058225 |
| Anemia | 0.058225 |
| Pneumonia | 0.052770 |
| Chronic rhinosinusitis | 0.039997 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 2.3051 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -1.9826 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.3959 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:708966; Jaccard=0.7143; yaş=11, cinsiyet=M. Yalnız bu hastada: E_226, E_55_@_V_32, E_58_@_5. Yalnız eğitim komşusunda: E_103, E_116, E_125, E_55_@_V_125, E_58_@_6.
- Chronic rhinosinusitis: train:730121; Jaccard=0.7407; yaş=17, cinsiyet=F. Yalnız bu hastada: E_56_@_5, E_58_@_5, E_79. Yalnız eğitim komşusunda: E_116, E_54_@_V_192, E_56_@_2, E_58_@_4.

---

## 2. validate:10814

Yaş: 48 | Cinsiyet alanı: F | Gerçek tanı: **Unstable angina** | İlk öneri: **Stable angina**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Stable angina | 0.964941 |
| 2 | Unstable angina | 0.034985 |
| 3 | Spontaneous pneumothorax | 0.000048 |
| 4 | Possible NSTEMI / STEMI | 0.000007 |
| 5 | Epiglottitis | 0.000004 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_183 | Characterize your pain: | heavy | Hayır | Hayır |
| E_54_@_V_198 | Characterize your pain: | exhausting | Hayır | Hayır |
| E_55_@_V_29 | Do you feel pain somewhere? | lower chest | Hayır | Hayır |
| E_55_@_V_101 | Do you feel pain somewhere? | upper chest | Hayır | Hayır |
| E_55_@_V_159 | Do you feel pain somewhere? | breast(R) | Hayır | Hayır |
| E_55_@_V_160 | Do you feel pain somewhere? | breast(L) | Hayır | Hayır |
| E_55_@_V_197 | Do you feel pain somewhere? | epigastric | Hayır | Hayır |
| E_56_@_8 | How intense is the pain? | 8 | Hayır | Hayır |
| E_57_@_V_30 | Does the pain radiate to another location? | biceps(R) | Hayır | Hayır |
| E_57_@_V_31 | Does the pain radiate to another location? | biceps(L) | Hayır | Hayır |
| E_57_@_V_33 | Does the pain radiate to another location? | thyroid cartilage | Hayır | Hayır |
| E_57_@_V_194 | Does the pain radiate to another location? | shoulder(R) | Hayır | Hayır |
| E_57_@_V_195 | Does the pain radiate to another location? | shoulder(L) | Hayır | Hayır |
| E_58_@_3 | How precisely is the pain located? | 3 | Hayır | Hayır |
| E_59_@_6 | How fast did the pain appear? | 6 | Hayır | Hayır |
| E_69 | Do you have diabetes? | Yes | Hayır | Evet |
| E_70 | Are you significantly overweight compared to people of the same height as you? | Yes | Hayır | Evet |
| E_71 | Do you have high cholesterol or do you take medications to treat high cholesterol? | Yes | Hayır | Evet |
| E_105 | Have you ever had a heart attack or do you have angina (chest pain)? | Yes | Hayır | Evet |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_218 | Do you have symptoms that are increased with physical exertion but alleviated with rest? | Yes | Hayır | Hayır |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Unstable angina | 0.324534 |
| Stable angina | 0.289879 |
| Possible NSTEMI / STEMI | 0.237778 |
| Pericarditis | 0.147809 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 2.0460 | Stable angina |
| E_59 | How fast did the pain appear? | -0.5476 | Stable angina |
| E_218 | Do you have symptoms that are increased with physical exertion but alleviated with rest? | 0.5326 | Stable angina |

### Token benzerliğiyle yakın eğitim kayıtları

- Unstable angina: train:329432; Jaccard=0.6667; yaş=28, cinsiyet=M. Yalnız bu hastada: E_57_@_V_195, E_58_@_3. Yalnız eğitim komşusunda: E_104, E_14, E_225, E_50, E_54_@_V_154, E_57_@_V_39, E_58_@_5, E_79.
- Stable angina: train:811331; Jaccard=0.7308; yaş=32, cinsiyet=F. Yalnız bu hastada: E_105, E_55_@_V_160, E_56_@_8. Yalnız eğitim komşusunda: E_143, E_225, E_55_@_V_30, E_56_@_4.

---

## 3. validate:19603

Yaş: 36 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.927682 |
| 2 | Acute rhinosinusitis | 0.067079 |
| 3 | Bronchospasm / acute asthma exacerbation | 0.002617 |
| 4 | Tuberculosis | 0.000829 |
| 5 | Pulmonary neoplasm | 0.000558 |

Kaynak INITIAL_EVIDENCE: E_201 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_56_@_3 | How intense is the pain? | 3 | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_58_@_5 | How precisely is the pain located? | 5 | Hayır | Hayır |
| E_59_@_1 | How fast did the pain appear? | 1 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.304879 |
| Chronic rhinosinusitis | 0.284852 |
| Bronchitis | 0.260582 |
| Cluster headache | 0.149687 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 1.5859 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 1.5133 | Chronic rhinosinusitis |
| E_116 | Have you had a cold in the last 2 weeks? | 1.1523 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:352519; Jaccard=0.6538; yaş=22, cinsiyet=M. Yalnız bu hastada: E_59_@_1. Yalnız eğitim komşusunda: E_209, E_54_@_V_192, E_55_@_V_108, E_55_@_V_109, E_55_@_V_89, E_57_@_V_166, E_57_@_V_167, E_59_@_2.
- Chronic rhinosinusitis: train:75373; Jaccard=0.7200; yaş=65, cinsiyet=M. Yalnız bu hastada: yok. Yalnız eğitim komşusunda: E_181, E_55_@_V_126, E_55_@_V_32, E_55_@_V_89, E_57_@_V_122, E_57_@_V_166, E_57_@_V_25.

---

## 4. validate:20531

Yaş: 46 | Cinsiyet alanı: M | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.544143 |
| 2 | Acute rhinosinusitis | 0.440928 |
| 3 | Larygospasm | 0.007236 |
| 4 | Acute laryngitis | 0.003295 |
| 5 | Bronchospasm / acute asthma exacerbation | 0.002182 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_3 | How intense is the pain? | 3 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_4 | How precisely is the pain located? | 4 | Hayır | Hayır |
| E_59_@_1 | How fast did the pain appear? | 1 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.957081 |
| Cluster headache | 0.042919 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_57 | Does the pain radiate to another location? | -2.7937 | Chronic rhinosinusitis |
| E_55 | Do you feel pain somewhere? | 2.5318 | Acute rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.9245 | Acute rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:744694; Jaccard=0.6429; yaş=23, cinsiyet=F. Yalnız bu hastada: E_56_@_3, E_57_@_V_89, E_58_@_4. Yalnız eğitim komşusunda: E_103, E_201, E_209, E_55_@_V_89, E_56_@_2, E_57_@_V_166, E_58_@_8.
- Chronic rhinosinusitis: train:769111; Jaccard=0.6552; yaş=57, cinsiyet=M. Yalnız bu hastada: E_182, E_55_@_V_108. Yalnız eğitim komşusunda: E_103, E_181, E_201, E_54_@_V_192, E_55_@_V_109, E_55_@_V_32, E_55_@_V_89, E_57_@_V_166.

---

## 5. validate:21467

Yaş: 26 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.712492 |
| 2 | Acute rhinosinusitis | 0.286707 |
| 3 | Stable angina | 0.000193 |
| 4 | Possible NSTEMI / STEMI | 0.000154 |
| 5 | Acute laryngitis | 0.000135 |

Kaynak INITIAL_EVIDENCE: E_182 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_4 | How intense is the pain? | 4 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_5 | How precisely is the pain located? | 5 | Hayır | Hayır |
| E_59_@_1 | How fast did the pain appear? | 1 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.429594 |
| Chronic rhinosinusitis | 0.343911 |
| Acute laryngitis | 0.130167 |
| Cluster headache | 0.096328 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 4.2783 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -3.3147 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.9339 | Acute rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:19151; Jaccard=0.7931; yaş=31, cinsiyet=F. Yalnız bu hastada: E_55_@_V_126, E_56_@_4, E_57_@_V_166, E_57_@_V_25. Yalnız eğitim komşusunda: E_55_@_V_89, E_56_@_5.
- Chronic rhinosinusitis: train:99752; Jaccard=0.7742; yaş=45, cinsiyet=M. Yalnız bu hastada: E_55_@_V_126, E_58_@_5, E_59_@_1. Yalnız eğitim komşusunda: E_201, E_55_@_V_89, E_58_@_4, E_59_@_0.

---

## 6. validate:23745

Yaş: 10 | Cinsiyet alanı: F | Gerçek tanı: **Acute laryngitis** | İlk öneri: **Viral pharyngitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Viral pharyngitis | 0.921750 |
| 2 | Acute laryngitis | 0.062680 |
| 3 | URTI | 0.009848 |
| 4 | Stable angina | 0.002766 |
| 5 | Influenza | 0.002426 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_48 | Do you live with 4 or more people? | Yes | Hayır | Evet |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_161 | Characterize your pain: | sensitive | Hayır | Hayır |
| E_55_@_V_20 | Do you feel pain somewhere? | tonsil(R) | Hayır | Hayır |
| E_55_@_V_148 | Do you feel pain somewhere? | pharynx | Hayır | Hayır |
| E_56_@_6 | How intense is the pain? | 6 | Hayır | Hayır |
| E_57_@_V_123 | Does the pain radiate to another location? | nowhere | Evet | Hayır |
| E_58_@_5 | How precisely is the pain located? | 5 | Hayır | Hayır |
| E_59_@_4 | How fast did the pain appear? | 4 | Hayır | Hayır |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Epiglottitis | 0.487402 |
| Acute laryngitis | 0.276502 |
| Chagas | 0.236096 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | -4.8018 | Viral pharyngitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | -4.2578 | Viral pharyngitis |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | 2.1843 | Viral pharyngitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute laryngitis: train:463178; Jaccard=0.5625; yaş=27, cinsiyet=F. Yalnız bu hastada: E_48, E_59_@_4. Yalnız eğitim komşusunda: E_49, E_54_@_V_181, E_55_@_V_137, E_55_@_V_174, E_59_@_1.
- Viral pharyngitis: train:838404; Jaccard=0.6111; yaş=53, cinsiyet=F. Yalnız bu hastada: yok. Yalnız eğitim komşusunda: E_201, E_41, E_45, E_55_@_V_137, E_55_@_V_21, E_55_@_V_33, E_79.

---

## 7. validate:26821

Yaş: 50 | Cinsiyet alanı: M | Gerçek tanı: **Acute laryngitis** | İlk öneri: **Viral pharyngitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Viral pharyngitis | 0.626611 |
| 2 | Acute laryngitis | 0.358597 |
| 3 | Stable angina | 0.013491 |
| 4 | Chronic rhinosinusitis | 0.000369 |
| 5 | Acute rhinosinusitis | 0.000283 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_20 | Do you feel pain somewhere? | tonsil(R) | Hayır | Hayır |
| E_55_@_V_21 | Do you feel pain somewhere? | tonsil(L) | Hayır | Hayır |
| E_55_@_V_137 | Do you feel pain somewhere? | palace | Hayır | Hayır |
| E_55_@_V_148 | Do you feel pain somewhere? | pharynx | Hayır | Hayır |
| E_55_@_V_163 | Do you feel pain somewhere? | under the jaw | Hayır | Hayır |
| E_56_@_1 | How intense is the pain? | 1 | Hayır | Hayır |
| E_57_@_V_123 | Does the pain radiate to another location? | nowhere | Evet | Hayır |
| E_58_@_4 | How precisely is the pain located? | 4 | Hayır | Hayır |
| E_59_@_2 | How fast did the pain appear? | 2 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Bronchitis | 0.247261 |
| Acute laryngitis | 0.169737 |
| Tuberculosis | 0.162322 |
| Viral pharyngitis | 0.152459 |
| Possible NSTEMI / STEMI | 0.138736 |
| Unstable angina | 0.129485 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | 3.2341 | Acute laryngitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | -2.3940 | Viral pharyngitis |
| E_57 | Does the pain radiate to another location? | 2.3791 | Acute laryngitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute laryngitis: train:22828; Jaccard=0.8235; yaş=29, cinsiyet=M. Yalnız bu hastada: E_56_@_1. Yalnız eğitim komşusunda: E_48, E_56_@_4.
- Viral pharyngitis: train:455800; Jaccard=0.6842; yaş=23, cinsiyet=F. Yalnız bu hastada: E_55_@_V_21, E_56_@_1. Yalnız eğitim komşusunda: E_181, E_41, E_49, E_56_@_9.

---

## 8. validate:27418

Yaş: 53 | Cinsiyet alanı: M | Gerçek tanı: **Acute laryngitis** | İlk öneri: **Viral pharyngitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Viral pharyngitis | 0.943671 |
| 2 | Acute laryngitis | 0.055079 |
| 3 | Stable angina | 0.000995 |
| 4 | Influenza | 0.000117 |
| 5 | URTI | 0.000069 |

Kaynak INITIAL_EVIDENCE: E_91 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_48 | Do you live with 4 or more people? | Yes | Hayır | Evet |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_161 | Characterize your pain: | sensitive | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_21 | Do you feel pain somewhere? | tonsil(L) | Hayır | Hayır |
| E_55_@_V_33 | Do you feel pain somewhere? | thyroid cartilage | Hayır | Hayır |
| E_55_@_V_137 | Do you feel pain somewhere? | palace | Hayır | Hayır |
| E_55_@_V_148 | Do you feel pain somewhere? | pharynx | Hayır | Hayır |
| E_56_@_5 | How intense is the pain? | 5 | Hayır | Hayır |
| E_57_@_V_123 | Does the pain radiate to another location? | nowhere | Evet | Hayır |
| E_58_@_8 | How precisely is the pain located? | 8 | Hayır | Hayır |
| E_59_@_4 | How fast did the pain appear? | 4 | Hayır | Hayır |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Possible NSTEMI / STEMI | 0.384505 |
| Acute laryngitis | 0.198697 |
| Unstable angina | 0.187454 |
| Stable angina | 0.131913 |
| Viral pharyngitis | 0.097430 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 3.4524 | URTI |
| E_204 | Have you traveled out of the country in the last 4 weeks? | -3.3184 | Viral pharyngitis |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | -2.4133 | Viral pharyngitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute laryngitis: train:481326; Jaccard=0.6667; yaş=47, cinsiyet=F. Yalnız bu hastada: E_54_@_V_181, E_59_@_4. Yalnız eğitim komşusunda: E_116, E_212, E_59_@_1, E_79.
- Viral pharyngitis: train:422631; Jaccard=0.7368; yaş=36, cinsiyet=M. Yalnız bu hastada: yok. Yalnız eğitim komşusunda: E_181, E_227, E_41, E_49, E_79.

---

## 9. validate:28901

Yaş: 77 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.523031 |
| 2 | Acute rhinosinusitis | 0.475301 |
| 3 | Possible NSTEMI / STEMI | 0.000773 |
| 4 | Viral pharyngitis | 0.000241 |
| 5 | Stable angina | 0.000210 |

Kaynak INITIAL_EVIDENCE: E_182 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_5 | How intense is the pain? | 5 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_5 | How precisely is the pain located? | 5 | Hayır | Hayır |
| E_59_@_3 | How fast did the pain appear? | 3 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.278255 |
| Chronic rhinosinusitis | 0.222757 |
| Cluster headache | 0.167644 |
| Chagas | 0.102845 |
| Anemia | 0.102845 |
| Acute laryngitis | 0.084311 |
| Viral pharyngitis | 0.041342 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 4.2734 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -2.6413 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 1.0053 | Acute rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:344820; Jaccard=0.7143; yaş=53, cinsiyet=F. Yalnız bu hastada: E_55_@_V_126, E_58_@_5, E_59_@_3. Yalnız eğitim komşusunda: E_201, E_209, E_55_@_V_125, E_58_@_6, E_59_@_5.
- Chronic rhinosinusitis: train:499193; Jaccard=0.7857; yaş=50, cinsiyet=M. Yalnız bu hastada: E_56_@_5. Yalnız eğitim komşusunda: E_116, E_125, E_201, E_54_@_V_181, E_56_@_1.

---

## 10. validate:30586

Yaş: 38 | Cinsiyet alanı: M | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.939137 |
| 2 | Acute rhinosinusitis | 0.059606 |
| 3 | Pulmonary neoplasm | 0.000517 |
| 4 | Tuberculosis | 0.000209 |
| 5 | Bronchiolitis | 0.000208 |

Kaynak INITIAL_EVIDENCE: E_201 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_56_@_2 | How intense is the pain? | 2 | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_58_@_5 | How precisely is the pain located? | 5 | Hayır | Hayır |
| E_59_@_0 | How fast did the pain appear? | 0 | Evet | Hayır |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes | Hayır | Hayır |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Bronchitis | 0.225502 |
| Acute laryngitis | 0.160244 |
| Viral pharyngitis | 0.143933 |
| Chronic rhinosinusitis | 0.136421 |
| Cluster headache | 0.105698 |
| Chagas | 0.082562 |
| Anemia | 0.082562 |
| Acute rhinosinusitis | 0.063077 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 2.9272 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -1.1665 | Chronic rhinosinusitis |
| E_116 | Have you had a cold in the last 2 weeks? | 0.7161 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:376544; Jaccard=0.7500; yaş=21, cinsiyet=F. Yalnız bu hastada: E_56_@_2, E_59_@_0. Yalnız eğitim komşusunda: E_124, E_56_@_3, E_57_@_V_166, E_59_@_6, E_79.
- Chronic rhinosinusitis: train:67711; Jaccard=0.7308; yaş=60, cinsiyet=M. Yalnız bu hastada: E_116, E_121, E_54_@_V_192, E_58_@_5. Yalnız eğitim komşusunda: E_57_@_V_166, E_58_@_7, E_79.

---

## 11. validate:31280

Yaş: 35 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.518999 |
| 2 | Acute rhinosinusitis | 0.414891 |
| 3 | Larygospasm | 0.043448 |
| 4 | Bronchiolitis | 0.013731 |
| 5 | Acute laryngitis | 0.003230 |

Kaynak INITIAL_EVIDENCE: E_201 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_56_@_7 | How intense is the pain? | 7 | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_58_@_2 | How precisely is the pain located? | 2 | Hayır | Hayır |
| E_59_@_2 | How fast did the pain appear? | 2 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.264842 |
| Bronchitis | 0.247356 |
| Chronic rhinosinusitis | 0.171375 |
| Cluster headache | 0.142090 |
| Chagas | 0.087168 |
| Anemia | 0.087168 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 5.3261 | Acute rhinosinusitis |
| E_56 | How intense is the pain? | -2.7719 | Chronic rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -1.4250 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:218571; Jaccard=0.6786; yaş=44, cinsiyet=F. Yalnız bu hastada: E_55_@_V_125, E_56_@_7, E_79. Yalnız eğitim komşusunda: E_118, E_120, E_209, E_55_@_V_126, E_56_@_2, E_57_@_V_167.
- Chronic rhinosinusitis: train:205363; Jaccard=0.6786; yaş=32, cinsiyet=F. Yalnız bu hastada: E_56_@_7, E_57_@_V_166, E_58_@_2. Yalnız eğitim komşusunda: E_103, E_118, E_120, E_56_@_1, E_57_@_V_89, E_58_@_3.

---

## 12. validate:33120

Yaş: 68 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.740556 |
| 2 | Acute rhinosinusitis | 0.258366 |
| 3 | Pulmonary neoplasm | 0.000327 |
| 4 | Tuberculosis | 0.000228 |
| 5 | Bronchiolitis | 0.000161 |

Kaynak INITIAL_EVIDENCE: E_201 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_56_@_6 | How intense is the pain? | 6 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_2 | How precisely is the pain located? | 2 | Hayır | Hayır |
| E_59_@_4 | How fast did the pain appear? | 4 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Viral pharyngitis | 0.179535 |
| Cluster headache | 0.161534 |
| Bronchitis | 0.151258 |
| URTI | 0.129688 |
| Acute laryngitis | 0.119304 |
| Acute rhinosinusitis | 0.093519 |
| Chagas | 0.061469 |
| Anemia | 0.061469 |
| Chronic rhinosinusitis | 0.042225 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 3.6900 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -2.3860 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.8103 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:632441; Jaccard=0.8462; yaş=60, cinsiyet=M. Yalnız bu hastada: E_57_@_V_25, E_79. Yalnız eğitim komşusunda: E_103, E_57_@_V_122.
- Chronic rhinosinusitis: train:642005; Jaccard=0.8148; yaş=28, cinsiyet=M. Yalnız bu hastada: E_181, E_79. Yalnız eğitim komşusunda: E_103, E_182, E_54_@_V_181.

---

## 13. validate:35270

Yaş: 26 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.892876 |
| 2 | Acute rhinosinusitis | 0.106648 |
| 3 | Pulmonary neoplasm | 0.000192 |
| 4 | Bronchiolitis | 0.000168 |
| 5 | Tuberculosis | 0.000055 |

Kaynak INITIAL_EVIDENCE: E_103 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_5 | How intense is the pain? | 5 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_58_@_8 | How precisely is the pain located? | 8 | Hayır | Hayır |
| E_59_@_2 | How fast did the pain appear? | 2 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Chronic rhinosinusitis | 0.195443 |
| Bronchitis | 0.183201 |
| Acute rhinosinusitis | 0.174459 |
| Cluster headache | 0.157311 |
| URTI | 0.148662 |
| Chagas | 0.070462 |
| Anemia | 0.070462 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 3.9293 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -1.4682 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.8847 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:1011381; Jaccard=0.7500; yaş=38, cinsiyet=M. Yalnız bu hastada: E_116, E_125, E_56_@_5, E_57_@_V_166, E_58_@_8. Yalnız eğitim komşusunda: E_56_@_2, E_58_@_5.
- Chronic rhinosinusitis: train:922403; Jaccard=0.7857; yaş=27, cinsiyet=F. Yalnız bu hastada: E_103, E_116, E_55_@_V_89, E_59_@_2. Yalnız eğitim komşusunda: E_55_@_V_125, E_59_@_0.

---

## 14. validate:38947

Yaş: 71 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.786763 |
| 2 | Acute rhinosinusitis | 0.210046 |
| 3 | Tuberculosis | 0.001060 |
| 4 | Spontaneous rib fracture | 0.001041 |
| 5 | Spontaneous pneumothorax | 0.000272 |

Kaynak INITIAL_EVIDENCE: E_201 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_4 | How intense is the pain? | 4 | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_58_@_7 | How precisely is the pain located? | 7 | Hayır | Hayır |
| E_59_@_1 | How fast did the pain appear? | 1 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes | Hayır | Hayır |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Bronchitis | 0.412210 |
| Chronic rhinosinusitis | 0.240023 |
| Cluster headache | 0.236788 |
| Acute rhinosinusitis | 0.110979 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 3.0341 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -1.6374 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.8044 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:736746; Jaccard=0.6667; yaş=46, cinsiyet=F. Yalnız bu hastada: E_226, E_56_@_4, E_57_@_V_122, E_58_@_7. Yalnız eğitim komşusunda: E_121, E_54_@_V_181, E_55_@_V_89, E_56_@_8, E_58_@_5.
- Chronic rhinosinusitis: train:390117; Jaccard=0.6786; yaş=55, cinsiyet=F. Yalnız bu hastada: E_182, E_54_@_V_192, E_55_@_V_109. Yalnız eğitim komşusunda: E_121, E_125, E_54_@_V_181, E_55_@_V_122, E_55_@_V_89, E_57_@_V_167.

---

## 15. validate:42700

Yaş: 78 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.503199 |
| 2 | Acute rhinosinusitis | 0.495647 |
| 3 | Tuberculosis | 0.000508 |
| 4 | Possible NSTEMI / STEMI | 0.000181 |
| 5 | Bronchiolitis | 0.000112 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_7 | How intense is the pain? | 7 | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_8 | How precisely is the pain located? | 8 | Hayır | Hayır |
| E_59_@_1 | How fast did the pain appear? | 1 | Hayır | Hayır |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.201612 |
| Chronic rhinosinusitis | 0.188368 |
| Bronchitis | 0.165858 |
| Acute laryngitis | 0.117861 |
| Viral pharyngitis | 0.105864 |
| Cluster headache | 0.098986 |
| Chagas | 0.060725 |
| Anemia | 0.060725 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 5.0291 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -3.1034 | Chronic rhinosinusitis |
| E_56 | How intense is the pain? | -2.5220 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:311934; Jaccard=0.7333; yaş=81, cinsiyet=F. Yalnız bu hastada: E_55_@_V_32, E_58_@_8. Yalnız eğitim komşusunda: E_124, E_209, E_55_@_V_122, E_57_@_V_25, E_58_@_7, E_79.
- Chronic rhinosinusitis: train:810605; Jaccard=0.7500; yaş=27, cinsiyet=F. Yalnız bu hastada: E_54_@_V_192, E_55_@_V_126, E_56_@_7. Yalnız eğitim komşusunda: E_121, E_124, E_55_@_V_122, E_56_@_2.

---

## 16. validate:46992

Yaş: 10 | Cinsiyet alanı: M | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.921188 |
| 2 | Acute rhinosinusitis | 0.077423 |
| 3 | Larygospasm | 0.000515 |
| 4 | Pulmonary neoplasm | 0.000222 |
| 5 | Bronchiolitis | 0.000220 |

Kaynak INITIAL_EVIDENCE: E_201 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_56_@_7 | How intense is the pain? | 7 | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_4 | How precisely is the pain located? | 4 | Hayır | Hayır |
| E_59_@_1 | How fast did the pain appear? | 1 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Bronchitis | 0.225502 |
| Acute laryngitis | 0.160244 |
| Viral pharyngitis | 0.143933 |
| Chronic rhinosinusitis | 0.136421 |
| Cluster headache | 0.105698 |
| Chagas | 0.082562 |
| Anemia | 0.082562 |
| Acute rhinosinusitis | 0.063077 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 3.9709 | Acute rhinosinusitis |
| E_56 | How intense is the pain? | -1.3686 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 1.0298 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:646397; Jaccard=0.7778; yaş=58, cinsiyet=F. Yalnız bu hastada: E_56_@_7, E_58_@_4. Yalnız eğitim komşusunda: E_54_@_V_192, E_56_@_6, E_57_@_V_89, E_58_@_5.
- Chronic rhinosinusitis: train:188749; Jaccard=0.7778; yaş=13, cinsiyet=M. Yalnız bu hastada: E_56_@_7, E_58_@_4. Yalnız eğitim komşusunda: E_182, E_56_@_6, E_57_@_V_122, E_58_@_5.

---

## 17. validate:49841

Yaş: 59 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.628864 |
| 2 | Acute rhinosinusitis | 0.365666 |
| 3 | Acute laryngitis | 0.003069 |
| 4 | Stable angina | 0.000804 |
| 5 | Possible NSTEMI / STEMI | 0.000522 |

Kaynak INITIAL_EVIDENCE: E_182 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_3 | How intense is the pain? | 3 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_6 | How precisely is the pain located? | 6 | Hayır | Hayır |
| E_59_@_4 | How fast did the pain appear? | 4 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.290255 |
| Chronic rhinosinusitis | 0.232363 |
| Cluster headache | 0.174874 |
| Chagas | 0.107280 |
| Anemia | 0.107280 |
| Acute laryngitis | 0.087947 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 4.1255 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -3.1406 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.7513 | Acute rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:340617; Jaccard=0.7143; yaş=81, cinsiyet=F. Yalnız bu hastada: E_116, E_54_@_V_181, E_55_@_V_126, E_57_@_V_25. Yalnız eğitim komşusunda: E_209, E_226, E_55_@_V_122, E_91.
- Chronic rhinosinusitis: train:131383; Jaccard=0.7333; yaş=11, cinsiyet=F. Yalnız bu hastada: E_56_@_3, E_58_@_6. Yalnız eğitim komşusunda: E_118, E_120, E_181, E_201, E_56_@_2, E_58_@_2.

---

## 18. validate:51906

Yaş: 17 | Cinsiyet alanı: M | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.843067 |
| 2 | Acute rhinosinusitis | 0.156127 |
| 3 | Acute laryngitis | 0.000181 |
| 4 | Pulmonary neoplasm | 0.000153 |
| 5 | Bronchiolitis | 0.000131 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_56_@_3 | How intense is the pain? | 3 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_58_@_2 | How precisely is the pain located? | 2 | Hayır | Hayır |
| E_59_@_0 | How fast did the pain appear? | 0 | Evet | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.205988 |
| Chronic rhinosinusitis | 0.192457 |
| Bronchitis | 0.169458 |
| Acute laryngitis | 0.120419 |
| Viral pharyngitis | 0.108162 |
| Cluster headache | 0.079429 |
| Chagas | 0.062043 |
| Anemia | 0.062043 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 3.5600 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -2.6700 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.8252 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:267050; Jaccard=0.7931; yaş=82, cinsiyet=M. Yalnız bu hastada: E_118, E_55_@_V_89, E_58_@_2. Yalnız eğitim komşusunda: E_55_@_V_122, E_57_@_V_167, E_58_@_3.
- Chronic rhinosinusitis: train:940387; Jaccard=0.8000; yaş=31, cinsiyet=M. Yalnız bu hastada: E_116, E_59_@_0. Yalnız eğitim komşusunda: E_181, E_226, E_57_@_V_167, E_59_@_1.

---

## 19. validate:51965

Yaş: 73 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.818783 |
| 2 | Acute rhinosinusitis | 0.178172 |
| 3 | Tuberculosis | 0.000662 |
| 4 | Pulmonary neoplasm | 0.000566 |
| 5 | Bronchiolitis | 0.000474 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_56_@_5 | How intense is the pain? | 5 | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_6 | How precisely is the pain located? | 6 | Hayır | Hayır |
| E_59_@_2 | How fast did the pain appear? | 2 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.264842 |
| Bronchitis | 0.247356 |
| Chronic rhinosinusitis | 0.171375 |
| Cluster headache | 0.142090 |
| Chagas | 0.087168 |
| Anemia | 0.087168 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 3.5354 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -1.6662 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.9543 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:251807; Jaccard=0.7692; yaş=6, cinsiyet=F. Yalnız bu hastada: E_56_@_5. Yalnız eğitim komşusunda: E_226, E_55_@_V_108, E_56_@_6, E_57_@_V_25, E_57_@_V_89.
- Chronic rhinosinusitis: train:8041; Jaccard=0.6667; yaş=96, cinsiyet=F. Yalnız bu hastada: E_182, E_201, E_58_@_6. Yalnız eğitim komşusunda: E_103, E_181, E_226, E_55_@_V_108, E_57_@_V_89, E_58_@_4.

---

## 20. validate:57017

Yaş: 59 | Cinsiyet alanı: F | Gerçek tanı: **Acute laryngitis** | İlk öneri: **Viral pharyngitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Viral pharyngitis | 0.888814 |
| 2 | Acute laryngitis | 0.093912 |
| 3 | Stable angina | 0.014323 |
| 4 | Acute rhinosinusitis | 0.001340 |
| 5 | Chronic rhinosinusitis | 0.000655 |

Kaynak INITIAL_EVIDENCE: E_91 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_161 | Characterize your pain: | sensitive | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_20 | Do you feel pain somewhere? | tonsil(R) | Hayır | Hayır |
| E_55_@_V_21 | Do you feel pain somewhere? | tonsil(L) | Hayır | Hayır |
| E_55_@_V_137 | Do you feel pain somewhere? | palace | Hayır | Hayır |
| E_55_@_V_148 | Do you feel pain somewhere? | pharynx | Hayır | Hayır |
| E_55_@_V_163 | Do you feel pain somewhere? | under the jaw | Hayır | Hayır |
| E_56_@_5 | How intense is the pain? | 5 | Hayır | Hayır |
| E_57_@_V_123 | Does the pain radiate to another location? | nowhere | Evet | Hayır |
| E_58_@_5 | How precisely is the pain located? | 5 | Hayır | Hayır |
| E_59_@_4 | How fast did the pain appear? | 4 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Bronchitis | 0.247261 |
| Acute laryngitis | 0.169737 |
| Tuberculosis | 0.162322 |
| Viral pharyngitis | 0.152459 |
| Possible NSTEMI / STEMI | 0.138736 |
| Unstable angina | 0.129485 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_204 | Have you traveled out of the country in the last 4 weeks? | -2.3475 | Viral pharyngitis |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | 1.8877 | Viral pharyngitis |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | -1.6425 | Viral pharyngitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute laryngitis: train:847867; Jaccard=0.7778; yaş=62, cinsiyet=M. Yalnız bu hastada: E_55_@_V_148, E_56_@_5. Yalnız eğitim komşusunda: E_48, E_56_@_1.
- Viral pharyngitis: train:999462; Jaccard=0.7368; yaş=40, cinsiyet=F. Yalnız bu hastada: E_55_@_V_137, E_59_@_4. Yalnız eğitim komşusunda: E_181, E_41, E_59_@_2.

---

## 21. validate:60589

Yaş: 20 | Cinsiyet alanı: M | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.754150 |
| 2 | Acute rhinosinusitis | 0.244586 |
| 3 | Spontaneous rib fracture | 0.000219 |
| 4 | Bronchiolitis | 0.000193 |
| 5 | Tuberculosis | 0.000188 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_56_@_6 | How intense is the pain? | 6 | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_8 | How precisely is the pain located? | 8 | Hayır | Hayır |
| E_59_@_2 | How fast did the pain appear? | 2 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Viral pharyngitis | 0.172666 |
| Chronic rhinosinusitis | 0.163975 |
| Acute rhinosinusitis | 0.146369 |
| Bronchitis | 0.145471 |
| Cluster headache | 0.128558 |
| URTI | 0.124726 |
| Chagas | 0.059117 |
| Anemia | 0.059117 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 3.2117 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -1.8097 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.5449 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:593238; Jaccard=0.7667; yaş=8, cinsiyet=M. Yalnız bu hastada: E_58_@_8, E_59_@_2. Yalnız eğitim komşusunda: E_118, E_182, E_57_@_V_25, E_58_@_3, E_59_@_6.
- Chronic rhinosinusitis: train:366447; Jaccard=0.8519; yaş=23, cinsiyet=F. Yalnız bu hastada: E_103, E_58_@_8. Yalnız eğitim komşusunda: E_118, E_58_@_3.

---

## 22. validate:71761

Yaş: 3 | Cinsiyet alanı: M | Gerçek tanı: **Epiglottitis** | İlk öneri: **Acute laryngitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Acute laryngitis | 0.859998 |
| 2 | Epiglottitis | 0.139336 |
| 3 | Cluster headache | 0.000403 |
| 4 | Stable angina | 0.000154 |
| 5 | Bronchiolitis | 0.000063 |

Kaynak INITIAL_EVIDENCE: E_194 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_20 | Do you feel pain somewhere? | tonsil(R) | Hayır | Hayır |
| E_55_@_V_21 | Do you feel pain somewhere? | tonsil(L) | Hayır | Hayır |
| E_55_@_V_26 | Do you feel pain somewhere? | back of the neck | Hayır | Hayır |
| E_55_@_V_137 | Do you feel pain somewhere? | palace | Hayır | Hayır |
| E_55_@_V_148 | Do you feel pain somewhere? | pharynx | Hayır | Hayır |
| E_56_@_5 | How intense is the pain? | 5 | Hayır | Hayır |
| E_57_@_V_123 | Does the pain radiate to another location? | nowhere | Evet | Hayır |
| E_58_@_7 | How precisely is the pain located? | 7 | Hayır | Hayır |
| E_59_@_3 | How fast did the pain appear? | 3 | Hayır | Hayır |
| E_66 | Are you experiencing shortness of breath or difficulty breathing in a significant way? | Yes | Hayır | Hayır |
| E_78 | Do you drink alcohol excessively or do you have an addiction to alcohol? | Yes | Hayır | Evet |
| E_194 | Have you noticed a high pitched sound when breathing in? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_212 | Have you noticed that the tone of your voice has become deeper, softer or hoarse? | Yes | Hayır | Hayır |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Croup | 0.114897 |
| Epiglottitis | 0.100395 |
| Larygospasm | 0.085583 |
| Pulmonary embolism | 0.085583 |
| Anaphylaxis | 0.080165 |
| Guillain-Barré syndrome | 0.073276 |
| Atrial fibrillation | 0.069992 |
| Myocarditis | 0.069122 |
| Acute laryngitis | 0.068851 |
| Acute dystonic reactions | 0.051602 |
| Anemia | 0.051602 |
| Chagas | 0.049011 |
| Scombroid food poisoning | 0.032641 |
| PSVT | 0.027564 |
| SLE | 0.023889 |
| Viral pharyngitis | 0.015829 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 7.9109 | Epiglottitis |
| E_194 | Have you noticed a high pitched sound when breathing in? | -3.8160 | Acute laryngitis |
| E_54 | Characterize your pain: | -3.7900 | Acute laryngitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Epiglottitis: train:752256; Jaccard=0.7500; yaş=6, cinsiyet=M. Yalnız bu hastada: E_194. Yalnız eğitim komşusunda: E_54_@_V_179, E_65, E_69, E_91.
- Acute laryngitis: train:744730; Jaccard=0.4762; yaş=50, cinsiyet=M. Yalnız bu hastada: E_194, E_54_@_V_192, E_55_@_V_26, E_56_@_5, E_66, E_78. Yalnız eğitim komşusunda: E_116, E_201, E_54_@_V_161, E_55_@_V_163, E_56_@_4.

---

## 23. validate:74935

Yaş: 58 | Cinsiyet alanı: M | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.639126 |
| 2 | Acute rhinosinusitis | 0.359907 |
| 3 | Possible NSTEMI / STEMI | 0.000166 |
| 4 | Tuberculosis | 0.000153 |
| 5 | Viral pharyngitis | 0.000152 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_56_@_5 | How intense is the pain? | 5 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_6 | How precisely is the pain located? | 6 | Hayır | Hayır |
| E_59_@_2 | How fast did the pain appear? | 2 | Hayır | Hayır |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.205988 |
| Chronic rhinosinusitis | 0.192457 |
| Bronchitis | 0.169458 |
| Acute laryngitis | 0.120419 |
| Viral pharyngitis | 0.108162 |
| Cluster headache | 0.079429 |
| Chagas | 0.062043 |
| Anemia | 0.062043 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 3.5406 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -3.5031 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.8607 | Acute rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:196787; Jaccard=0.7143; yaş=69, cinsiyet=M. Yalnız bu hastada: E_125, E_55_@_V_125, E_57_@_V_25. Yalnız eğitim komşusunda: E_118, E_181, E_226, E_55_@_V_108, E_79.
- Chronic rhinosinusitis: train:834202; Jaccard=0.8148; yaş=10, cinsiyet=M. Yalnız bu hastada: E_55_@_V_125. Yalnız eğitim komşusunda: E_118, E_181, E_226, E_55_@_V_108.

---

## 24. validate:86231

Yaş: 14 | Cinsiyet alanı: M | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.819790 |
| 2 | Acute rhinosinusitis | 0.179121 |
| 3 | Tuberculosis | 0.000400 |
| 4 | Pulmonary neoplasm | 0.000174 |
| 5 | Possible NSTEMI / STEMI | 0.000143 |

Kaynak INITIAL_EVIDENCE: E_201 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_4 | How intense is the pain? | 4 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_3 | How precisely is the pain located? | 3 | Hayır | Hayır |
| E_59_@_2 | How fast did the pain appear? | 2 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.235170 |
| Chronic rhinosinusitis | 0.219721 |
| Bronchitis | 0.193465 |
| Acute laryngitis | 0.137478 |
| Viral pharyngitis | 0.123484 |
| Cluster headache | 0.090682 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 4.3105 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -2.5131 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.8499 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:696131; Jaccard=0.7000; yaş=69, cinsiyet=M. Yalnız bu hastada: E_55_@_V_109, E_55_@_V_125, E_57_@_V_166, E_58_@_3. Yalnız eğitim komşusunda: E_226, E_54_@_V_181, E_55_@_V_108, E_58_@_5, E_91.
- Chronic rhinosinusitis: train:53625; Jaccard=0.7241; yaş=34, cinsiyet=M. Yalnız bu hastada: E_121, E_55_@_V_122, E_56_@_4, E_79. Yalnız eğitim komşusunda: E_181, E_226, E_55_@_V_108, E_56_@_2.

---

## 25. validate:90071

Yaş: 38 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.742559 |
| 2 | Acute rhinosinusitis | 0.255673 |
| 3 | Acute laryngitis | 0.000638 |
| 4 | Stable angina | 0.000543 |
| 5 | Pulmonary neoplasm | 0.000115 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_56_@_3 | How intense is the pain? | 3 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_58_@_4 | How precisely is the pain located? | 4 | Hayır | Hayır |
| E_59_@_2 | How fast did the pain appear? | 2 | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.365562 |
| Cluster headache | 0.299774 |
| Anemia | 0.183903 |
| Acute laryngitis | 0.150761 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 4.5739 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -2.5939 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.8930 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:631528; Jaccard=0.7778; yaş=19, cinsiyet=F. Yalnız bu hastada: E_58_@_4. Yalnız eğitim komşusunda: E_103, E_201, E_57_@_V_167, E_58_@_7, E_79.
- Chronic rhinosinusitis: train:364349; Jaccard=0.7407; yaş=5, cinsiyet=M. Yalnız bu hastada: E_56_@_3, E_59_@_2. Yalnız eğitim komşusunda: E_103, E_121, E_56_@_2, E_59_@_3, E_79.

---

## 26. validate:92769

Yaş: 100 | Cinsiyet alanı: M | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.531605 |
| 2 | Acute rhinosinusitis | 0.467497 |
| 3 | Larygospasm | 0.000306 |
| 4 | Acute laryngitis | 0.000161 |
| 5 | Bronchiolitis | 0.000128 |

Kaynak INITIAL_EVIDENCE: E_201 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_4 | How intense is the pain? | 4 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_58_@_8 | How precisely is the pain located? | 8 | Hayır | Hayır |
| E_59_@_3 | How fast did the pain appear? | 3 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.206685 |
| Bronchitis | 0.185802 |
| Chronic rhinosinusitis | 0.133743 |
| Acute laryngitis | 0.132033 |
| Viral pharyngitis | 0.118593 |
| Cluster headache | 0.087090 |
| Chagas | 0.068027 |
| Anemia | 0.068027 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_57 | Does the pain radiate to another location? | -3.8296 | Chronic rhinosinusitis |
| E_55 | Do you feel pain somewhere? | 2.5155 | Acute rhinosinusitis |
| E_201 | Do you have a cough? | 0.8512 | Acute rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:720855; Jaccard=0.7143; yaş=42, cinsiyet=F. Yalnız bu hastada: E_125, E_54_@_V_181, E_55_@_V_89, E_58_@_8. Yalnız eğitim komşusunda: E_103, E_118, E_57_@_V_167, E_58_@_4.
- Chronic rhinosinusitis: train:917069; Jaccard=0.7241; yaş=24, cinsiyet=F. Yalnız bu hastada: E_54_@_V_181, E_55_@_V_126, E_56_@_4. Yalnız eğitim komşusunda: E_118, E_55_@_V_108, E_55_@_V_122, E_56_@_6, E_57_@_V_167.

---

## 27. validate:95279

Yaş: 56 | Cinsiyet alanı: M | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.924084 |
| 2 | Acute rhinosinusitis | 0.072618 |
| 3 | Bronchiolitis | 0.002000 |
| 4 | Pulmonary neoplasm | 0.000927 |
| 5 | Allergic sinusitis | 0.000116 |

Kaynak INITIAL_EVIDENCE: E_181 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_3 | How intense is the pain? | 3 | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_7 | How precisely is the pain located? | 7 | Hayır | Hayır |
| E_59_@_1 | How fast did the pain appear? | 1 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Bronchitis | 0.285940 |
| Cluster headache | 0.239160 |
| URTI | 0.232032 |
| Acute rhinosinusitis | 0.167321 |
| Chronic rhinosinusitis | 0.075547 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 2.8858 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -1.2928 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.5595 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:612690; Jaccard=0.6296; yaş=24, cinsiyet=F. Yalnız bu hastada: E_55_@_V_109, E_56_@_3, E_57_@_V_167, E_59_@_1. Yalnız eğitim komşusunda: E_226, E_54_@_V_181, E_56_@_5, E_57_@_V_166, E_57_@_V_89, E_59_@_5.
- Chronic rhinosinusitis: train:178184; Jaccard=0.6923; yaş=65, cinsiyet=F. Yalnız bu hastada: E_55_@_V_109, E_56_@_3, E_59_@_1. Yalnız eğitim komşusunda: E_54_@_V_181, E_55_@_V_125, E_55_@_V_89, E_56_@_6, E_59_@_4.

---

## 28. validate:95484

Yaş: 77 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.897377 |
| 2 | Acute rhinosinusitis | 0.101451 |
| 3 | Larygospasm | 0.000243 |
| 4 | Acute laryngitis | 0.000240 |
| 5 | Bronchiolitis | 0.000185 |

Kaynak INITIAL_EVIDENCE: E_182 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_56_@_3 | How intense is the pain? | 3 | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_5 | How precisely is the pain located? | 5 | Hayır | Hayır |
| E_59_@_2 | How fast did the pain appear? | 2 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_116 | Have you had a cold in the last 2 weeks? | Yes | Hayır | Evet |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.429594 |
| Chronic rhinosinusitis | 0.343911 |
| Acute laryngitis | 0.130167 |
| Cluster headache | 0.096328 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 5.2966 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -1.8300 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 1.1641 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:352519; Jaccard=0.7500; yaş=22, cinsiyet=M. Yalnız bu hastada: E_124, E_125, E_55_@_V_32. Yalnız eğitim komşusunda: E_120, E_201, E_209, E_55_@_V_89.
- Chronic rhinosinusitis: train:163357; Jaccard=0.7407; yaş=64, cinsiyet=F. Yalnız bu hastada: E_121, E_57_@_V_167, E_57_@_V_89, E_58_@_5. Yalnız eğitim komşusunda: E_120, E_57_@_V_122, E_58_@_4.

---

## 29. validate:96853

Yaş: 44 | Cinsiyet alanı: M | Gerçek tanı: **Unstable angina** | İlk öneri: **Stable angina**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Stable angina | 0.980519 |
| 2 | Unstable angina | 0.019331 |
| 3 | Spontaneous pneumothorax | 0.000113 |
| 4 | Possible NSTEMI / STEMI | 0.000011 |
| 5 | Bronchiolitis | 0.000010 |

Kaynak INITIAL_EVIDENCE: E_66 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_154 | Characterize your pain: | tedious | Hayır | Hayır |
| E_54_@_V_183 | Characterize your pain: | heavy | Hayır | Hayır |
| E_55_@_V_29 | Do you feel pain somewhere? | lower chest | Hayır | Hayır |
| E_55_@_V_55 | Do you feel pain somewhere? | side of the chest(R) | Hayır | Hayır |
| E_55_@_V_159 | Do you feel pain somewhere? | breast(R) | Hayır | Hayır |
| E_55_@_V_160 | Do you feel pain somewhere? | breast(L) | Hayır | Hayır |
| E_55_@_V_197 | Do you feel pain somewhere? | epigastric | Hayır | Hayır |
| E_56_@_8 | How intense is the pain? | 8 | Hayır | Hayır |
| E_57_@_V_30 | Does the pain radiate to another location? | biceps(R) | Hayır | Hayır |
| E_57_@_V_31 | Does the pain radiate to another location? | biceps(L) | Hayır | Hayır |
| E_57_@_V_33 | Does the pain radiate to another location? | thyroid cartilage | Hayır | Hayır |
| E_57_@_V_39 | Does the pain radiate to another location? | thoracic spine | Hayır | Hayır |
| E_57_@_V_194 | Does the pain radiate to another location? | shoulder(R) | Hayır | Hayır |
| E_58_@_6 | How precisely is the pain located? | 6 | Hayır | Hayır |
| E_59_@_3 | How fast did the pain appear? | 3 | Hayır | Hayır |
| E_66 | Are you experiencing shortness of breath or difficulty breathing in a significant way? | Yes | Hayır | Hayır |
| E_70 | Are you significantly overweight compared to people of the same height as you? | Yes | Hayır | Evet |
| E_71 | Do you have high cholesterol or do you take medications to treat high cholesterol? | Yes | Hayır | Evet |
| E_78 | Do you drink alcohol excessively or do you have an addiction to alcohol? | Yes | Hayır | Evet |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_89 | Do you constantly feel fatigued or do you have non-restful sleep? | Yes | Hayır | Hayır |
| E_104 | Do you have high blood pressure or do you take medications to treat high blood pressure? | Yes | Hayır | Evet |
| E_143 | Do you exercise regularly, 4 times per week or more? | Yes | Hayır | Evet |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_218 | Do you have symptoms that are increased with physical exertion but alleviated with rest? | Yes | Hayır | Hayır |
| E_225 | Do you have close family members who had a cardiovascular disease problem before the age of 50? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Unstable angina | 0.087815 |
| Possible NSTEMI / STEMI | 0.081732 |
| Stable angina | 0.081626 |
| Myocarditis | 0.065823 |
| Atrial fibrillation | 0.064219 |
| Panic attack | 0.061947 |
| Anemia | 0.060571 |
| GERD | 0.058624 |
| Acute pulmonary edema | 0.058581 |
| Guillain-Barré syndrome | 0.055365 |
| Pancreatic neoplasm | 0.051714 |
| Anaphylaxis | 0.048609 |
| SLE | 0.044541 |
| Pulmonary neoplasm | 0.043557 |
| Acute dystonic reactions | 0.038989 |
| Myasthenia gravis | 0.038989 |
| Chagas | 0.032634 |
| Scombroid food poisoning | 0.024663 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_57 | Does the pain radiate to another location? | -0.4881 | Stable angina |
| E_56 | How intense is the pain? | -0.2542 | Stable angina |
| E_54 | Characterize your pain: | 0.2452 | Stable angina |

### Token benzerliğiyle yakın eğitim kayıtları

- Unstable angina: train:514302; Jaccard=0.6875; yaş=19, cinsiyet=M. Yalnız bu hastada: E_104, E_56_@_8, E_58_@_6, E_66, E_78. Yalnız eğitim komşusunda: E_13, E_14, E_148, E_56_@_6, E_58_@_5.
- Stable angina: train:720241; Jaccard=0.7742; yaş=36, cinsiyet=M. Yalnız bu hastada: E_55_@_V_29, E_57_@_V_33, E_79. Yalnız eğitim komşusunda: E_105, E_55_@_V_101, E_57_@_V_195, E_69.

---

## 30. validate:101195

Yaş: 45 | Cinsiyet alanı: F | Gerçek tanı: **Acute laryngitis** | İlk öneri: **Viral pharyngitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Viral pharyngitis | 0.851138 |
| 2 | Acute laryngitis | 0.141455 |
| 3 | Stable angina | 0.007200 |
| 4 | Influenza | 0.000095 |
| 5 | Epiglottitis | 0.000043 |

Kaynak INITIAL_EVIDENCE: E_91 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_48 | Do you live with 4 or more people? | Yes | Hayır | Evet |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_161 | Characterize your pain: | sensitive | Hayır | Hayır |
| E_55_@_V_20 | Do you feel pain somewhere? | tonsil(R) | Hayır | Hayır |
| E_55_@_V_21 | Do you feel pain somewhere? | tonsil(L) | Hayır | Hayır |
| E_55_@_V_137 | Do you feel pain somewhere? | palace | Hayır | Hayır |
| E_55_@_V_148 | Do you feel pain somewhere? | pharynx | Hayır | Hayır |
| E_55_@_V_163 | Do you feel pain somewhere? | under the jaw | Hayır | Hayır |
| E_56_@_7 | How intense is the pain? | 7 | Hayır | Hayır |
| E_57_@_V_123 | Does the pain radiate to another location? | nowhere | Evet | Hayır |
| E_58_@_4 | How precisely is the pain located? | 4 | Hayır | Hayır |
| E_59_@_3 | How fast did the pain appear? | 3 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Possible NSTEMI / STEMI | 0.358603 |
| Acute laryngitis | 0.185312 |
| Unstable angina | 0.174826 |
| Chagas | 0.158232 |
| Stable angina | 0.123027 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_204 | Have you traveled out of the country in the last 4 weeks? | -2.9015 | Viral pharyngitis |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | -2.6708 | Viral pharyngitis |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | 1.7524 | Viral pharyngitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute laryngitis: train:752639; Jaccard=0.8235; yaş=45, cinsiyet=M. Yalnız bu hastada: E_56_@_7. Yalnız eğitim komşusunda: E_49, E_56_@_3.
- Viral pharyngitis: train:784033; Jaccard=0.7647; yaş=34, cinsiyet=F. Yalnız bu hastada: E_55_@_V_21, E_91. Yalnız eğitim komşusunda: E_41, E_49.

---

## 31. validate:102426

Yaş: 61 | Cinsiyet alanı: M | Gerçek tanı: **Unstable angina** | İlk öneri: **Stable angina**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Stable angina | 0.913769 |
| 2 | Unstable angina | 0.082972 |
| 3 | Possible NSTEMI / STEMI | 0.002195 |
| 4 | Boerhaave | 0.000543 |
| 5 | Pulmonary neoplasm | 0.000122 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_154 | Characterize your pain: | tedious | Hayır | Hayır |
| E_54_@_V_183 | Characterize your pain: | heavy | Hayır | Hayır |
| E_54_@_V_198 | Characterize your pain: | exhausting | Hayır | Hayır |
| E_55_@_V_55 | Do you feel pain somewhere? | side of the chest(R) | Hayır | Hayır |
| E_55_@_V_101 | Do you feel pain somewhere? | upper chest | Hayır | Hayır |
| E_55_@_V_159 | Do you feel pain somewhere? | breast(R) | Hayır | Hayır |
| E_55_@_V_160 | Do you feel pain somewhere? | breast(L) | Hayır | Hayır |
| E_55_@_V_197 | Do you feel pain somewhere? | epigastric | Hayır | Hayır |
| E_56_@_10 | How intense is the pain? | 10 | Hayır | Hayır |
| E_57_@_V_30 | Does the pain radiate to another location? | biceps(R) | Hayır | Hayır |
| E_57_@_V_31 | Does the pain radiate to another location? | biceps(L) | Hayır | Hayır |
| E_57_@_V_33 | Does the pain radiate to another location? | thyroid cartilage | Hayır | Hayır |
| E_57_@_V_194 | Does the pain radiate to another location? | shoulder(R) | Hayır | Hayır |
| E_57_@_V_195 | Does the pain radiate to another location? | shoulder(L) | Hayır | Hayır |
| E_58_@_2 | How precisely is the pain located? | 2 | Hayır | Hayır |
| E_59_@_8 | How fast did the pain appear? | 8 | Hayır | Hayır |
| E_70 | Are you significantly overweight compared to people of the same height as you? | Yes | Hayır | Evet |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_89 | Do you constantly feel fatigued or do you have non-restful sleep? | Yes | Hayır | Hayır |
| E_104 | Do you have high blood pressure or do you take medications to treat high blood pressure? | Yes | Hayır | Evet |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Possible NSTEMI / STEMI | 0.267402 |
| Pancreatic neoplasm | 0.168798 |
| Unstable angina | 0.142378 |
| Anemia | 0.127263 |
| Stable angina | 0.111774 |
| Pericarditis | 0.101883 |
| Chagas | 0.080501 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 2.2521 | Stable angina |
| E_57 | Does the pain radiate to another location? | -2.0059 | Myocarditis |
| E_56 | How intense is the pain? | -1.2319 | Stable angina |

### Token benzerliğiyle yakın eğitim kayıtları

- Unstable angina: train:877396; Jaccard=0.6207; yaş=21, cinsiyet=M. Yalnız bu hastada: E_104, E_55_@_V_55, E_58_@_2, E_59_@_8. Yalnız eğitim komşusunda: E_105, E_13, E_218, E_225, E_55_@_V_29, E_58_@_5, E_59_@_3.
- Stable angina: train:533412; Jaccard=0.5938; yaş=68, cinsiyet=F. Yalnız bu hastada: E_55_@_V_55, E_56_@_10, E_57_@_V_195. Yalnız eğitim komşusunda: E_105, E_143, E_218, E_225, E_55_@_V_29, E_56_@_3, E_57_@_V_39, E_66, E_71, E_78.

---

## 32. validate:113276

Yaş: 97 | Cinsiyet alanı: F | Gerçek tanı: **Chronic rhinosinusitis** | İlk öneri: **Acute rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Acute rhinosinusitis | 0.535146 |
| 2 | Chronic rhinosinusitis | 0.462171 |
| 3 | Stable angina | 0.000669 |
| 4 | Possible NSTEMI / STEMI | 0.000648 |
| 5 | Viral pharyngitis | 0.000537 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_6 | How intense is the pain? | 6 | Hayır | Hayır |
| E_57_@_V_25 | Does the pain radiate to another location? | back of head | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_57_@_V_167 | Does the pain radiate to another location? | temple(L) | Hayır | Hayır |
| E_58_@_8 | How precisely is the pain located? | 8 | Hayır | Hayır |
| E_59_@_1 | How fast did the pain appear? | 1 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.318244 |
| Chronic rhinosinusitis | 0.254769 |
| Cluster headache | 0.191737 |
| Chagas | 0.117625 |
| Anemia | 0.117625 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | -3.8682 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | 3.0381 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | -0.7619 | Acute rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Chronic rhinosinusitis: train:739162; Jaccard=0.7586; yaş=22, cinsiyet=M. Yalnız bu hastada: E_55_@_V_126, E_58_@_8. Yalnız eğitim komşusunda: E_116, E_201, E_54_@_V_181, E_55_@_V_122, E_58_@_6.
- Acute rhinosinusitis: train:673610; Jaccard=0.7241; yaş=67, cinsiyet=M. Yalnız bu hastada: E_121, E_55_@_V_126, E_56_@_6. Yalnız eğitim komşusunda: E_125, E_54_@_V_181, E_55_@_V_32, E_56_@_5, E_91.

---

## 33. validate:119714

Yaş: 35 | Cinsiyet alanı: F | Gerçek tanı: **Acute laryngitis** | İlk öneri: **Viral pharyngitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Viral pharyngitis | 0.979058 |
| 2 | Acute laryngitis | 0.020737 |
| 3 | Stable angina | 0.000171 |
| 4 | URTI | 0.000014 |
| 5 | Bronchitis | 0.000011 |

Kaynak INITIAL_EVIDENCE: E_201 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_48 | Do you live with 4 or more people? | Yes | Hayır | Evet |
| E_49 | Do you attend or work in a daycare? | Yes | Hayır | Evet |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_161 | Characterize your pain: | sensitive | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_21 | Do you feel pain somewhere? | tonsil(L) | Hayır | Hayır |
| E_55_@_V_33 | Do you feel pain somewhere? | thyroid cartilage | Hayır | Hayır |
| E_55_@_V_137 | Do you feel pain somewhere? | palace | Hayır | Hayır |
| E_55_@_V_148 | Do you feel pain somewhere? | pharynx | Hayır | Hayır |
| E_55_@_V_163 | Do you feel pain somewhere? | under the jaw | Hayır | Hayır |
| E_56_@_1 | How intense is the pain? | 1 | Hayır | Hayır |
| E_57_@_V_123 | Does the pain radiate to another location? | nowhere | Evet | Hayır |
| E_58_@_7 | How precisely is the pain located? | 7 | Hayır | Hayır |
| E_59_@_1 | How fast did the pain appear? | 1 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_4 | Have you traveled out of the country in the last 4 weeks? | North America | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Bronchitis | 0.175158 |
| Influenza | 0.124998 |
| Acute laryngitis | 0.120241 |
| Tuberculosis | 0.114988 |
| Viral pharyngitis | 0.108001 |
| Possible NSTEMI / STEMI | 0.098280 |
| Unstable angina | 0.091727 |
| Epiglottitis | 0.089525 |
| Chagas | 0.043365 |
| Stable angina | 0.033717 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 2.2483 | Viral pharyngitis |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | 2.1173 | Viral pharyngitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | -1.9630 | Viral pharyngitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute laryngitis: train:753421; Jaccard=0.7500; yaş=20, cinsiyet=F. Yalnız bu hastada: E_54_@_V_161, E_55_@_V_33, E_56_@_1. Yalnız eğitim komşusunda: E_55_@_V_20, E_56_@_2.
- Viral pharyngitis: train:366472; Jaccard=0.7143; yaş=44, cinsiyet=M. Yalnız bu hastada: E_204_@_V_4, E_49, E_56_@_1. Yalnız eğitim komşusunda: E_204_@_V_10, E_41, E_56_@_8.

---

## 34. validate:121623

Yaş: 69 | Cinsiyet alanı: M | Gerçek tanı: **Acute laryngitis** | İlk öneri: **Viral pharyngitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Viral pharyngitis | 0.783209 |
| 2 | Acute laryngitis | 0.203168 |
| 3 | Stable angina | 0.012184 |
| 4 | Influenza | 0.000453 |
| 5 | Epiglottitis | 0.000201 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_49 | Do you attend or work in a daycare? | Yes | Hayır | Evet |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_161 | Characterize your pain: | sensitive | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_20 | Do you feel pain somewhere? | tonsil(R) | Hayır | Hayır |
| E_55_@_V_21 | Do you feel pain somewhere? | tonsil(L) | Hayır | Hayır |
| E_55_@_V_33 | Do you feel pain somewhere? | thyroid cartilage | Hayır | Hayır |
| E_55_@_V_163 | Do you feel pain somewhere? | under the jaw | Hayır | Hayır |
| E_56_@_7 | How intense is the pain? | 7 | Hayır | Hayır |
| E_57_@_V_123 | Does the pain radiate to another location? | nowhere | Evet | Hayır |
| E_58_@_4 | How precisely is the pain located? | 4 | Hayır | Hayır |
| E_59_@_3 | How fast did the pain appear? | 3 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Bronchitis | 0.197406 |
| Acute laryngitis | 0.131101 |
| Tuberculosis | 0.125374 |
| Viral pharyngitis | 0.117757 |
| Possible NSTEMI / STEMI | 0.107157 |
| Unstable angina | 0.100012 |
| Pneumonia | 0.075145 |
| Influenza | 0.062003 |
| Chagas | 0.047282 |
| Stable angina | 0.036763 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_204 | Have you traveled out of the country in the last 4 weeks? | -2.5933 | Viral pharyngitis |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | 2.4019 | Acute laryngitis |
| E_56 | How intense is the pain? | 2.0170 | Acute laryngitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute laryngitis: train:832489; Jaccard=0.7500; yaş=41, cinsiyet=M. Yalnız bu hastada: E_59_@_3. Yalnız eğitim komşusunda: E_116, E_48, E_55_@_V_148, E_59_@_0.
- Viral pharyngitis: train:38625; Jaccard=0.7895; yaş=54, cinsiyet=M. Yalnız bu hastada: E_58_@_4. Yalnız eğitim komşusunda: E_41, E_45, E_58_@_8.

---

## 35. validate:122010

Yaş: 69 | Cinsiyet alanı: F | Gerçek tanı: **Acute laryngitis** | İlk öneri: **Viral pharyngitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Viral pharyngitis | 0.787194 |
| 2 | Acute laryngitis | 0.211478 |
| 3 | Stable angina | 0.001255 |
| 4 | URTI | 0.000030 |
| 5 | Cluster headache | 0.000011 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_48 | Do you live with 4 or more people? | Yes | Hayır | Evet |
| E_49 | Do you attend or work in a daycare? | Yes | Hayır | Evet |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_20 | Do you feel pain somewhere? | tonsil(R) | Hayır | Hayır |
| E_55_@_V_33 | Do you feel pain somewhere? | thyroid cartilage | Hayır | Hayır |
| E_55_@_V_137 | Do you feel pain somewhere? | palace | Hayır | Hayır |
| E_55_@_V_148 | Do you feel pain somewhere? | pharynx | Hayır | Hayır |
| E_55_@_V_163 | Do you feel pain somewhere? | under the jaw | Hayır | Hayır |
| E_56_@_2 | How intense is the pain? | 2 | Hayır | Hayır |
| E_57_@_V_123 | Does the pain radiate to another location? | nowhere | Evet | Hayır |
| E_58_@_8 | How precisely is the pain located? | 8 | Hayır | Hayır |
| E_59_@_0 | How fast did the pain appear? | 0 | Evet | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_91 | Do you have a fever (either felt or measured with a thermometer)? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Bronchitis | 0.247261 |
| Acute laryngitis | 0.169737 |
| Tuberculosis | 0.162322 |
| Viral pharyngitis | 0.152459 |
| Possible NSTEMI / STEMI | 0.138736 |
| Unstable angina | 0.129485 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 5.7257 | Acute laryngitis |
| E_53 | Do you have pain somewhere, related to your reason for consulting? | 2.9091 | Acute laryngitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | -2.7319 | Viral pharyngitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute laryngitis: train:85657; Jaccard=0.7895; yaş=47, cinsiyet=M. Yalnız bu hastada: E_55_@_V_137, E_58_@_8. Yalnız eğitim komşusunda: E_212, E_58_@_4.
- Viral pharyngitis: train:877476; Jaccard=0.7143; yaş=37, cinsiyet=F. Yalnız bu hastada: E_56_@_2, E_59_@_0. Yalnız eğitim komşusunda: E_181, E_41, E_56_@_5, E_59_@_3.

---

## 36. validate:128276

Yaş: 33 | Cinsiyet alanı: F | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.821221 |
| 2 | Acute rhinosinusitis | 0.177045 |
| 3 | Tuberculosis | 0.000853 |
| 4 | Pulmonary neoplasm | 0.000299 |
| 5 | Spontaneous rib fracture | 0.000153 |

Kaynak INITIAL_EVIDENCE: E_103 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_192 | Characterize your pain: | sharp | Hayır | Hayır |
| E_55_@_V_32 | Do you feel pain somewhere? | mouth | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_126 | Do you feel pain somewhere? | eye(L) | Hayır | Hayır |
| E_56_@_6 | How intense is the pain? | 6 | Hayır | Hayır |
| E_57_@_V_89 | Does the pain radiate to another location? | forehead | Hayır | Hayır |
| E_57_@_V_122 | Does the pain radiate to another location? | nose | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_58_@_2 | How precisely is the pain located? | 2 | Hayır | Hayır |
| E_59_@_2 | How fast did the pain appear? | 2 | Hayır | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_118 | Have you ever had pneumonia? | Yes | Hayır | Evet |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_125 | Have you ever been diagnosed with gastroesophageal reflux? | Yes | Hayır | Evet |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Acute rhinosinusitis | 0.201612 |
| Chronic rhinosinusitis | 0.188368 |
| Bronchitis | 0.165858 |
| Acute laryngitis | 0.117861 |
| Viral pharyngitis | 0.105864 |
| Cluster headache | 0.098986 |
| Chagas | 0.060725 |
| Anemia | 0.060725 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 3.6760 | Acute rhinosinusitis |
| E_57 | Does the pain radiate to another location? | -1.5914 | Chronic rhinosinusitis |
| E_204 | Have you traveled out of the country in the last 4 weeks? | 0.7975 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:294645; Jaccard=0.7143; yaş=2, cinsiyet=F. Yalnız bu hastada: E_125, E_56_@_6, E_79. Yalnız eğitim komşusunda: E_226, E_54_@_V_181, E_56_@_3, E_57_@_V_25, E_91.
- Chronic rhinosinusitis: train:461975; Jaccard=0.7500; yaş=31, cinsiyet=M. Yalnız bu hastada: E_55_@_V_126, E_59_@_2. Yalnız eğitim komşusunda: E_181, E_226, E_55_@_V_108, E_57_@_V_25, E_59_@_1.

---

## 37. validate:130297

Yaş: 21 | Cinsiyet alanı: M | Gerçek tanı: **Acute rhinosinusitis** | İlk öneri: **Chronic rhinosinusitis**

| Sıra | Hastalık | Model skoru |
|---|---|---:|
| 1 | Chronic rhinosinusitis | 0.605505 |
| 2 | Acute rhinosinusitis | 0.375344 |
| 3 | Spontaneous rib fracture | 0.010927 |
| 4 | Spontaneous pneumothorax | 0.003719 |
| 5 | Bronchiolitis | 0.001990 |

Kaynak INITIAL_EVIDENCE: E_53 (model girdisinde kullanılmadı).

### Kayıtlı gözlemler

| Token | Soru | Cevap | Default | Öykü |
|---|---|---|---|---|
| E_53 | Do you have pain somewhere, related to your reason for consulting? | Yes | Hayır | Hayır |
| E_54_@_V_181 | Characterize your pain: | burning | Hayır | Hayır |
| E_55_@_V_89 | Do you feel pain somewhere? | forehead | Hayır | Hayır |
| E_55_@_V_108 | Do you feel pain somewhere? | cheek(R) | Hayır | Hayır |
| E_55_@_V_109 | Do you feel pain somewhere? | cheek(L) | Hayır | Hayır |
| E_55_@_V_122 | Do you feel pain somewhere? | nose | Hayır | Hayır |
| E_55_@_V_125 | Do you feel pain somewhere? | eye(R) | Hayır | Hayır |
| E_56_@_7 | How intense is the pain? | 7 | Hayır | Hayır |
| E_57_@_V_166 | Does the pain radiate to another location? | temple(R) | Hayır | Hayır |
| E_58_@_3 | How precisely is the pain located? | 3 | Hayır | Hayır |
| E_59_@_0 | How fast did the pain appear? | 0 | Evet | Hayır |
| E_79 | Do you smoke cigarettes? | Yes | Hayır | Evet |
| E_103 | Have you lost your sense of smell? | Yes | Hayır | Hayır |
| E_120 | Do you have polyps in your nose? | Yes | Hayır | Evet |
| E_121 | Do you have a deviated nasal septum? | Yes | Hayır | Evet |
| E_124 | Do you have asthma or have you ever had to use a bronchodilator in the past? | Yes | Hayır | Evet |
| E_181 | Do you have nasal congestion or a clear runny nose? | Yes | Hayır | Hayır |
| E_182 | Do you have greenish or yellowish nasal discharge? | Yes | Hayır | Hayır |
| E_201 | Do you have a cough? | Yes | Hayır | Hayır |
| E_204_@_V_10 | Have you traveled out of the country in the last 4 weeks? | N | Evet | Evet |
| E_226 | Are you more likely to develop common allergies than the general population? | Yes | Hayır | Evet |

### Kaynak ayırıcı tanısı

PATHOLOGY hedefinden farklı bir alan; yalnız incelemede kullanıldı.

| Hastalık | Kaynak ağırlığı |
|---|---:|
| Bronchitis | 0.332506 |
| Chronic rhinosinusitis | 0.193613 |
| Cluster headache | 0.150010 |
| Chagas | 0.117175 |
| Anemia | 0.117175 |
| Acute rhinosinusitis | 0.089520 |

### En büyük üç yerel hassasiyet

Bir soru grubunu çıkarmak yapay bir girdidir. Pozitif fark düşüşü yanlış/gerçek ham skor farkını azaltır; kesin neden göstermez.

| Çıkarılan kod | Soru | Fark düşüşü | Çıkarma sonrası ilk öneri |
|---|---|---:|---|
| E_55 | Do you feel pain somewhere? | 4.2419 | Acute rhinosinusitis |
| E_56 | How intense is the pain? | -1.9731 | Chronic rhinosinusitis |
| E_58 | How precisely is the pain located? | -0.5577 | Chronic rhinosinusitis |

### Token benzerliğiyle yakın eğitim kayıtları

- Acute rhinosinusitis: train:661574; Jaccard=0.6786; yaş=46, cinsiyet=F. Yalnız bu hastada: E_182, E_58_@_3. Yalnız eğitim komşusunda: E_118, E_54_@_V_192, E_57_@_V_122, E_57_@_V_167, E_57_@_V_25, E_58_@_6, E_91.
- Chronic rhinosinusitis: train:581740; Jaccard=0.6786; yaş=62, cinsiyet=F. Yalnız bu hastada: E_55_@_V_109, E_56_@_7. Yalnız eğitim komşusunda: E_118, E_54_@_V_192, E_55_@_V_32, E_56_@_6, E_57_@_V_122, E_57_@_V_167, E_57_@_V_25.

---
