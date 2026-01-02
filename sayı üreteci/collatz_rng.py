"""
Collatz Sanısı Tabanlı Rastgele Sayı Üreteci
Bilgi Sistemleri Güvenliği - RNG Algoritması

Collatz Sanısı:
- Eğer n çift ise: n/2
- Eğer n tek ise: 3n + 1
"""

import secrets
import math
import time
from typing import List, Optional, Tuple


class CollatzRNG:
    """
    Collatz Sanısı tabanlı rastgele sayı üreteci
    """
    
    def __init__(self, seed: Optional[int] = None):
        """
        Collatz RNG başlatıcı
        
        Args:
            seed: Başlangıç değeri (None ise güvenli rastgele seed)
        """
        if seed is None:
            # Güvenli rastgele seed üret
            self.seed = secrets.randbelow(2**31 - 1) + 1
        else:
            self.seed = abs(seed) if seed != 0 else 1
        
        self.current_value = self.seed
        self.step_count = 0
        self.max_iterations = 1000  # Sonsuz döngüyü önlemek için
    
    def collatz_step(self, n: int) -> int:
        """
        Collatz fonksiyonunu bir adım uygular
        
        Args:
            n: Mevcut değer
            
        Returns:
            Bir sonraki Collatz değeri
        """
        if n % 2 == 0:
            return n // 2
        else:
            return 3 * n + 1
    
    def next(self) -> int:
        """
        Bir sonraki rastgele sayıyı üretir (Collatz dizisinden)
        
        Returns:
            Rastgele sayı
        """
        if self.step_count >= self.max_iterations:
            # Yeni seed ile baştan başla
            self.current_value = secrets.randbelow(2**31 - 1) + 1
            self.step_count = 0
        
        self.current_value = self.collatz_step(self.current_value)
        self.step_count += 1
        
        # Eğer 1'e ulaştıysa yeni seed ile başla
        if self.current_value == 1:
            self.current_value = secrets.randbelow(2**31 - 1) + 1
            self.step_count = 0
        
        return self.current_value
    
    def generate(self, count: int) -> List[int]:
        """
        Belirtilen sayıda rastgele sayı üretir
        
        Args:
            count: Üretilecek sayı adedi
            
        Returns:
            Rastgele sayı listesi
        """
        return [self.next() for _ in range(count)]
    
    def generate_range(self, count: int, min_val: int, max_val: int) -> List[int]:
        """
        Belirli aralıkta rastgele sayılar üretir
        
        Args:
            count: Üretilecek sayı adedi
            min_val: Minimum değer
            max_val: Maximum değer
            
        Returns:
            Belirtilen aralıkta rastgele sayılar
        """
        numbers = []
        for _ in range(count):
            raw_value = self.next()
            # Modulo ile aralığa sığdır
            scaled_value = (raw_value % (max_val - min_val + 1)) + min_val
            numbers.append(scaled_value)
        return numbers
    
    def generate_bits(self, bit_count: int) -> List[int]:
        """
        Bit bit rastgele sayı üretir
        
        Args:
            bit_count: Üretilecek bit sayısı
            
        Returns:
            Bit listesi (0 veya 1)
        """
        bits = []
        for _ in range(bit_count):
            value = self.next()
            bits.append(value % 2)
        return bits
    
    def collatz_sequence(self, start: int, max_steps: int = 100) -> List[int]:
        """
        Collatz dizisini üretir (analiz için)
        
        Args:
            start: Başlangıç değeri
            max_steps: Maksimum adım sayısı
            
        Returns:
            Collatz dizisi
        """
        sequence = [start]
        current = start
        steps = 0
        
        while current != 1 and steps < max_steps:
            current = self.collatz_step(current)
            sequence.append(current)
            steps += 1
        
        return sequence
    
    def reset(self, new_seed: Optional[int] = None):
        """
        RNG'yi sıfırlar ve yeni seed ile başlatır
        
        Args:
            new_seed: Yeni seed değeri (None ise güvenli rastgele)
        """
        if new_seed is None:
            self.seed = secrets.randbelow(2**31 - 1) + 1
        else:
            self.seed = abs(new_seed) if new_seed != 0 else 1
        
        self.current_value = self.seed
        self.step_count = 0


