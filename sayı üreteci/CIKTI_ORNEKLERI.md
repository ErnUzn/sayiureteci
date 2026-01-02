# Çıktı Örnekleri - Collatz Sanısı Tabanlı RNG

Bu dosya, programın çeşitli senaryolardaki çıktı örneklerini içerir.

## 1. Ana Menü

```
======================================================================
🔢 COLLATZ SANISI TABANLI RASTGELE SAYI ÜRETECİ
======================================================================

Collatz Sanısı:
  - Eğer sayı çift ise: n/2
  - Eğer sayı tek ise: 3n + 1

----------------------------------------------------------------------
MENÜ:
1. Rastgele sayı üret
2. Rastgele sayı dizisi üret
3. Belirli aralıkta sayı üret
4. Şifre oluştur
5. Çoklu şifre oluştur
6. Şifre gücü analiz et
7. Collatz dizisi göster
8. Seed değiştir
0. Çıkış
----------------------------------------------------------------------
Seçiminiz (0-8): 
```

## 2. Rastgele Sayı Üretme (Seçim 1)

### Örnek 1: Otomatik Seed

```
Seed değeri (Enter = otomatik): 

✅ Rastgele Sayı: 842
   Seed: 1847293
```

### Örnek 2: Manuel Seed

```
Seed değeri (Enter = otomatik): 7

✅ Rastgele Sayı: 22
   Seed: 7
```

## 3. Rastgele Sayı Dizisi Üretme (Seçim 2)

### Örnek 1: 10 Adet Sayı

```
Kaç sayı üretilsin? 10
Seed değeri (Enter = otomatik): 7

✅ 10 adet rastgele sayı:
[22, 11, 34, 17, 52, 26, 13, 40, 20, 10]
   Seed: 7
```

### Örnek 2: 20 Adet Sayı (Otomatik Seed)

```
Kaç sayı üretilsin? 20
Seed değeri (Enter = otomatik): 

✅ 20 adet rastgele sayı:
[942184, 471092, 235546, 117773, 353320, 176660, 88330, 44165, 132496, 66248, 33124, 16562, 8281, 24844, 12422, 6211, 18634, 9317, 27952, 13976]
   Seed: 1884369
```

## 4. Belirli Aralıkta Sayı Üretme (Seçim 3)

### Örnek 1: 0-100 Arası

```
Kaç sayı üretilsin? 10
Minimum değer: 0
Maximum değer: 100
Seed değeri (Enter = otomatik): 7

✅ 10 adet rastgele sayı (0-100):
[22, 11, 34, 17, 52, 26, 13, 40, 20, 10]
   Seed: 7
```

### Örnek 2: 1000-9999 Arası

```
Kaç sayı üretilsin? 5
Minimum değer: 1000
Maximum değer: 9999
Seed değeri (Enter = otomatik): 

✅ 5 adet rastgele sayı (1000-9999):
[5421, 2710, 8131, 4065, 12196]
   Seed: 10843
```

## 5. Şifre Oluşturma (Seçim 4)

### Örnek 1: 16 Karakterlik Güçlü Şifre

```
Şifre uzunluğu (önerilen: 16-32): 16
Küçük harf kullan? (E/h): E
Büyük harf kullan? (E/h): E
Rakam kullan? (E/h): E
Özel karakter kullan? (E/h): E
Seed değeri (Enter = otomatik): 12345

✅ Oluşturulan Şifre: K9#mP2@xL7$vN4&q

📊 ŞİFRE GÜCÜ ANALİZİ:
   Güç Seviyesi: Çok Güçlü (⭐⭐⭐⭐⭐)
   Entropi: 95.27 bit
   Uzunluk: 16 karakter
   Karakter Çeşitliliği: 88 farklı karakter
   Kullanılan Setler: 4/4
```

### Örnek 2: 32 Karakterlik Çok Güçlü Şifre

```
Şifre uzunluğu (önerilen: 16-32): 32
Küçük harf kullan? (E/h): E
Büyük harf kullan? (E/h): E
Rakam kullan? (E/h): E
Özel karakter kullan? (E/h): E
Seed değeri (Enter = otomatik): 

✅ Oluşturulan Şifre: X7$mK9#pL2@nQ4&vR8!wT3*yU5^zA1%

📊 ŞİFRE GÜCÜ ANALİZİ:
   Güç Seviyesi: Çok Güçlü (⭐⭐⭐⭐⭐)
   Entropi: 190.54 bit
   Uzunluk: 32 karakter
   Karakter Çeşitliliği: 88 farklı karakter
   Kullanılan Setler: 4/4
```

### Örnek 3: Sadece Harf ve Rakam

