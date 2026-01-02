# Sözde Kod (Pseudocode) - Collatz Sanısı Tabanlı RNG

## Collatz Sanısı

```
FONKSİYON collatz_step(n)
    EĞER n çift İSE
        DÖNDÜR n / 2
    DEĞİLSE
        DÖNDÜR 3 * n + 1
    SON
SON FONKSİYON
```

## Ana Program Akışı

```
BAŞLA
    Collatz RNG Sınıfını Oluştur
    Şifre Üretici Sınıfını Oluştur
    Menü Döngüsü Başlat
    
    TÜM ZAMANLAR İÇİN:
        Menü Seçeneklerini Göster
        Kullanıcı Seçimini Al
        
        EĞER seçim = "1" İSE
            Seed Al (opsiyonel)
            RNG'yi Reset Et
            Rastgele Sayı Üret
            Sonucu Göster
        
        EĞER seçim = "2" İSE
            Adet Al
            Seed Al (opsiyonel)
            RNG'yi Reset Et
            Rastgele Sayı Dizisi Üret
            Sonuçları Göster
        
        EĞER seçim = "3" İSE
            Adet, Min, Max Al
            Seed Al (opsiyonel)
            Belirli Aralıkta Sayı Üret
            Sonuçları Göster
        
        EĞER seçim = "4" İSE
            Şifre Ayarlarını Al
            Seed Al (opsiyonel)
            Collatz RNG ile Şifre Üret
            Şifre Gücünü Analiz Et
            Sonuçları Göster
        
        EĞER seçim = "5" İSE
            Adet ve Uzunluk Al
            Seed Al (opsiyonel)
            Çoklu Şifre Üret
            Her Şifre İçin Güç Analizi Yap
            Sonuçları Göster
        
        EĞER seçim = "6" İSE
            Şifreyi Al
            Şifre Gücünü Analiz Et
            Detaylı Sonuçları Göster
        
        EĞER seçim = "7" İSE
            Başlangıç Değeri Al
            Collatz Dizisini Üret
            Diziyi Göster
        
        EĞER seçim = "8" İSE
            Yeni Seed Al
            RNG'yi Reset Et
        
        EĞER seçim = "0" İSE
            Programdan Çık
    DÖNGÜ SONU
SON
```

## Collatz RNG - Next Fonksiyonu

```
FONKSİYON next()
    EĞER step_count >= max_iterations İSE
        // Yeni güvenli rastgele seed üret
        current_value = secrets.randbelow(2^31 - 1) + 1
        step_count = 0
    SON
    
    // Collatz adımını uygula
    current_value = collatz_step(current_value)
    step_count += 1
    
    // Eğer 1'e ulaştıysa yeni seed ile başla
    EĞER current_value == 1 İSE
        current_value = secrets.randbelow(2^31 - 1) + 1
        step_count = 0
    SON
    
    DÖNDÜR current_value
SON FONKSİYON
```

## Şifre Üretme Fonksiyonu

```
FONKSİYON generate_password(uzunluk, kucuk_harf, buyuk_harf, rakam, ozel, seed)
    EĞER uzunluk < 8 İSE
        HATA: "Şifre uzunluğu en az 8 karakter olmalıdır"
    SON
    
    karakter_seti = ""
    
    EĞER kucuk_harf İSE
        karakter_seti += küçük_harfler
    SON
    
    EĞER buyuk_harf İSE
        karakter_seti += büyük_harfler
    SON
    
    EĞER rakam İSE
        karakter_seti += rakamlar
    SON
    
    EĞER ozel İSE
        karakter_seti += özel_karakterler
    SON
    
    EĞER karakter_seti boş İSE
        HATA: "En az bir karakter seti seçilmelidir"
    SON
    
    // Collatz RNG oluştur
    rng = CollatzRNG(seed=seed)
    
    şifre = ""
    
    i = 0'dan uzunluk'a kadar:
        random_index = rng.next() % karakter_seti.uzunluğu()
        şifre += karakter_seti[random_index]
    SON
    
    // Güvenlik kontrolü: Her setten en az bir karakter olmalı
    EĞER kucuk_harf VE şifre'de küçük_harf yok İSE
        şifre = güvenlik_düzelt(şifre, küçük_harfler, karakter_seti, rng)
    SON
    
    EĞER buyuk_harf VE şifre'de büyük_harf yok İSE
        şifre = güvenlik_düzelt(şifre, büyük_harfler, karakter_seti, rng)
    SON
    
    EĞER rakam VE şifre'de rakam yok İSE
        şifre = güvenlik_düzelt(şifre, rakamlar, karakter_seti, rng)
    SON
    
    EĞER ozel VE şifre'de özel_karakter yok İSE
        şifre = güvenlik_düzelt(şifre, özel_karakterler, karakter_seti, rng)
    SON
    
    DÖNDÜR şifre
SON FONKSİYON
```

## Collatz Dizisi Üretme

```
FONKSİYON collatz_sequence(başlangıç, max_steps)
    dizi = [başlangıç]
    mevcut = başlangıç
    adım = 0
    
    TÜM ZAMANLAR İÇİN (mevcut != 1 VE adım < max_steps):
        mevcut = collatz_step(mevcut)
        dizi.ekle(mevcut)
        adım += 1
    SON
    
    DÖNDÜR dizi
SON FONKSİYON
```

## Belirli Aralıkta Sayı Üretme

```
FONKSİYON generate_range(adet, min_val, max_val)
    sayılar = []
    
    i = 0'dan adet'e kadar:
        ham_değer = next()
        ölçekli_değer = (ham_değer % (max_val - min_val + 1)) + min_val
        sayılar.ekle(ölçekli_değer)
    SON
    
    DÖNDÜR sayılar
SON FONKSİYON
```
