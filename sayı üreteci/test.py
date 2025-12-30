"""Test script for guclu_sifre_uretici"""
from guclu_sifre_uretici import GucluSifreUretici

print("=" * 70)
print("TEST BAŞLIYOR...")
print("=" * 70)

uretici = GucluSifreUretici()

# Test 1: Basit şifre üretimi
print("\n1. TEST: Basit şifre üretimi (16 karakter)")
sifre1 = uretici.sifre_uret(uzunluk=16)
print(f"   Şifre: {sifre1}")
analiz1 = uretici.sifre_gucu_hesapla(sifre1)
print(f"   Güç: {analiz1['gucluk']}, Entropi: {analiz1['entropi_bit']} bit")

# Test 2: Uzun şifre
print("\n2. TEST: Uzun şifre üretimi (32 karakter)")
sifre2 = uretici.sifre_uret(uzunluk=32)
print(f"   Şifre: {sifre2}")
analiz2 = uretici.sifre_gucu_hesapla(sifre2)
print(f"   Güç: {analiz2['gucluk']}, Entropi: {analiz2['entropi_bit']} bit")

# Test 3: Sadece rakam
print("\n3. TEST: Sadece rakam (12 karakter)")
sifre3 = uretici.sifre_uret(
    uzunluk=12,
    kucuk_harf_kullan=False,
    buyuk_harf_kullan=False,
    rakam_kullan=True,
    ozel_karakter_kullan=False
)
print(f"   Şifre: {sifre3}")

# Test 4: Çoklu şifre
print("\n4. TEST: Çoklu şifre üretimi (5 adet)")
sifreler = uretici.coklu_sifre_uret(5, uzunluk=16)
for i, s in enumerate(sifreler, 1):
    print(f"   {i}. {s}")

# Test 5: Rastgele sayı
print("\n5. TEST: Rastgele sayı üretimi (0-1000)")
sayi = uretici.rastgele_sayi_uret(0, 1000)
print(f"   Sayı: {sayi}")

# Test 6: Rastgele sayı dizisi
print("\n6. TEST: Rastgele sayı dizisi (10 adet, 0-100)")
sayilar = uretici.rastgele_sayi_dizisi_uret(10, 0, 100)
print(f"   Sayılar: {sayilar}")

# Test 7: Şifre gücü analizi
print("\n7. TEST: Şifre gücü analizi")
test_sifre = "Test123!"
analiz = uretici.sifre_gucu_hesapla(test_sifre)
print(f"   Şifre: {test_sifre}")
print(f"   Uzunluk: {analiz['uzunluk']}")
print(f"   Entropi: {analiz['entropi_bit']} bit")
print(f"   Güç: {analiz['gucluk']}")
print(f"   Karakter setleri: {analiz['karakter_seti_sayisi']}/4")

print("\n" + "=" * 70)
print("TÜM TESTLER TAMAMLANDI! ✅")
print("=" * 70)

