# Sözde Kod (Pseudocode)

## Ana Program Akışı

```
BAŞLA
    Şifre Üretici Sınıfını Oluştur
    Menü Döngüsü Başlat
    
    TÜM ZAMANLAR İÇİN:
        Menü Seçeneklerini Göster
        Kullanıcı Seçimini Al
        
        EĞER seçim = "1" İSE
            Şifre Ayarlarını Al
            Şifre Üret
            Şifre Gücünü Analiz Et
            Sonuçları Göster
        
        EĞER seçim = "2" İSE
            Şifre Adedini Al
            Çoklu Şifre Üret
            Her Şifre İçin Güç Analizi Yap
            Sonuçları Göster
        
        EĞER seçim = "3" İSE
            Min ve Max Değerleri Al
            Rastgele Sayı Üret
            Sonucu Göster
        
        EĞER seçim = "4" İSE
            Adet, Min ve Max Değerleri Al
            Rastgele Sayı Dizisi Üret
            Sonuçları Göster
        
        EĞER seçim = "5" İSE
            Şifreyi Al
            Şifre Gücünü Analiz Et
            Detaylı Sonuçları Göster
        
        EĞER seçim = "0" İSE
            Programdan Çık
    DÖNGÜ SONU
SON
```

## Şifre Üretme Fonksiyonu

```
FONKSİYON sifre_uret(uzunluk, kucuk_harf_kullan, buyuk_harf_kullan, rakam_kullan, ozel_karakter_kullan)
    EĞER uzunluk < 8 İSE
        HATA: "Şifre uzunluğu en az 8 karakter olmalıdır"
    SON
    
    karakter_seti = ""
    
    EĞER kucuk_harf_kullan İSE
        karakter_seti += küçük_harfler
    SON
    
    EĞER buyuk_harf_kullan İSE
        karakter_seti += büyük_harfler
    SON
    
    EĞER rakam_kullan İSE
        karakter_seti += rakamlar
    SON
    
    EĞER ozel_karakter_kullan İSE
        karakter_seti += özel_karakterler
    SON
    
    EĞER karakter_seti boş İSE
        HATA: "En az bir karakter seti seçilmelidir"
    SON
    
    şifre = ""
    
    i = 0'dan uzunluk'a kadar:
        şifre += secrets.choice(karakter_seti)
    SON
    
    // Güvenlik kontrolü: Her setten en az bir karakter olmalı
    EĞER kucuk_harf_kullan VE şifre'de küçük_harf yok İSE
        şifre = güvenlik_düzelt(şifre, küçük_harfler)
    SON
    
    EĞER buyuk_harf_kullan VE şifre'de büyük_harf yok İSE
        şifre = güvenlik_düzelt(şifre, büyük_harfler)
    SON
    
    EĞER rakam_kullan VE şifre'de rakam yok İSE
        şifre = güvenlik_düzelt(şifre, rakamlar)
    SON
    
    EĞER ozel_karakter_kullan VE şifre'de özel_karakter yok İSE
        şifre = güvenlik_düzelt(şifre, özel_karakterler)
    SON
    
    DÖNDÜR şifre
SON FONKSİYON
```

## Şifre Gücü Hesaplama Fonksiyonu

```
FONKSİYON sifre_gucu_hesapla(şifre)
    uzunluk = şifre.uzunluğu()
    
    kucuk_harf_var = şifre'de küçük_harf var mı?
    buyuk_harf_var = şifre'de büyük_harf var mı?
    rakam_var = şifre'de rakam var mı?
    ozel_var = şifre'de özel_karakter var mı?
    
    karakter_seti_sayisi = kucuk_harf_var + buyuk_harf_var + rakam_var + ozel_var
    
    karakter_cesitliligi = 0
    
    EĞER kucuk_harf_var İSE
        karakter_cesitliligi += 26
    SON
    
    EĞER buyuk_harf_var İSE
        karakter_cesitliligi += 26
    SON
    
    EĞER rakam_var İSE
        karakter_cesitliligi += 10
    SON
    
    EĞER ozel_var İSE
        karakter_cesitliligi += özel_karakter_sayısı
    SON
    
    // Entropi hesaplama: uzunluk * log2(karakter_cesitliligi)
    EĞER karakter_cesitliligi > 0 İSE
        entropi = uzunluk * log2(karakter_cesitliligi)
    DEĞİLSE
        entropi = 0
    SON
    
    // Tekrar eden karakter kontrolü
    tekrar_eden = uzunluk - benzersiz_karakter_sayısı(şifre)
    tekrar_orani = tekrar_eden / uzunluk
    
    // Ardışık karakter kontrolü
    ardısık_sayisi = 0
    i = 0'dan uzunluk-1'e kadar:
        EĞER şifre[i+1] = şifre[i] + 1 İSE
            ardısık_sayisi += 1
        SON
    SON
    
    // Güç seviyesi belirleme
    EĞER entropi >= 128 İSE
        gucluk = "Çok Güçlü"
        gucluk_skoru = 5
    EĞER entropi >= 80 İSE
        gucluk = "Güçlü"
        gucluk_skoru = 4
    EĞER entropi >= 60 İSE
        gucluk = "Orta"
        gucluk_skoru = 3
    EĞER entropi >= 40 İSE
        gucluk = "Zayıf"
        gucluk_skoru = 2
    DEĞİLSE
        gucluk = "Çok Zayıf"
        gucluk_skoru = 1
    SON
    
    // Tekrar ve ardışık karakter cezaları
    EĞER tekrar_orani > 0.3 İSE
        gucluk_skoru = max(1, gucluk_skoru - 1)
    SON
    
    EĞER ardısık_sayisi > uzunluk * 0.2 İSE
        gucluk_skoru = max(1, gucluk_skoru - 1)
    SON
    
    // Kırılma süresi tahmini
    kırılma_süresi = (2^entropi) / 1_000_000_000  // saniye
    
    DÖNDÜR {
        uzunluk,
        entropi,
        gucluk,
        gucluk_skoru,
        karakter_seti_sayisi,
        karakter_cesitliligi,
        kucuk_harf_var,
        buyuk_harf_var,
        rakam_var,
        ozel_karakter_var,
        tekrar_eden,
        tekrar_orani,
        ardısık_karakter,
        kırılma_tahmini
    }
SON FONKSİYON
```

## Rastgele Sayı Üretme Fonksiyonu

```
FONKSİYON rastgele_sayi_uret(min_deger, max_deger)
    // secrets.randbelow kullanarak güvenli rastgele sayı üret
    sayi = secrets.randbelow(max_deger - min_deger + 1) + min_deger
    DÖNDÜR sayi
SON FONKSİYON
```

## Güvenlik Düzeltme Fonksiyonu

```
FONKSİYON güvenlik_düzelt(şifre, gerekli_set, tum_set)
    şifre_list = şifre'yi listeye çevir
    pozisyon = secrets.randbelow(şifre.uzunluğu())
    şifre_list[pozisyon] = secrets.choice(gerekli_set)
    DÖNDÜR şifre_list'i string'e çevir
SON FONKSİYON
```

