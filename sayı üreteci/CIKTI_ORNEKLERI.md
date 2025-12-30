# Çıktı Örnekleri

Bu dosya, programın çeşitli senaryolardaki çıktı örneklerini içerir.

## 1. Ana Menü

```
======================================================================
🔐 GÜÇLÜ ŞİFRE OLUŞTURUCU - Kriptografik Güvenli RNG
======================================================================

----------------------------------------------------------------------
MENÜ:
1. Tek şifre oluştur
2. Çoklu şifre oluştur
3. Rastgele sayı üret
4. Rastgele sayı dizisi üret
5. Şifre gücü analiz et
0. Çıkış
----------------------------------------------------------------------
Seçiminiz (0-5): 
```

## 2. Tek Şifre Oluşturma (Seçim 1)

### Örnek 1: 16 Karakterlik Güçlü Şifre

```
📝 Şifre Ayarları:
Şifre uzunluğu (önerilen: 16-32): 16
Küçük harf kullan? (E/h): E
Büyük harf kullan? (E/h): E
Rakam kullan? (E/h): E
Özel karakter kullan? (E/h): E

✅ Oluşturulan Şifre: K9#mP2@xL7$vN4&q

📊 ŞİFRE GÜCÜ ANALİZİ:
   Güç Seviyesi: Çok Güçlü (⭐⭐⭐⭐⭐)
   Entropi: 95.27 bit
   Uzunluk: 16 karakter
   Karakter Çeşitliliği: 88 farklı karakter
   Kullanılan Setler: 4/4
   Kırılma Tahmini: 3.16e+21 yıl
```

### Örnek 2: 32 Karakterlik Çok Güçlü Şifre

```
📝 Şifre Ayarları:
Şifre uzunluğu (önerilen: 16-32): 32
Küçük harf kullan? (E/h): E
Büyük harf kullan? (E/h): E
Rakam kullan? (E/h): E
Özel karakter kullan? (E/h): E

✅ Oluşturulan Şifre: X7$mK9#pL2@nQ4&vR8!wT3*yU5^zA1%

📊 ŞİFRE GÜCÜ ANALİZİ:
   Güç Seviyesi: Çok Güçlü (⭐⭐⭐⭐⭐)
   Entropi: 190.54 bit
   Uzunluk: 32 karakter
   Karakter Çeşitliliği: 88 farklı karakter
   Kullanılan Setler: 4/4
   Kırılma Tahmini: 1.00e+47 yıl
```

### Örnek 3: Sadece Harf ve Rakam (12 Karakter)

```
📝 Şifre Ayarları:
Şifre uzunluğu (önerilen: 16-32): 12
Küçük harf kullan? (E/h): E
Büyük harf kullan? (E/h): E
Rakam kullan? (E/h): E
Özel karakter kullan? (E/h): h

✅ Oluşturulan Şifre: M7kP3nQ9vL2

📊 ŞİFRE GÜCÜ ANALİZİ:
   Güç Seviyesi: Güçlü (⭐⭐⭐⭐)
   Entropi: 74.25 bit
   Uzunluk: 12 karakter
   Karakter Çeşitliliği: 62 farklı karakter
   Kullanılan Setler: 3/4
   Kırılma Tahmini: 1.84e+15 yıl
```

## 3. Çoklu Şifre Oluşturma (Seçim 2)

```
Kaç şifre oluşturulsun? 5
Şifre uzunluğu: 16

✅ 5 adet şifre oluşturuldu:
1. K9#mP2@xL7$vN4&q | Güç: Çok Güçlü | Entropi: 95.27 bit
2. R3!wT8*yU5^zA1% | Güç: Çok Güçlü | Entropi: 95.27 bit
3. M7$nQ4&vR8!wT3* | Güç: Çok Güçlü | Entropi: 95.27 bit
4. P2@xL7$vN4&qK9# | Güç: Çok Güçlü | Entropi: 95.27 bit
5. T8*yU5^zA1%R3!w | Güç: Çok Güçlü | Entropi: 95.27 bit
```

## 4. Rastgele Sayı Üretme (Seçim 3)

```
Minimum değer: 0
Maximum değer: 1000

✅ Rastgele Sayı: 742
```

### Örnek 2: Büyük Aralık

```
Minimum değer: 1000
Maximum değer: 9999

✅ Rastgele Sayı: 5847
```

## 5. Rastgele Sayı Dizisi Üretme (Seçim 4)

