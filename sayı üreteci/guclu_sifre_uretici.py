"""
Güçlü Şifre Oluşturucu - Kriptografik Güvenli Rastgele Sayı Üreteci
Bilgi Sistemleri Güvenliği için güvenli şifre üretimi
"""

import secrets
import string
import hashlib
import time
import math
from typing import List, Optional


class GucluSifreUretici:
    """
    Kriptografik olarak güvenli şifre üreteci
    secrets modülü kullanarak güvenli rastgele sayılar üretir
    """
    
    def __init__(self):
        # Şifre karakter setleri
        self.kucuk_harf = string.ascii_lowercase
        self.buyuk_harf = string.ascii_uppercase
        self.rakamlar = string.digits
        self.ozel_karakterler = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
    def rastgele_sayi_uret(self, min_deger: int, max_deger: int) -> int:
        """
        Güvenli rastgele sayı üretir (secrets modülü kullanarak)
        """
        return secrets.randbelow(max_deger - min_deger + 1) + min_deger
    
    def rastgele_karakter_sec(self, karakter_seti: str) -> str:
        """
        Verilen karakter setinden güvenli rastgele karakter seçer
        """
        return secrets.choice(karakter_seti)
    
    def sifre_uret(
        self,
        uzunluk: int = 16,
        kucuk_harf_kullan: bool = True,
        buyuk_harf_kullan: bool = True,
        rakam_kullan: bool = True,
        ozel_karakter_kullan: bool = True
    ) -> str:
        """
        Güçlü şifre üretir
        
        Args:
            uzunluk: Şifre uzunluğu (minimum 8, önerilen 16+)
            kucuk_harf_kullan: Küçük harf kullanılsın mı
            buyuk_harf_kullan: Büyük harf kullanılsın mı
            rakam_kullan: Rakam kullanılsın mı
            ozel_karakter_kullan: Özel karakter kullanılsın mı
        """
        if uzunluk < 8:
            raise ValueError("Şifre uzunluğu en az 8 karakter olmalıdır")
        
        # Kullanılacak karakter setini oluştur
        karakter_seti = ""
        if kucuk_harf_kullan:
            karakter_seti += self.kucuk_harf
        if buyuk_harf_kullan:
            karakter_seti += self.buyuk_harf
        if rakam_kullan:
            karakter_seti += self.rakamlar
        if ozel_karakter_kullan:
            karakter_seti += self.ozel_karakterler
        
        if not karakter_seti:
            raise ValueError("En az bir karakter seti seçilmelidir")
        
        # Güvenli rastgele şifre oluştur
        sifre = ''.join(
            secrets.choice(karakter_seti) 
            for _ in range(uzunluk)
        )
        
        # Güvenlik kontrolü: Her seçilen setten en az bir karakter olmalı
        if kucuk_harf_kullan and not any(c in sifre for c in self.kucuk_harf):
            sifre = self._guvenlik_duzelt(sifre, self.kucuk_harf, karakter_seti)
        if buyuk_harf_kullan and not any(c in sifre for c in self.buyuk_harf):
            sifre = self._guvenlik_duzelt(sifre, self.buyuk_harf, karakter_seti)
        if rakam_kullan and not any(c in sifre for c in self.rakamlar):
            sifre = self._guvenlik_duzelt(sifre, self.rakamlar, karakter_seti)
        if ozel_karakter_kullan and not any(c in sifre for c in self.ozel_karakterler):
            sifre = self._guvenlik_duzelt(sifre, self.ozel_karakterler, karakter_seti)
        
        return sifre
    
    def _guvenlik_duzelt(self, sifre: str, gerekli_set: str, tum_set: str) -> str:
        """Her karakter setinden en az bir karakter olduğundan emin olur"""
        sifre_list = list(sifre)
        # Rastgele bir pozisyonu gerekli karakterle değiştir
        pozisyon = secrets.randbelow(len(sifre_list))
        sifre_list[pozisyon] = secrets.choice(gerekli_set)
        return ''.join(sifre_list)
    
    def sifre_gucu_hesapla(self, sifre: str) -> dict:
        """
        Şifrenin gücünü hesaplar ve analiz eder
        """
        uzunluk = len(sifre)
        kucuk_harf_var = any(c in self.kucuk_harf for c in sifre)
        buyuk_harf_var = any(c in self.buyuk_harf for c in sifre)
        rakam_var = any(c in self.rakamlar for c in sifre)
        ozel_var = any(c in self.ozel_karakterler for c in sifre)
        
        # Karakter seti sayısı
        karakter_seti_sayisi = sum([kucuk_harf_var, buyuk_harf_var, rakam_var, ozel_var])
        
        # Kullanılan karakter setlerini topla
        karakter_cesitliligi = 0
        if kucuk_harf_var:
            karakter_cesitliligi += 26
        if buyuk_harf_var:
            karakter_cesitliligi += 26
        if rakam_var:
            karakter_cesitliligi += 10
        if ozel_var:
            karakter_cesitliligi += len(self.ozel_karakterler)
        
        # Entropi hesaplama (log2(karakter_cesitliligi^uzunluk))
        # Entropi = uzunluk * log2(karakter_cesitliligi)
        if karakter_cesitliligi > 0:
            entropi = uzunluk * math.log2(karakter_cesitliligi)
        else:
            entropi = 0
        
        # Tekrar eden karakter kontrolü
        tekrar_eden = len(sifre) - len(set(sifre))
        tekrar_orani = tekrar_eden / uzunluk if uzunluk > 0 else 0
        
        # Ardışık karakter kontrolü (basit desenler)
        ardısık_sayisi = 0
        for i in range(len(sifre) - 1):
            if ord(sifre[i+1]) == ord(sifre[i]) + 1:
                ardısık_sayisi += 1
        
        # Güç seviyesi (entropi ve diğer faktörlere göre)
        gucluk_skoru = 0
        
        # Entropi bazlı skor
        if entropi >= 128:
            gucluk = "Çok Güçlü"
            gucluk_skoru = 5
        elif entropi >= 80:
            gucluk = "Güçlü"
            gucluk_skoru = 4
        elif entropi >= 60:
            gucluk = "Orta"
            gucluk_skoru = 3
        elif entropi >= 40:
            gucluk = "Zayıf"
            gucluk_skoru = 2
        else:
            gucluk = "Çok Zayıf"
            gucluk_skoru = 1
        
        # Uzunluk ve karakter seti çeşitliliği kontrolü
        if uzunluk < 8:
            gucluk = "Çok Zayıf"
            gucluk_skoru = 1
        elif uzunluk < 12 and karakter_seti_sayisi < 3:
            if gucluk_skoru > 2:
                gucluk_skoru = 2
                gucluk = "Zayıf"
        
        # Tekrar ve ardışık karakter cezaları
        if tekrar_orani > 0.3:
            gucluk_skoru = max(1, gucluk_skoru - 1)
            if gucluk_skoru <= 2:
                gucluk = "Zayıf"
        if ardısık_sayisi > uzunluk * 0.2:
            gucluk_skoru = max(1, gucluk_skoru - 1)
            if gucluk_skoru <= 2:
                gucluk = "Zayıf"
        
        # Kırılma süresi tahmini (yaklaşık)
        if entropi > 0:
            # Saniye cinsinden (1 milyar deneme/saniye varsayımı)
            kırılma_süresi_saniye = (2 ** entropi) / 1_000_000_000
            if kırılma_süresi_saniye < 60:
                kırılma_tahmini = f"{kırılma_süresi_saniye:.2f} saniye"
            elif kırılma_süresi_saniye < 3600:
                kırılma_tahmini = f"{kırılma_süresi_saniye/60:.2f} dakika"
            elif kırılma_süresi_saniye < 86400:
                kırılma_tahmini = f"{kırılma_süresi_saniye/3600:.2f} saat"
            elif kırılma_süresi_saniye < 31536000:
                kırılma_tahmini = f"{kırılma_süresi_saniye/86400:.2f} gün"
            else:
                kırılma_tahmini = f"{kırılma_süresi_saniye/31536000:.2f} yıl"
        else:
            kırılma_tahmini = "Anında"
        
        return {
            "uzunluk": uzunluk,
            "entropi_bit": round(entropi, 2),
            "gucluk": gucluk,
            "gucluk_skoru": gucluk_skoru,
            "karakter_seti_sayisi": karakter_seti_sayisi,
            "karakter_cesitliligi": karakter_cesitliligi,
            "kucuk_harf_var": kucuk_harf_var,
            "buyuk_harf_var": buyuk_harf_var,
            "rakam_var": rakam_var,
            "ozel_karakter_var": ozel_var,
            "tekrar_eden_karakter": tekrar_eden,
            "tekrar_orani": round(tekrar_orani * 100, 1),
            "ardısık_karakter": ardısık_sayisi,
            "kırılma_tahmini": kırılma_tahmini
        }
    
    def coklu_sifre_uret(self, adet: int, **kwargs) -> List[str]:
        """
        Birden fazla şifre üretir
        """
        return [self.sifre_uret(**kwargs) for _ in range(adet)]
    
    def rastgele_sayi_dizisi_uret(self, adet: int, min_deger: int = 0, max_deger: int = 1000) -> List[int]:
        """
        Güvenli rastgele sayı dizisi üretir
        """
        return [self.rastgele_sayi_uret(min_deger, max_deger) for _ in range(adet)]


