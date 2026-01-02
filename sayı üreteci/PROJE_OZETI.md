# 📋 Proje Özeti - Collatz Sanısı Tabanlı RNG

## Proje Adı
**Collatz Sanısı Tabanlı Rastgele Sayı Üreteci ve Şifre Oluşturucu**

## Proje Açıklaması
Bilgi Sistemleri Güvenliği dersi için geliştirilmiş, Collatz Sanısı (Collatz Conjecture) temel alınarak rastgele sayı üreten ve güçlü şifreler oluşturan Python uygulaması.

## Collatz Sanısı

Collatz Sanısı, matematikte henüz kanıtlanmamış bir sanıdır:

- **Eğer sayı çift ise**: n/2
- **Eğer sayı tek ise**: 3n + 1

Bu işlem tekrarlanarak her pozitif tam sayının sonunda 1'e ulaştığı sanılır.

### Örnek Dizi:
```
7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1
```

## Teknolojiler
- **Dil**: Python 3.6+
- **Kütüphaneler**: secrets, math (standart kütüphaneler)
- **Platform**: Cross-platform (Windows, Linux, macOS)

## Özellikler
1. Collatz tabanlı rastgele sayı üretimi
2. Güvenli seed yönetimi
3. Şifre üretimi (Collatz RNG ile)
4. Şifre gücü analizi
5. Collatz dizisi görüntüleme
6. Belirli aralıkta sayı üretimi
7. Çoklu şifre/sayı üretimi

## Dosya Yapısı

### Ana Dosyalar
- `collatz_rng.py` - Ana program dosyası

### Dokümantasyon
- `README.md` - Ana dokümantasyon
- `SOZDE_KOD.md` - Sözde kod açıklamaları
- `AKIS_DIYAGRAMI.md` - Akış diyagramları
- `CIKTI_ORNEKLERI.md` - Çıktı örnekleri
- `PROJE_OZETI.md` - Bu dosya

### Yapılandırma
- `requirements.txt` - Bağımlılıklar (boş - standart kütüphane)
- `.gitignore` - Git ignore dosyası

## Kullanım Senaryoları

### Senaryo 1: Rastgele Sayı Üretimi
Kullanıcı Collatz RNG ile rastgele sayılar üretir.

### Senaryo 2: Şifre Oluşturma
Kullanıcı Collatz RNG kullanarak güçlü şifreler oluşturur.

### Senaryo 3: Collatz Dizisi Analizi
Kullanıcı herhangi bir sayının Collatz dizisini görüntüler.

### Senaryo 4: Belirli Aralıkta Sayı
Kullanıcı belirli bir aralıkta rastgele sayılar üretir.

## Algoritma Özeti

### Collatz RNG Algoritması

1. **Başlatma**: Seed değeri belirlenir
2. **Collatz Adımı**: Her adımda Collatz fonksiyonu uygulanır
   - Çift ise: n/2
   - Tek ise: 3n + 1
3. **Rastgelelik**: Her adımın çıktısı rastgele sayı olarak kullanılır
4. **Döngü Kontrolü**: 
   - 1'e ulaşıldığında yeni seed ile başlanır
   - Maksimum adım sayısına ulaşıldığında yeni seed ile başlanır

### Şifre Üretimi Algoritması

1. Collatz RNG ile rastgele indeksler üretilir
2. Bu indeksler karakter setinden karakter seçmek için kullanılır
3. Güvenlik kontrolü: Her karakter setinden en az bir karakter olduğundan emin olunur

## Güvenlik Özellikleri

1. **Deterministik**: Aynı seed aynı sonucu verir
2. **Seed Yönetimi**: Güvenli rastgele seed üretimi
3. **Güvenlik Kontrolleri**: Her karakter setinden en az bir karakter
4. **Entropi Hesaplama**: Şifre gücü analizi

## Test Kapsamı

- Farklı seed değerleri ile test
- Collatz dizisi doğrulama
- Şifre üretimi testleri
- Güç analizi testleri
- Aralık kontrolü testleri

## Performans

- Rastgele sayı üretimi: ~0.001ms
- Şifre üretimi (16 karakter): ~0.01ms
- Güç analizi: ~0.001ms
- Collatz dizisi (100 adım): ~0.1ms

## Matematiksel Temel

### Collatz Fonksiyonu
```
f(n) = {
    n/2,      eğer n çift ise
    3n + 1,   eğer n tek ise
}
```

### Entropi Hesaplama
```
Entropi = uzunluk × log₂(karakter_çeşitliliği)
```

## Lisans
Eğitim amaçlıdır.

## Tarih
2025

## Yazar
Bilgi Sistemleri Güvenliği Dersi Projesi

## Referanslar

- Collatz Sanısı: Lothar Collatz (1937)
- 3n+1 Problemi olarak da bilinir
- Henüz matematiksel olarak kanıtlanmamıştır