```
Kaç sayı üretilsin? 10
Minimum değer: 0
Maximum değer: 100

✅ 10 adet rastgele sayı:
[42, 17, 89, 3, 76, 91, 25, 58, 14, 67]
```

## 6. Şifre Gücü Analizi (Seçim 5)

### Örnek 1: Güçlü Şifre Analizi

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
Kırılma Tahmini: 3.16e+21 yıl
```

### Örnek 2: Zayıf Şifre Analizi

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
Kırılma Tahmini: 0.00 saniye
⚠️  Tekrar eden karakter: 0 (0.0%)
⚠️  Ardışık karakter: 7 adet
```

### Örnek 3: Orta Güçlü Şifre Analizi

```
Analiz edilecek şifreyi girin: Password123

📊 ŞİFRE GÜCÜ ANALİZİ:
Uzunluk: 11 karakter
Entropi: 64.42 bit
Güç Seviyesi: Orta (⭐⭐⭐)
Karakter Çeşitliliği: 62 farklı karakter
Kullanılan karakter setleri: 3/4
  - Küçük harf: ✅
  - Büyük harf: ✅
  - Rakam: ✅
  - Özel karakter: ❌
Kırılma Tahmini: 1.84e+10 yıl
⚠️  Tekrar eden karakter: 1 (9.1%)
```

## 7. Hata Mesajları

### Örnek 1: Çok Kısa Şifre

```
Şifre uzunluğu (önerilen: 16-32): 5
❌ Hata: Şifre uzunluğu en az 8 karakter olmalıdır
```

### Örnek 2: Karakter Seti Seçilmedi

```
Küçük harf kullan? (E/h): h
Büyük harf kullan? (E/h): h
Rakam kullan? (E/h): h
Özel karakter kullan? (E/h): h
❌ Hata: En az bir karakter seti seçilmelidir
```

## 8. Program Çıkışı

```
Seçiminiz (0-5): 0

👋 Güle güle!
```

## 9. Farklı Senaryolar

### Senaryo 1: Minimum Uzunluk Şifre

```
Şifre uzunluğu: 8
Küçük harf kullan? (E/h): E
Büyük harf kullan? (E/h): E
Rakam kullan? (E/h): E
Özel karakter kullan? (E/h): E

✅ Oluşturulan Şifre: K9#mP2@x

📊 ŞİFRE GÜCÜ ANALİZİ:
   Güç Seviyesi: Güçlü (⭐⭐⭐⭐)
   Entropi: 47.64 bit
   Uzunluk: 8 karakter
   Karakter Çeşitliliği: 88 farklı karakter
   Kullanılan Setler: 4/4
   Kırılma Tahmini: 1.24e+09 yıl
```

### Senaryo 2: Sadece Küçük Harf

```
Şifre uzunluğu: 20
Küçük harf kullan? (E/h): E
Büyük harf kullan? (E/h): h
Rakam kullan? (E/h): h
Özel karakter kullan? (E/h): h

✅ Oluşturulan Şifre: kxmpqrvnwtyzabchdefg

📊 ŞİFRE GÜCÜ ANALİZİ:
   Güç Seviyesi: Orta (⭐⭐⭐)
   Entropi: 94.14 bit
   Uzunluk: 20 karakter
   Karakter Çeşitliliği: 26 farklı karakter
   Kullanılan Setler: 1/4
   Kırılma Tahmini: 1.97e+20 yıl
```

## 10. Karşılaştırma Tablosu

| Şifre | Uzunluk | Entropi | Güç | Kırılma Tahmini |
|-------|---------|---------|-----|-----------------|
| `K9#mP2@xL7$vN4&q` | 16 | 95.27 bit | Çok Güçlü | 3.16e+21 yıl |
| `M7kP3nQ9vL2` | 12 | 74.25 bit | Güçlü | 1.84e+15 yıl |
| `Password123` | 11 | 64.42 bit | Orta | 1.84e+10 yıl |
| `12345678` | 8 | 26.58 bit | Çok Zayıf | 0.00 saniye |

## Notlar

- Tüm şifreler örnek amaçlıdır ve gerçek kullanım için üretilmelidir
- Kırılma tahminleri yaklaşık değerlerdir (1 milyar deneme/saniye varsayımı)
- Entropi değerleri karakter çeşitliliğine ve uzunluğa bağlıdır
- Gerçek şifreler her çalıştırmada farklı olacaktır

