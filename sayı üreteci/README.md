# 🔢 Collatz Sanısı Tabanlı Rastgele Sayı Üreteci

Collatz Sanısı (Collatz Conjecture) temel alınarak geliştirilmiş kriptografik rastgele sayı üreteci ve şifre oluşturucu.

## 📋 İçindekiler

- [Collatz Sanısı Nedir?](#collatz-sanısı-nedir)
- [Özellikler](#özellikler)
- [Kurulum](#kurulum)
- [Kullanım](#kullanım)
- [Algoritma Açıklaması](#algoritma-açıklaması)
- [Dokümantasyon](#dokümantasyon)
- [Lisans](#lisans)

## 🎯 Collatz Sanısı Nedir?

Collatz Sanısı (3n+1 Problemi), matematikte henüz kanıtlanmamış bir sanıdır:

- **Eğer sayı çift ise**: n/2
- **Eğer sayı tek ise**: 3n + 1

Bu işlem tekrarlanarak her pozitif tam sayının sonunda 1'e ulaştığı sanılır.

### Örnek:
```
7 → 22 → 11 → 34 → 17 → 52 → 26 → 13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1
```

## ✨ Özellikler

- ✅ **Collatz Tabanlı RNG**: Collatz fonksiyonu kullanarak rastgele sayı üretimi
- ✅ **Güvenli Seed**: İsteğe bağlı seed değeri veya otomatik güvenli seed
- ✅ **Şifre Üretimi**: Collatz RNG ile güçlü şifreler oluşturma
- ✅ **Şifre Gücü Analizi**: Entropi hesaplama ve güç seviyesi değerlendirmesi
- ✅ **Collatz Dizisi Görüntüleme**: Herhangi bir sayının Collatz dizisini görüntüleme
- ✅ **Aralık Kontrolü**: Belirli aralıkta rastgele sayı üretimi
- ✅ **Çoklu Üretim**: Birden fazla şifre veya sayı tek seferde

## 🚀 Kurulum

### Gereksinimler

- Python 3.6 veya üzeri
- Standart Python kütüphaneleri (ek paket gerekmez)

### Kurulum Adımları

```bash
# Repository'yi klonlayın
git clone https://github.com/ErnUzn/sayiureteci.git
cd sayiureteci

# Programı çalıştırın
python collatz_rng.py
```

## 📖 Kullanım

### Konsol Uygulaması

Programı çalıştırdığınızda interaktif menü açılır:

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
```

### Programatik Kullanım

```python
from collatz_rng import CollatzRNG, CollatzPasswordGenerator

# Collatz RNG oluştur
rng = CollatzRNG(seed=12345)

# Rastgele sayı üret
number = rng.next()
print(f"Rastgele sayı: {number}")

# Sayı dizisi üret
numbers = rng.generate(10)
print(f"10 adet sayı: {numbers}")

# Belirli aralıkta sayı üret
range_numbers = rng.generate_range(5, 0, 100)
print(f"0-100 arası 5 sayı: {range_numbers}")

# Şifre üretici
password_gen = CollatzPasswordGenerator()
password = password_gen.generate_password(
    length=16,
    use_lowercase=True,
    use_uppercase=True,
    use_digits=True,
    use_special=True,
    seed=12345
)
print(f"Şifre: {password}")

# Şifre gücü analizi
analysis = password_gen.analyze_password_strength(password)
print(f"Güç: {analysis['strength']}, Entropi: {analysis['entropy']} bit")

# Collatz dizisi görüntüle
sequence = rng.collatz_sequence(7)
print(f"Collatz dizisi (7): {sequence}")
```

## 🔬 Algoritma Açıklaması

### Collatz RNG Algoritması

1. **Seed Değeri**: Başlangıç değeri (seed) belirlenir
2. **Collatz Adımı**: Her adımda Collatz fonksiyonu uygulanır
3. **Rastgelelik**: Her adımın çıktısı rastgele sayı olarak kullanılır
4. **Döngü Kontrolü**: 1'e ulaşıldığında veya maksimum adım sayısına ulaşıldığında yeni seed ile başlanır

### Şifre Üretimi

1. Collatz RNG ile rastgele indeksler üretilir
2. Bu indeksler karakter setinden karakter seçmek için kullanılır
3. Güvenlik kontrolü: Her karakter setinden en az bir karakter olduğundan emin olunur

### Güvenlik Notları

⚠️ **ÖNEMLİ**: 
- Collatz RNG deterministik bir algoritmadır (aynı seed aynı sonucu verir)
- Güvenlik için seed değerini güvenli bir şekilde saklayın
- Kriptografik uygulamalar için ek güvenlik katmanları gerekebilir
- Bu proje eğitim amaçlıdır

## 📊 Şifre Gücü Analizi

Program, üretilen şifrelerin gücünü şu kriterlere göre analiz eder:

- **Uzunluk**: Şifre uzunluğu
- **Karakter Çeşitliliği**: Toplam farklı karakter sayısı
- **Entropi**: Bit cinsinden rastgelelik ölçüsü (uzunluk × log₂(çeşitlilik))
- **Tekrar Kontrolü**: Tekrar eden karakterler
- **Güç Seviyesi**: Çok Güçlü, Güçlü, Orta, Zayıf, Çok Zayıf

## 📁 Proje Yapısı

```
sayiureteci/
│
├── collatz_rng.py          # Ana program dosyası
├── README.md                # Bu dosya
├── SOZDE_KOD.md            # Sözde kod dokümantasyonu
├── AKIS_DIYAGRAMI.md       # Akış diyagramı
├── CIKTI_ORNEKLERI.md      # Çıktı örnekleri
├── PROJE_OZETI.md          # Proje özeti
├── requirements.txt         # Bağımlılıklar (boş - standart kütüphane)
└── .gitignore              # Git ignore dosyası
```

## 📚 Dokümantasyon

- **[Sözde Kod](SOZDE_KOD.md)**: Algoritmanın sözde kod açıklaması
- **[Akış Diyagramı](AKIS_DIYAGRAMI.md)**: Program akış diyagramları
- **[Çıktı Örnekleri](CIKTI_ORNEKLERI.md)**: Program çıktı örnekleri
- **[Proje Özeti](PROJE_OZETI.md)**: Proje özeti ve teknik detaylar

## 🧪 Test

Programı test etmek için:

```bash
python collatz_rng.py
```

Menüden farklı seçenekleri deneyerek tüm özellikleri test edebilirsiniz.

## 🤝 Katkıda Bulunma

1. Fork edin
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Commit edin (`git commit -m 'Add some amazing feature'`)
4. Push edin (`git push origin feature/amazing-feature`)
5. Pull Request açın

## 📝 Lisans

Bu proje eğitim amaçlıdır. Özgürce kullanabilir ve değiştirebilirsiniz.

## 👤 Yazar

Bilgi Sistemleri Güvenliği Dersi Projesi

## 🔗 Collatz Sanısı Hakkında

Collatz Sanısı, 1937'de Lothar Collatz tarafından önerilmiş ve henüz kanıtlanmamış bir matematiksel sanıdır. Bu proje, bu sanıyı rastgele sayı üretimi için kullanmaktadır.

## 🙏 Teşekkürler

- Collatz Sanısı'nı öneren Lothar Collatz'a
- Açık kaynak topluluğuna

---

⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!