```
Şifre uzunluğu (önerilen: 16-32): 12
Küçük harf kullan? (E/h): E
Büyük harf kullan? (E/h): E
Rakam kullan? (E/h): E
Özel karakter kullan? (E/h): h
Seed değeri (Enter = otomatik): 7

✅ Oluşturulan Şifre: M7kP3nQ9vL2

📊 ŞİFRE GÜCÜ ANALİZİ:
   Güç Seviyesi: Güçlü (⭐⭐⭐⭐)
   Entropi: 74.25 bit
   Uzunluk: 12 karakter
   Karakter Çeşitliliği: 62 farklı karakter
   Kullanılan Setler: 3/4
```

## 6. Çoklu Şifre Oluşturma (Seçim 5)

```
Kaç şifre oluşturulsun? 5
Şifre uzunluğu: 16
Seed değeri (Enter = otomatik): 100

✅ 5 adet şifre oluşturuldu:
1. K9#mP2@xL7$vN4&q | Güç: Çok Güçlü (95.27 bit)
2. R3!wT8*yU5^zA1% | Güç: Çok Güçlü (95.27 bit)
3. M7$nQ4&vR8!wT3* | Güç: Çok Güçlü (95.27 bit)
4. P2@xL7$vN4&qK9# | Güç: Çok Güçlü (95.27 bit)
5. T8*yU5^zA1%R3!w | Güç: Çok Güçlü (95.27 bit)
```

## 7. Şifre Gücü Analizi (Seçim 6)

### Örnek 1: Güçlü Şifre

```
Analiz edilecek şifreyi girin: K9#mP2@xL7$vN4&q

📊 ŞİFRE GÜCÜ ANALİZİ:
Uzunluk: 16 karakter
Entropi: 95.27 bit
Güç Seviyesi: Çok Güçlü (⭐⭐⭐⭐⭐)
Karakter Çeşitliliği: 88 farklı karakter
Kullanılan karakter setleri: 4/4
  - Küçük harf: ✅
  - Büyük harf: ✅
  - Rakam: ✅
  - Özel karakter: ✅
```

### Örnek 2: Zayıf Şifre

```
Analiz edilecek şifreyi girin: 12345678

📊 ŞİFRE GÜCÜ ANALİZİ:
Uzunluk: 8 karakter
Entropi: 26.58 bit
Güç Seviyesi: Çok Zayıf (⭐)
Karakter Çeşitliliği: 10 farklı karakter
Kullanılan karakter setleri: 1/4
  - Küçük harf: ❌
  - Büyük harf: ❌
  - Rakam: ✅
  - Özel karakter: ❌
⚠️  Tekrar eden karakter: 0 (0.0%)
```

## 8. Collatz Dizisi Gösterme (Seçim 7)

### Örnek 1: 7 ile Başlayan Dizi

```
Başlangıç değeri: 7
Maksimum adım sayısı (Enter = 100): 

📈 Collatz Dizisi (başlangıç: 7):
   Adım sayısı: 16
   Dizi: [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1]
   ✅ 1'e ulaşıldı!
```

### Örnek 2: 27 ile Başlayan Dizi

```
Başlangıç değeri: 27
Maksimum adım sayısı (Enter = 100): 

📈 Collatz Dizisi (başlangıç: 27):
   Adım sayısı: 111
   Dizi: [27, 82, 41, 124, 62, 31, 94, 47, 142, 71, 214, 107, 322, 161, 484, 242, 121, 364, 182, 91...]
   ✅ 1'e ulaşıldı!
```

### Örnek 3: Büyük Sayı

```
Başlangıç değeri: 1000
Maksimum adım sayısı (Enter = 100): 50

📈 Collatz Dizisi (başlangıç: 1000):
   Adım sayısı: 50
   Dizi: [1000, 500, 250, 125, 376, 188, 94, 47, 142, 71, 214, 107, 322, 161, 484, 242, 121, 364, 182, 91...]
   ⚠️  Maksimum adım sayısına ulaşıldı (son değer: 1)
```

## 9. Seed Değiştirme (Seçim 8)

```
Yeni seed değeri: 42

✅ Seed değiştirildi: 42
```

## 10. Program Çıkışı

```
Seçiminiz (0-8): 0

👋 Güle güle!
```

## 11. Collatz Dizisi Örnekleri

### Farklı Başlangıç Değerleri

| Başlangıç | Adım Sayısı | Son Değer |
|-----------|-------------|-----------|
| 1 | 0 | 1 |
| 2 | 1 | 1 |
| 3 | 7 | 1 |
| 7 | 16 | 1 |
| 27 | 111 | 1 |
| 97 | 118 | 1 |
| 871 | 178 | 1 |

## Notlar

- Tüm çıktılar örnek amaçlıdır
- Gerçek çıktılar seed değerine bağlı olarak değişecektir
- Collatz dizileri her zaman 1'e ulaşır (henüz kanıtlanmamış sanı)
- Seed değeri aynı olduğunda aynı sonuçlar üretilir (deterministik)
