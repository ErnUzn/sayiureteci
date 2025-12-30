# Hızlı test scripti
import sys
import os

# Mevcut dizini path'e ekle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from guclu_sifre_uretici import GucluSifreUretici

print("=" * 70)
print("GÜÇLÜ ŞİFRE ÜRETİCİ - HIZLI TEST")
print("=" * 70)
print()

uretici = GucluSifreUretici()

# Test 1: Basit şifre
print("1. 16 karakterlik güçlü şifre:")
sifre1 = uretici.sifre_uret(uzunluk=16)
print(f"   {sifre1}")
analiz1 = uretici.sifre_gucu_hesapla(sifre1)
print(f"   Güç: {analiz1['gucluk']} | Entropi: {analiz1['entropi_bit']} bit")
print()

# Test 2: Uzun şifre
print("2. 32 karakterlik çok güçlü şifre:")
sifre2 = uretici.sifre_uret(uzunluk=32)
print(f"   {sifre2}")
analiz2 = uretici.sifre_gucu_hesapla(sifre2)
print(f"   Güç: {analiz2['gucluk']} | Entropi: {analiz2['entropi_bit']} bit")
print()

# Test 3: Çoklu şifre
print("3. 5 adet şifre:")
sifreler = uretici.coklu_sifre_uret(5, uzunluk=16)
for i, s in enumerate(sifreler, 1):
    print(f"   {i}. {s}")
print()

# Test 4: Rastgele sayı
print("4. Rastgele sayılar (0-1000):")
for _ in range(5):
    sayi = uretici.rastgele_sayi_uret(0, 1000)
    print(f"   {sayi}")
print()

print("=" * 70)
print("✅ TÜM TESTLER BAŞARILI!")
print("=" * 70)

