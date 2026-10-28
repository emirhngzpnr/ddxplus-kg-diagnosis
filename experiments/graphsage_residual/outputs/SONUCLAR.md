# Residual GraphSAGE sonuçları

23 Ekim 2026. Eğitim tamamlandı. Seçilen epoch: 4 (minimum doğrulama kaybı). 5 epoch, yaklaşık 3 saat 41 dakika. Test değerlendirmesi yapılmadı.

132.448 doğrulama hastasında 132,026 doğru, 422 yanlış ilk tahmin. Orijinal modelde 454 yanlış vardı. Akut recall %81,8864 → %82,4759; hedeflenen +2 yüzde puan karşılanmadı. Önceki model korunuyor.

Top-3 ve Top-5: 132.447/132.448. Bir kayıtta doğru tanı ilk beşte değil. Bu kaydın kimliği henüz belirlenmedi. Macro-F1: 0,995508 → 0,996230.

## Sınıf bazlı değişimler

| Sınıf | Kayıt | Eski doğru | Yeni doğru | Net değişim |
|---|---:|---:|---:|---:|
| Viral pharyngitis | 8246 | 8207 | 8241 | +34 |
| Acute rhinosinusitis | 1866 | 1528 | 1539 | +11 |
| Unstable angina | 2748 | 2693 | 2698 | +5 |
| Spontaneous pneumothorax | 1405 | 1401 | 1405 | +4 |
| Myocarditis | 1547 | 1544 | 1547 | +3 |
| Bronchitis | 3543 | 3541 | 3543 | +2 |
| Bronchospasm / acute asthma exacerbation | 2209 | 2207 | 2209 | +2 |
| Possible NSTEMI / STEMI | 2943 | 2940 | 2942 | +2 |
| Acute COPD exacerbation / infection | 2076 | 2075 | 2076 | +1 |
| Bronchiolitis | 28 | 27 | 28 | +1 |
| Chronic rhinosinusitis | 2717 | 2716 | 2717 | +1 |
| Panic attack | 3237 | 3236 | 3237 | +1 |
| Atrial fibrillation | 2609 | 2609 | 2608 | -1 |
| Cluster headache | 2841 | 2841 | 2840 | -1 |
| Acute laryngitis | 3407 | 3404 | 3371 | -33 |

Sınıf toplamlarının eşit olması aynı hastaların düzeldiğini kanıtlamaz. Bu rapor karmaşıklık matrislerini karşılaştırır; hasta düzeyi geçiş analizi yapılmadı. Yeni eğitim başlatılmadı ve model değiştirilmedi.