class CollatzPasswordGenerator:
    """
    Collatz RNG kullanarak şifre üreten sınıf
    """
    
    def __init__(self):
        self.kucuk_harf = "abcdefghijklmnopqrstuvwxyz"
        self.buyuk_harf = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.rakamlar = "0123456789"
        self.ozel_karakterler = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    
    def generate_password(
        self,
        length: int = 16,
        use_lowercase: bool = True,
        use_uppercase: bool = True,
        use_digits: bool = True,
        use_special: bool = True,
        seed: Optional[int] = None
    ) -> str:
        """
        Collatz RNG kullanarak şifre üretir
        
        Args:
            length: Şifre uzunluğu
            use_lowercase: Küçük harf kullan
            use_uppercase: Büyük harf kullan
            use_digits: Rakam kullan
            use_special: Özel karakter kullan
            seed: Seed değeri (None ise güvenli rastgele)
            
        Returns:
            Üretilen şifre
        """
        if length < 8:
            raise ValueError("Şifre uzunluğu en az 8 karakter olmalıdır")
        
        # Karakter setini oluştur
        char_set = ""
        if use_lowercase:
            char_set += self.kucuk_harf
        if use_uppercase:
            char_set += self.buyuk_harf
        if use_digits:
            char_set += self.rakamlar
        if use_special:
            char_set += self.ozel_karakterler
        
        if not char_set:
            raise ValueError("En az bir karakter seti seçilmelidir")
        
        # Collatz RNG oluştur
        rng = CollatzRNG(seed=seed)
        
        # Şifre üret
        password = ""
        for _ in range(length):
            random_index = rng.next() % len(char_set)
            password += char_set[random_index]
        
        # Güvenlik kontrolü: Her setten en az bir karakter olmalı
        if use_lowercase and not any(c in password for c in self.kucuk_harf):
            password = self._ensure_char_set(password, self.kucuk_harf, char_set, rng)
        if use_uppercase and not any(c in password for c in self.buyuk_harf):
            password = self._ensure_char_set(password, self.buyuk_harf, char_set, rng)
        if use_digits and not any(c in password for c in self.rakamlar):
            password = self._ensure_char_set(password, self.rakamlar, char_set, rng)
        if use_special and not any(c in password for c in self.ozel_karakterler):
            password = self._ensure_char_set(password, self.ozel_karakterler, char_set, rng)
        
        return password
    
    def _ensure_char_set(self, password: str, required_set: str, all_chars: str, rng: CollatzRNG) -> str:
        """Her karakter setinden en az bir karakter olduğundan emin olur"""
        password_list = list(password)
        position = rng.next() % len(password_list)
        password_list[position] = required_set[rng.next() % len(required_set)]
        return ''.join(password_list)
    
    def analyze_password_strength(self, password: str) -> dict:
        """
        Şifre gücünü analiz eder
        
        Args:
            password: Analiz edilecek şifre
            
        Returns:
            Analiz sonuçları
        """
        length = len(password)
        has_lower = any(c in self.kucuk_harf for c in password)
        has_upper = any(c in self.buyuk_harf for c in password)
        has_digit = any(c in self.rakamlar for c in password)
        has_special = any(c in self.ozel_karakterler for c in password)
        
        char_variety = sum([has_lower, has_upper, has_digit, has_special])
        
        # Karakter çeşitliliği hesapla
        total_chars = 0
        if has_lower:
            total_chars += 26
        if has_upper:
            total_chars += 26
        if has_digit:
            total_chars += 10
        if has_special:
            total_chars += len(self.ozel_karakterler)
        
        # Entropi hesapla
        if total_chars > 0:
            entropy = length * math.log2(total_chars)
        else:
            entropy = 0
        
        # Güç seviyesi
        if entropy >= 128:
            strength = "Çok Güçlü"
            score = 5
        elif entropy >= 80:
            strength = "Güçlü"
            score = 4
        elif entropy >= 60:
            strength = "Orta"
            score = 3
        elif entropy >= 40:
            strength = "Zayıf"
            score = 2
        else:
            strength = "Çok Zayıf"
            score = 1
        
        # Tekrar kontrolü
        unique_chars = len(set(password))
        repeat_count = length - unique_chars
        repeat_ratio = (repeat_count / length * 100) if length > 0 else 0
        
        return {
            "length": length,
            "entropy": round(entropy, 2),
            "strength": strength,
            "score": score,
            "char_variety": char_variety,
            "total_chars": total_chars,
            "has_lower": has_lower,
            "has_upper": has_upper,
            "has_digit": has_digit,
            "has_special": has_special,
            "repeat_count": repeat_count,
            "repeat_ratio": round(repeat_ratio, 1)
        }


