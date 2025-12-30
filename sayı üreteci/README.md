# 🔐 Güçlü Şifre Oluşturucu

Kriptografik olarak güvenli rastgele sayı üreteci kullanarak güçlü şifreler oluşturan Python uygulaması.

## 📋 İçindekiler

- [Özellikler](#özellikler)
- [Kurulum](#kurulum)
- [Kullanım](#kullanım)
- [Şifre Gücü Analizi](#şifre-gücü-analizi)
- [Güvenlik](#güvenlik)
- [Proje Yapısı](#proje-yapısı)
- [Dokümantasyon](#dokümantasyon)
- [Lisans](#lisans)

## ✨ Özellikler

- ✅ **Kriptografik Güvenlik**: Python'un `secrets` modülü kullanılarak güvenli rastgele sayı üretimi
- ✅ **Özelleştirilebilir Şifreler**: Uzunluk, karakter setleri seçilebilir
- ✅ **Şifre Gücü Analizi**: Entropi hesaplama ve güç seviyesi değerlendirmesi
- ✅ **Çoklu Şifre Üretimi**: Birden fazla şifre tek seferde oluşturulabilir
- ✅ **Rastgele Sayı Üretimi**: Güvenli rastgele sayı ve sayı dizileri üretimi
- ✅ **Kırılma Süresi Tahmini**: Şifrenin kırılması için tahmini süre hesaplama
- ✅ **Tekrar ve Ardışık Kontrolü**: Güvenlik açıklarını tespit etme

## 🚀 Kurulum

### Gereksinimler

- Python 3.6 veya üzeri
- Standart Python kütüphaneleri (ek paket gerekmez)

### Kurulum Adımları

```bash
# Repository'yi klonlayın
git clone https://github.com/kullanici-adi/guclu-sifre-uretici.git
cd guclu-sifre-uretici

# Programı çalıştırın
python guclu_sifre_uretici.py
```

## 📖 Kullanım

### Konsol Uygulaması

Programı çalıştırdığınızda interaktif menü açılır:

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
```

### Programatik Kullanım

```python
from guclu_sifre_uretici import GucluSifreUretici

# Üretici oluştur
uretici = GucluSifreUretici()

# Güçlü şifre oluştur
sifre = uretici.sifre_uret(
    uzunluk=16,
    kucuk_harf_kullan=True,
    buyuk_harf_kullan=True,
    rakam_kullan=True,
    ozel_karakter_kullan=True
)

# Şifre gücünü analiz et
analiz = uretici.sifre_gucu_hesapla(sifre)
print(f"Şifre: {sifre}")
print(f"Güç: {analiz['gucluk']}")
print(f"Entropi: {analiz['entropi_bit']} bit")
print(f"Kırılma Tahmini: {analiz['kırılma_tahmini']}")

# Çoklu şifre üret
sifreler = uretici.coklu_sifre_uret(5, uzunluk=16)

# Rastgele sayı üret
sayi = uretici.rastgele_sayi_uret(0, 1000)
```

## 📊 Şifre Gücü Analizi

Program, üretilen şifrelerin gücünü şu kriterlere göre analiz eder:

### Entropi Hesaplama

Entropi, şifrenin rastgeleliğini ölçen bir değerdir. Formül:

```
Entropi = uzunluk × log₂(karakter_çeşitliliği)
```

### Güç Seviyeleri

| Seviye | Entropi | Açıklama |
|--------|---------|----------|
| ⭐⭐⭐⭐⭐ Çok Güçlü | 128+ bit | Güvenli, önerilen |
| ⭐⭐⭐⭐ Güçlü | 80+ bit | İyi |
| ⭐⭐⭐ Orta | 60+ bit | Kabul edilebilir |
| ⭐⭐ Zayıf | 40+ bit | Önerilmez |
| ⭐ Çok Zayıf | <40 bit | Kullanılmamalı |

### Analiz Kriterleri

- **Uzunluk**: Şifre uzunluğu
- **Karakter Çeşitliliği**: Toplam farklı karakter sayısı
- **Entropi**: Bit cinsinden rastgelelik ölçüsü
- **Tekrar Kontrolü**: Tekrar eden karakterler
- **Ardışık Kontrolü**: Ardışık karakterler (abc, 123 gibi)
- **Kırılma Tahmini**: Yaklaşık kırılma süresi

## 🔒 Güvenlik

### Kriptografik Güvenlik

Bu uygulama Python'un `secrets` modülünü kullanır. Bu modül:

- İşletim sisteminin güvenli rastgele sayı kaynağını kullanır
- Kriptografik olarak güvenlidir
- Tahmin edilemez rastgele sayılar üretir

### Güvenlik Önerileri

⚠️ **ÖNEMLİ**:
- Üretilen şifreleri güvenli bir şekilde saklayın
- Şifreleri asla paylaşmayın veya e-posta ile göndermeyin
- Minimum 16 karakter uzunluğunda şifreler kullanın
- Her servis için farklı şifre kullanın
- Şifreleri düzenli olarak değiştirin

### Güvenlik Kontrolleri

Program otomatik olarak:

- Her seçilen karakter setinden en az bir karakter içerdiğini kontrol eder
- Tekrar eden karakterleri tespit eder
- Ardışık karakterleri tespit eder
- Şifre gücünü değerlendirir

## 📁 Proje Yapısı

```
guclu-sifre-uretici/
│
├── guclu_sifre_uretici.py    # Ana program dosyası
├── README.md                  # Bu dosya
├── SOZDE_KOD.md              # Sözde kod dokümantasyonu
├── AKIS_DIYAGRAMI.md         # Akış diyagramı
├── CIKTI_ORNEKLERI.md       # Çıktı örnekleri
├── requirements.txt          # Bağımlılıklar (boş - standart kütüphane)
└── .gitignore               # Git ignore dosyası
```

## 📚 Dokümantasyon

- **[Sözde Kod](SOZDE_KOD.md)**: Algoritmanın sözde kod açıklaması
- **[Akış Diyagramı](AKIS_DIYAGRAMI.md)**: Program akış diyagramları
- **[Çıktı Örnekleri](CIKTI_ORNEKLERI.md)**: Program çıktı örnekleri

## 🧪 Test

Test dosyaları:

- `sifre_gucu_test.py`: Detaylı şifre gücü testleri
- `demo_test.py`: Basit test scripti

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

## 🙏 Teşekkürler

- Python `secrets` modülü geliştiricilerine
- Açık kaynak topluluğuna

---

⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!
