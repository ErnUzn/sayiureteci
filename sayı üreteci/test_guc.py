from guclu_sifre_uretici import GucluSifreUretici

print("=" * 80)
print("ŞİFRE GÜCÜ KONTROL TESTİ")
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

# Test 2: Çoklu şifre
print("2. TEST: Çoklu Şifre Üretimi")
print("-" * 80)

sifreler = uretici.coklu_sifre_uret(5, uzunluk=16)
for i, sifre in enumerate(sifreler, 1):
    analiz = uretici.sifre_gucu_hesapla(sifre)
    print(f"{i}. {sifre} | Güç: {analiz['gucluk']:12s} | Entropi: {analiz['entropi_bit']:6.2f} bit")

print()

# Test 3: Zayıf şifreler
print("3. TEST: Zayıf Şifre Analizi")
print("-" * 80)

zayif_sifreler = ["12345678", "password", "qwerty123"]
for sifre in zayif_sifreler:
    analiz = uretici.sifre_gucu_hesapla(sifre)
    print(f"Şifre: {sifre:15s} | Güç: {analiz['gucluk']:12s} | Entropi: {analiz['entropi_bit']:6.2f} bit | Kırılma: {analiz['kırılma_tahmini']}")

print()
print("=" * 80)
print("TEST TAMAMLANDI!")
print("=" * 80)