def main():
    """Ana program - Interaktif menü"""
    print("=" * 70)
    print("🔢 COLLATZ SANISI TABANLI RASTGELE SAYI ÜRETECİ")
    print("=" * 70)
    print()
    print("Collatz Sanısı:")
    print("  - Eğer sayı çift ise: n/2")
    print("  - Eğer sayı tek ise: 3n + 1")
    print()
    
    rng = CollatzRNG()
    password_gen = CollatzPasswordGenerator()
    
    while True:
        print("\n" + "-" * 70)
        print("MENÜ:")
        print("1. Rastgele sayı üret")
        print("2. Rastgele sayı dizisi üret")
        print("3. Belirli aralıkta sayı üret")
        print("4. Şifre oluştur")
        print("5. Çoklu şifre oluştur")
        print("6. Şifre gücü analiz et")
        print("7. Collatz dizisi göster")
        print("8. Seed değiştir")
        print("0. Çıkış")
        print("-" * 70)
        
        choice = input("Seçiminiz (0-8): ").strip()
        
        if choice == "0":
            print("\n👋 Güle güle!")
            break
        
        elif choice == "1":
            try:
                seed_input = input("Seed değeri (Enter = otomatik): ").strip()
                seed = int(seed_input) if seed_input else None
                rng.reset(seed)
                number = rng.next()
                print(f"\n✅ Rastgele Sayı: {number}")
                print(f"   Seed: {rng.seed}")
            except ValueError:
                print("❌ Geçersiz seed değeri!")
        
        elif choice == "2":
            try:
                count = int(input("Kaç sayı üretilsin? "))
                seed_input = input("Seed değeri (Enter = otomatik): ").strip()
                seed = int(seed_input) if seed_input else None
                rng.reset(seed)
                numbers = rng.generate(count)
                print(f"\n✅ {count} adet rastgele sayı:")
                print(numbers)
                print(f"   Seed: {rng.seed}")
            except ValueError:
                print("❌ Geçersiz değer!")
        
        elif choice == "3":
            try:
                count = int(input("Kaç sayı üretilsin? "))
                min_val = int(input("Minimum değer: "))
                max_val = int(input("Maximum değer: "))
                seed_input = input("Seed değeri (Enter = otomatik): ").strip()
                seed = int(seed_input) if seed_input else None
                rng.reset(seed)
                numbers = rng.generate_range(count, min_val, max_val)
                print(f"\n✅ {count} adet rastgele sayı ({min_val}-{max_val}):")
                print(numbers)
                print(f"   Seed: {rng.seed}")
            except ValueError:
                print("❌ Geçersiz değer!")
        
        elif choice == "4":
            try:
                length = int(input("Şifre uzunluğu (önerilen: 16-32): ") or "16")
                use_lower = input("Küçük harf kullan? (E/h): ").lower() != 'h'
                use_upper = input("Büyük harf kullan? (E/h): ").lower() != 'h'
                use_digit = input("Rakam kullan? (E/h): ").lower() != 'h'
                use_special = input("Özel karakter kullan? (E/h): ").lower() != 'h'
                seed_input = input("Seed değeri (Enter = otomatik): ").strip()
                seed = int(seed_input) if seed_input else None
                
                password = password_gen.generate_password(
                    length=length,
                    use_lowercase=use_lower,
                    use_uppercase=use_upper,
                    use_digits=use_digit,
                    use_special=use_special,
                    seed=seed
                )
                
                print(f"\n✅ Oluşturulan Şifre: {password}")
                analysis = password_gen.analyze_password_strength(password)
                print(f"\n📊 ŞİFRE GÜCÜ ANALİZİ:")
                print(f"   Güç Seviyesi: {analysis['strength']} ({'⭐' * analysis['score']})")
                print(f"   Entropi: {analysis['entropi']} bit")
                print(f"   Uzunluk: {analysis['length']} karakter")
                print(f"   Karakter Çeşitliliği: {analysis['total_chars']} farklı karakter")
                print(f"   Kullanılan Setler: {analysis['char_variety']}/4")
                if analysis['repeat_count'] > 0:
                    print(f"   ⚠️  Tekrar eden karakter: {analysis['repeat_count']} ({analysis['repeat_ratio']}%)")
                
            except ValueError as e:
                print(f"❌ Hata: {e}")
        
        elif choice == "5":
            try:
                count = int(input("Kaç şifre oluşturulsun? "))
                length = int(input("Şifre uzunluğu: ") or "16")
                seed_input = input("Seed değeri (Enter = otomatik): ").strip()
                seed = int(seed_input) if seed_input else None
                
                passwords = []
                for i in range(count):
                    # Her şifre için farklı seed kullan
                    current_seed = seed + i if seed else None
                    pwd = password_gen.generate_password(length=length, seed=current_seed)
                    passwords.append(pwd)
                
                print(f"\n✅ {count} adet şifre oluşturuldu:")
                for i, pwd in enumerate(passwords, 1):
                    analysis = password_gen.analyze_password_strength(pwd)
                    print(f"{i}. {pwd} | Güç: {analysis['strength']} ({analysis['entropi']} bit)")
                
            except ValueError as e:
                print(f"❌ Hata: {e}")
        
        elif choice == "6":
            password = input("\nAnaliz edilecek şifreyi girin: ")
            analysis = password_gen.analyze_password_strength(password)
            
            print("\n📊 ŞİFRE GÜCÜ ANALİZİ:")
            print(f"Uzunluk: {analysis['length']} karakter")
            print(f"Entropi: {analysis['entropi']} bit")
            print(f"Güç Seviyesi: {analysis['strength']} ({'⭐' * analysis['score']})")
            print(f"Karakter Çeşitliliği: {analysis['total_chars']} farklı karakter")
            print(f"Kullanılan karakter setleri: {analysis['char_variety']}/4")
            print(f"  - Küçük harf: {'✅' if analysis['has_lower'] else '❌'}")
            print(f"  - Büyük harf: {'✅' if analysis['has_upper'] else '❌'}")
            print(f"  - Rakam: {'✅' if analysis['has_digit'] else '❌'}")
            print(f"  - Özel karakter: {'✅' if analysis['has_special'] else '❌'}")
            if analysis['repeat_count'] > 0:
                print(f"⚠️  Tekrar eden karakter: {analysis['repeat_count']} ({analysis['repeat_ratio']}%)")
        
        elif choice == "7":
            try:
                start = int(input("Başlangıç değeri: "))
                max_steps = int(input("Maksimum adım sayısı (Enter = 100): ") or "100")
                sequence = rng.collatz_sequence(start, max_steps)
                print(f"\n📈 Collatz Dizisi (başlangıç: {start}):")
                print(f"   Adım sayısı: {len(sequence) - 1}")
                print(f"   Dizi: {sequence[:20]}{'...' if len(sequence) > 20 else ''}")
                if sequence[-1] == 1:
                    print("   ✅ 1'e ulaşıldı!")
                else:
                    print(f"   ⚠️  Maksimum adım sayısına ulaşıldı (son değer: {sequence[-1]})")
            except ValueError:
                print("❌ Geçersiz değer!")
        
        elif choice == "8":
            try:
                new_seed = int(input("Yeni seed değeri: "))
                rng.reset(new_seed)
                print(f"✅ Seed değiştirildi: {rng.seed}")
            except ValueError:
                print("❌ Geçersiz seed değeri!")
        
        else:
            print("❌ Geçersiz seçim!")


if __name__ == "__main__":
    main()

