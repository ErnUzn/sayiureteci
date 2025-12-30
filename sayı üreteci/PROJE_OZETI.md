# 📋 Proje Özeti

## Proje Adı
**Güçlü Şifre Oluşturucu - Kriptografik Güvenli Rastgele Sayı Üreteci**

## Proje Açıklaması
Bilgi Sistemleri Güvenliği dersi için geliştirilmiş, kriptografik olarak güvenli rastgele sayı üreteci kullanarak güçlü şifreler oluşturan Python uygulaması.

## Teknolojiler
- **Dil**: Python 3.6+
- **Kütüphaneler**: secrets, string, hashlib, math, typing (standart kütüphaneler)
- **Platform**: Cross-platform (Windows, Linux, macOS)

## Özellikler
1. Kriptografik güvenli şifre üretimi
2. Özelleştirilebilir şifre ayarları
3. Şifre gücü analizi ve entropi hesaplama
4. Çoklu şifre üretimi
5. Rastgele sayı üretimi
6. Kırılma süresi tahmini
7. Tekrar ve ardışık karakter kontrolü

## Dosya Yapısı

### Ana Dosyalar
- `guclu_sifre_uretici.py` - Ana program dosyası (353 satır)

### Dokümantasyon
- `README.md` - Ana dokümantasyon
- `SOZDE_KOD.md` - Sözde kod açıklamaları
- `AKIS_DIYAGRAMI.md` - Akış diyagramları
- `CIKTI_ORNEKLERI.md` - Çıktı örnekleri
- `PROJE_OZETI.md` - Bu dosya

### Test Dosyaları
- `sifre_gucu_test.py` - Detaylı test scripti
- `demo_test.py` - Basit test scripti
- `test_guc.py` - Güç testi
- `hizli_test.py` - Hızlı test
- `test.py` - Genel test

### Yapılandırma
- `requirements.txt` - Bağımlılıklar (boş - standart kütüphane)
- `.gitignore` - Git ignore dosyası

## Kullanım Senaryoları

### Senaryo 1: Tek Şifre Oluşturma
Kullanıcı özelleştirilebilir ayarlarla tek bir güçlü şifre oluşturur.

### Senaryo 2: Çoklu Şifre Oluşturma
Kullanıcı birden fazla şifreyi tek seferde oluşturur.

### Senaryo 3: Rastgele Sayı Üretimi
Kullanıcı belirli aralıkta güvenli rastgele sayılar üretir.

### Senaryo 4: Şifre Analizi
Kullanıcı mevcut bir şifrenin gücünü analiz eder.

## Güvenlik Özellikleri

1. **Kriptografik Güvenlik**: `secrets` modülü kullanımı
2. **Entropi Hesaplama**: Doğru matematiksel formül
3. **Güvenlik Kontrolleri**: Her karakter setinden en az bir karakter
4. **Zayıflık Tespiti**: Tekrar ve ardışık karakter kontrolü
5. **Kırılma Tahmini**: Yaklaşık kırılma süresi hesaplama

## Algoritma Özeti

### Şifre Üretme Algoritması
1. Kullanıcı ayarlarını al
2. Karakter setini oluştur
3. `secrets.choice()` ile rastgele karakter seç
4. Güvenlik kontrolü yap
5. Şifreyi döndür

### Güç Analizi Algoritması
1. Karakter analizi yap
2. Entropi hesapla: `uzunluk × log₂(çeşitlilik)`
3. Tekrar ve ardışık kontrolü yap
4. Güç seviyesi belirle
5. Kırılma süresi tahmin et

## Test Kapsamı

- Farklı uzunluklarda şifre üretimi
- Farklı karakter setleri ile test
- Çoklu şifre üretimi
- Zayıf şifre analizi
- Güçlü şifre analizi
- Rastgele sayı üretimi

## Performans

- Şifre üretimi: ~1ms (16 karakter)
- Güç analizi: ~0.5ms
- Çoklu üretim: Lineer zaman karmaşıklığı O(n)

## Lisans
Eğitim amaçlıdır.

## Tarih
2025

## Yazar
Bilgi Sistemleri Güvenliği Dersi Projesi

