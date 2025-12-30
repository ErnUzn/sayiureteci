# -*- coding: utf-8 -*-
from guclu_sifre_uretici import GucluSifreUretici

uretici = GucluSifreUretici()

print("=" * 80)
print("SIFRE GUCU KONTROL TESTI")
print("=" * 80)
print()

print("1. TEST: Farkli Uzunluklarda Sifre Gucu")
print("-" * 80)

for uzunluk in [8, 12, 16, 20, 32]:
    sifre = uretici.sifre_uret(uzunluk=uzunluk)
    analiz = uretici.sifre_gucu_hesapla(sifre)
    print(f"Uzunluk: {uzunluk:2d} | Sifre: {sifre[:25]:25s} | Gucluk: {analiz['gucluk']:12s} | Entropi: {analiz['entropi_bit']:6.2f} bit")

print()
print("2. TEST: Coklu Sifre Uretimi")
print("-" * 80)

sifreler = uretici.coklu_sifre_uret(5, uzunluk=16)
for i, sifre in enumerate(sifreler, 1):
    analiz = uretici.sifre_gucu_hesapla(sifre)
    print(f"{i}. {sifre} | Gucluk: {analiz['gucluk']:12s} | Entropi: {analiz['entropi_bit']:6.2f} bit | Kirilma: {analiz['kırılma_tahmini']}")

print()
print("3. TEST: Zayif Sifre Analizi")
print("-" * 80)

zayif_sifreler = ["12345678", "password", "qwerty123", "abc12345"]
for sifre in zayif_sifreler:
    analiz = uretici.sifre_gucu_hesapla(sifre)
    print(f"Sifre: {sifre:15s} | Gucluk: {analiz['gucluk']:12s} | Entropi: {analiz['entropi_bit']:6.2f} bit | Kirilma: {analiz['kırılma_tahmini']}")

print()
print("=" * 80)
print("TEST TAMAMLANDI!")
print("=" * 80)

