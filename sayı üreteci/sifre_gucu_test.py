"""
Şifre Gücü Kontrol Test Scripti
Oluşturulan şifrelerin gücünü detaylı olarak test eder
"""

from guclu_sifre_uretici import GucluSifreUretici

print("=" * 80)
print("🔐 ŞİFRE GÜCÜ KONTROL TESTİ")
print("=" * 80)
print()

uretici = GucluSifreUretici()

# Test 1: Farklı uzunluklarda şifreler
print("1. TEST: Farklı Uzunluklarda Şifre Gücü")
print("-" * 80)

uzunluklar = [8, 12, 16, 20, 32]
for uzunluk in uzunluklar:
    sifre = uretici.sifre_uret(uzunluk=uzunluk)
    analiz = uretici.sifre_gucu_hesapla(sifre)
    print(f"Uzunluk: {uzunluk:2d} | Şifre: {sifre[:20]:20s} | Güç: {analiz['gucluk']:12s} | Entropi: {analiz['entropi_bit']:6.2f} bit | Kırılma: {analiz['kırılma_tahmini']}")

print()

# Test 2: Farklı karakter setleri
print("2. TEST: Farklı Karakter Setleri ile Şifre Gücü")
print("-" * 80)

testler = [
    ("Sadece küçük harf", {"kucuk_harf_kullan": True, "buyuk_harf_kullan": False, "rakam_kullan": False, "ozel_karakter_kullan": False}),
    ("Küçük + Büyük harf", {"kucuk_harf_kullan": True, "buyuk_harf_kullan": True, "rakam_kullan": False, "ozel_karakter_kullan": False}),
    ("Harf + Rakam", {"kucuk_harf_kullan": True, "buyuk_harf_kullan": True, "rakam_kullan": True, "ozel_karakter_kullan": False}),
    ("Tüm karakterler", {"kucuk_harf_kullan": True, "buyuk_harf_kullan": True, "rakam_kullan": True, "ozel_karakter_kullan": True}),
]

for isim, ayarlar in testler:
    sifre = uretici.sifre_uret(uzunluk=16, **ayarlar)
    analiz = uretici.sifre_gucu_hesapla(sifre)
    print(f"{isim:25s} | Güç: {analiz['gucluk']:12s} | Entropi: {analiz['entropi_bit']:6.2f} bit | Çeşitlilik: {analiz['karakter_cesitliligi']:3d}")

print()

# Test 3: Çoklu şifre üretimi ve güç analizi
print("3. TEST: Çoklu Şifre Üretimi ve Güç Karşılaştırması")
print("-" * 80)

sifreler = uretici.coklu_sifre_uret(10, uzunluk=16)
gucluk_dagilimi = {"Çok Güçlü": 0, "Güçlü": 0, "Orta": 0, "Zayıf": 0, "Çok Zayıf": 0}
toplam_entropi = 0

for i, sifre in enumerate(sifreler, 1):
    analiz = uretici.sifre_gucu_hesapla(sifre)
    gucluk_dagilimi[analiz['gucluk']] = gucluk_dagilimi.get(analiz['gucluk'], 0) + 1
    toplam_entropi += analiz['entropi_bit']
    print(f"{i:2d}. {sifre} | {analiz['gucluk']:12s} | {analiz['entropi_bit']:6.2f} bit")

print()
print("Güçlük Dağılımı:")
for gucluk, sayi in gucluk_dagilimi.items():
    if sayi > 0:
        print(f"  {gucluk:12s}: {sayi} adet")
print(f"Ortalama Entropi: {toplam_entropi/len(sifreler):.2f} bit")

print()

# Test 4: Zayıf şifre örnekleri ve analiz
print("4. TEST: Zayıf Şifre Örnekleri ve Analiz")
print("-" * 80)

zayif_sifreler = [
    "12345678",
    "password",
    "qwerty123",
    "abc12345",
    "11111111"
]

for sifre in zayif_sifreler:
    analiz = uretici.sifre_gucu_hesapla(sifre)
    print(f"Şifre: {sifre:15s} | Güç: {analiz['gucluk']:12s} | Entropi: {analiz['entropi_bit']:6.2f} bit | Kırılma: {analiz['kırılma_tahmini']}")
    if analiz['tekrar_eden_karakter'] > 0:
        print(f"  ⚠️  Tekrar: {analiz['tekrar_eden_karakter']} karakter ({analiz['tekrar_orani']}%)")
    if analiz['ardısık_karakter'] > 0:
        print(f"  ⚠️  Ardışık: {analiz['ardısık_karakter']} adet")

print()

# Test 5: Güçlü şifre örnekleri
print("5. TEST: Güçlü Şifre Örnekleri")
print("-" * 80)

guclu_sifreler = uretici.coklu_sifre_uret(5, uzunluk=32)
for i, sifre in enumerate(guclu_sifreler, 1):
    analiz = uretici.sifre_gucu_hesapla(sifre)
    print(f"{i}. {sifre}")
    print(f"   Güç: {analiz['gucluk']} | Entropi: {analiz['entropi_bit']:.2f} bit | Kırılma: {analiz['kırılma_tahmini']}")
    print(f"   Karakter Çeşitliliği: {analiz['karakter_cesitliligi']} | Setler: {analiz['karakter_seti_sayisi']}/4")
    print()

print("=" * 80)
print("✅ TÜM TESTLER TAMAMLANDI!")
print("=" * 80)