def main():
    """Ana fonksiyon - interaktif şifre üretici"""
    print("=" * 70)
    print("🔐 GÜÇLÜ ŞİFRE OLUŞTURUCU - Kriptografik Güvenli RNG")
    print("=" * 70)
    print()
    
    uretici = GucluSifreUretici()
    
    while True:
        print("\n" + "-" * 70)
        print("MENÜ:")
        print("1. Tek şifre oluştur")
        print("2. Çoklu şifre oluştur")
        print("3. Rastgele sayı üret")
        print("4. Rastgele sayı dizisi üret")
        print("5. Şifre gücü analiz et")
        print("0. Çıkış")
        print("-" * 70)
        
        secim = input("Seçiminiz (0-5): ").strip()
        
        if secim == "0":
            print("\n👋 Güle güle!")
            break
        
        elif secim == "1":
            print("\n📝 Şifre Ayarları:")
            try:
                uzunluk = int(input("Şifre uzunluğu (önerilen: 16-32): ") or "16")
                kucuk = input("Küçük harf kullan? (E/h): ").lower() != 'h'
                buyuk = input("Büyük harf kullan? (E/h): ").lower() != 'h'
                rakam = input("Rakam kullan? (E/h): ").lower() != 'h'
                ozel = input("Özel karakter kullan? (E/h): ").lower() != 'h'
                
                sifre = uretici.sifre_uret(
                    uzunluk=uzunluk,
                    kucuk_harf_kullan=kucuk,
                    buyuk_harf_kullan=buyuk,
                    rakam_kullan=rakam,
                    ozel_karakter_kullan=ozel
                )
                
                print(f"\n✅ Oluşturulan Şifre: {sifre}")
                analiz = uretici.sifre_gucu_hesapla(sifre)
                print(f"\n📊 ŞİFRE GÜCÜ ANALİZİ:")
                print(f"   Güç Seviyesi: {analiz['gucluk']} ({'⭐' * analiz['gucluk_skoru']})")
                print(f"   Entropi: {analiz['entropi_bit']} bit")
                print(f"   Uzunluk: {analiz['uzunluk']} karakter")
                print(f"   Karakter Çeşitliliği: {analiz['karakter_cesitliligi']} farklı karakter")
                print(f"   Kullanılan Setler: {analiz['karakter_seti_sayisi']}/4")
                print(f"   Kırılma Tahmini: {analiz['kırılma_tahmini']}")
                if analiz['tekrar_eden_karakter'] > 0:
                    print(f"   ⚠️  Tekrar eden karakter: {analiz['tekrar_eden_karakter']} ({analiz['tekrar_orani']}%)")
                if analiz['ardısık_karakter'] > 0:
                    print(f"   ⚠️  Ardışık karakter: {analiz['ardısık_karakter']} adet")
                
            except ValueError as e:
                print(f"❌ Hata: {e}")
        
        elif secim == "2":
            try:
                adet = int(input("Kaç şifre oluşturulsun? "))
                uzunluk = int(input("Şifre uzunluğu: ") or "16")
                
                sifreler = uretici.coklu_sifre_uret(adet, uzunluk=uzunluk)
                
                print(f"\n✅ {adet} adet şifre oluşturuldu:")
                for i, sifre in enumerate(sifreler, 1):
                    analiz = uretici.sifre_gucu_hesapla(sifre)
                    print(f"{i}. {sifre} | Güç: {analiz['gucluk']} ({analiz['entropi_bit']} bit)")
                    
            except ValueError as e:
                print(f"❌ Hata: {e}")
        
        elif secim == "3":
            try:
                min_val = int(input("Minimum değer: ") or "0")
                max_val = int(input("Maximum değer: ") or "1000")
                
                sayi = uretici.rastgele_sayi_uret(min_val, max_val)
                print(f"\n✅ Rastgele Sayı: {sayi}")
                
            except ValueError as e:
                print(f"❌ Hata: {e}")
        
        elif secim == "4":
            try:
                adet = int(input("Kaç sayı üretilsin? "))
                min_val = int(input("Minimum değer: ") or "0")
                max_val = int(input("Maximum değer: ") or "1000")
                
                sayilar = uretici.rastgele_sayi_dizisi_uret(adet, min_val, max_val)
                print(f"\n✅ {adet} adet rastgele sayı:")
                print(sayilar)
                
            except ValueError as e:
                print(f"❌ Hata: {e}")
        
        elif secim == "5":
            sifre = input("\nAnaliz edilecek şifreyi girin: ")
            analiz = uretici.sifre_gucu_hesapla(sifre)
            
            print("\n📊 ŞİFRE GÜCÜ ANALİZİ:")
            print(f"Uzunluk: {analiz['uzunluk']} karakter")
            print(f"Entropi: {analiz['entropi_bit']} bit")
            print(f"Güç Seviyesi: {analiz['gucluk']} ({'⭐' * analiz['gucluk_skoru']})")
            print(f"Karakter Çeşitliliği: {analiz['karakter_cesitliligi']} farklı karakter")
            print(f"Kullanılan karakter setleri: {analiz['karakter_seti_sayisi']}/4")
            print(f"  - Küçük harf: {'✅' if analiz['kucuk_harf_var'] else '❌'}")
            print(f"  - Büyük harf: {'✅' if analiz['buyuk_harf_var'] else '❌'}")
            print(f"  - Rakam: {'✅' if analiz['rakam_var'] else '❌'}")
            print(f"  - Özel karakter: {'✅' if analiz['ozel_karakter_var'] else '❌'}")
            print(f"Kırılma Tahmini: {analiz['kırılma_tahmini']}")
            if analiz['tekrar_eden_karakter'] > 0:
                print(f"⚠️  Tekrar eden karakter: {analiz['tekrar_eden_karakter']} ({analiz['tekrar_orani']}%)")
            if analiz['ardısık_karakter'] > 0:
                print(f"⚠️  Ardışık karakter: {analiz['ardısık_karakter']} adet")
        
        else:
            print("❌ Geçersiz seçim!")


if __name__ == "__main__":
    main()

