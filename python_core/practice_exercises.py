"""
===========================================
PYTHON CORE PRACTICE EXERCISES
Murakkab misollar va yechimlar
===========================================
"""

# ===========================================
# EXERCISE 1: Class bilan Calculator
# ===========================================

class Kalkulyator:
    """To'liq funksionallikli kalkulyator"""
    
    def __init__(self):
        self.history = []
    
    def qoshish(self, a, b):
        natija = a + b
        self.history.append(f"{a} + {b} = {natija}")
        return natija
    
    def ayirish(self, a, b):
        natija = a - b
        self.history.append(f"{a} - {b} = {natija}")
        return natija
    
    def kopaytirish(self, a, b):
        natija = a * b
        self.history.append(f"{a} * {b} = {natija}")
        return natija
    
    def bolish(self, a, b):
        if b == 0:
            raise ValueError("Nolga bo'lish mumkin emas!")
        natija = a / b
        self.history.append(f"{a} / {b} = {natija}")
        return natija
    
    def tarixni_ko_rsat(self):
        for amal in self.history:
            print(amal)

# Test
calc = Kalkulyator()
print(calc.qoshish(10, 5))
print(calc.ayirish(10, 3))
print(calc.kopaytirish(4, 7))
print(calc.bolish(20, 4))
calc.tarixni_ko_rsat()


# ===========================================
# EXERCISE 2: Bank Account Class
# ===========================================

class BankHisob:
    """Bank hisob class - Encapsulation misoli"""
    
    def __init__(self, ism, boshlangich_balans=0):
        self.ism = ism
        self.__balans = boshlangich_balans
        self.__tarix = []
    
    def balansni_ol(self):
        return self.__balans
    
    def pul_qosh(self, miqdor):
        if miqdor > 0:
            self.__balans += miqdor
            self.__tarix.append(f"+{miqdor}: Balans = {self.__balans}")
            return True
        return False
    
    def pul_ol(self, miqdor):
        if 0 < miqdor <= self.__balans:
            self.__balans -= miqdor
            self.__tarix.append(f"-{miqdor}: Balans = {self.__balans}")
            return True
        return False
    
    def tarixni_ko_rsat(self):
        for amal in self.__tarix:
            print(amal)

hisob = BankHisob("Ali", 1000)
hisob.pul_qosh(500)
hisob.pul_ol(200)
print(f"Balans: {hisob.balansni_ol()}")


# ===========================================
# EXERCISE 3: Matrix Class
# ===========================================

class Matrix:
    """Matrix class - Dunder methods bilan"""
    
    def __init__(self, ma_lumot):
        self.ma_lumot = ma_lumot
        self.rows = len(ma_lumot)
        self.cols = len(ma_lumot[0]) if ma_lumot else 0
    
    def __str__(self):
        return '\n'.join([' '.join(map(str, row)) for row in self.ma_lumot])
    
    def __add__(self, other):
        if self.rows != other.rows or self.cols != other.cols:
            raise ValueError("Matrix o'lchamlari mos kelmaydi!")
        natija = []
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                row.append(self.ma_lumot[i][j] + other.ma_lumot[i][j])
            natija.append(row)
        return Matrix(natija)
    
    def __mul__(self, other):
        if isinstance(other, (int, float)):
            # Scalar multiplication
            natija = []
            for i in range(self.rows):
                row = [self.ma_lumot[i][j] * other for j in range(self.cols)]
                natija.append(row)
            return Matrix(natija)
        else:
            # Matrix multiplication
            if self.cols != other.rows:
                raise ValueError("Matrix o'lchamlari mos kelmaydi!")
            natija = []
            for i in range(self.rows):
                row = []
                for j in range(other.cols):
                    summa = 0
                    for k in range(self.cols):
                        summa += self.ma_lumot[i][k] * other.ma_lumot[k][j]
                    row.append(summa)
                natija.append(row)
            return Matrix(natija)
    
    def __getitem__(self, index):
        return self.ma_lumot[index]

m1 = Matrix([[1, 2], [3, 4]])
m2 = Matrix([[5, 6], [7, 8]])
print("Matrix 1:")
print(m1)
print("\nMatrix 2:")
print(m2)
print("\nQo'shish:")
print(m1 + m2)
print("\nKopaytirish (scalar):")
print(m1 * 2)


# ===========================================
# EXERCISE 4: Decorator bilan Performance Monitor
# ===========================================

import time
from functools import wraps

def performance_monitor(func):
    """Funksiya ishlash vaqtini o'lchaydigan dekorator"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        natija = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} {end - start:.4f} soniyada bajarildi")
        return natija
    return wrapper

def memory_monitor(func):
    """Xotira ishlatishini o'lchaydigan dekorator"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        import sys
        start_size = sys.getsizeof(args) + sys.getsizeof(kwargs)
        natija = func(*args, **kwargs)
        end_size = sys.getsizeof(natija)
        print(f"{func.__name__} xotira: {end_size - start_size} bytes")
        return natija
    return wrapper

@performance_monitor
@memory_monitor
def sekin_hisobla(n):
    """Sekin ishlaydigan funksiya"""
    jami = 0
    for i in range(n):
        jami += i ** 2
    return jami

sekin_hisobla(1000000)


# ===========================================
# EXERCISE 5: Generator bilan Fibonacci
# ===========================================

def fibonacci_generator(n):
    """Fibonacci generator"""
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1

def fibonacci_infinite():
    """Cheksiz Fibonacci generator"""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

# Cheklangan generator
print("Fibonacci (10 ta):")
for num in fibonacci_generator(10):
    print(num, end=" ")
print()

# Cheksiz generator (birinchi 15 tasi)
print("\nFibonacci (cheksiz, 15 ta):")
fib = fibonacci_infinite()
for _ in range(15):
    print(next(fib), end=" ")
print()


# ===========================================
# EXERCISE 6: Complex Data Processing
# ===========================================

class Ma_lumotlarTahlili:
    """Ma'lumotlar tahlili class"""
    
    def __init__(self, ma_lumotlar):
        self.ma_lumotlar = ma_lumotlar
    
    def statistikalar(self):
        """Statistik ma'lumotlar"""
        if not self.ma_lumotlar:
            return {}
        
        return {
            "min": min(self.ma_lumotlar),
            "max": max(self.ma_lumotlar),
            "o'rtacha": sum(self.ma_lumotlar) / len(self.ma_lumotlar),
            "yig'indi": sum(self.ma_lumotlar),
            "soni": len(self.ma_lumotlar)
        }
    
    def moda(self):
        """Moda (eng ko'p takrorlanuvchi)"""
        from collections import Counter
        counter = Counter(self.ma_lumotlar)
        return counter.most_common(1)[0][0]
    
    def median(self):
        """Median"""
        sorted_data = sorted(self.ma_lumotlar)
        n = len(sorted_data)
        if n % 2 == 0:
            return (sorted_data[n//2 - 1] + sorted_data[n//2]) / 2
        return sorted_data[n//2]
    
    def standart_chetlanish(self):
        """Standart chetlanish"""
        import math
        o_rtacha = sum(self.ma_lumotlar) / len(self.ma_lumotlar)
        kvadratlar_yigindisi = sum((x - o_rtacha) ** 2 for x in self.ma_lumotlar)
        return math.sqrt(kvadratlar_yigindisi / len(self.ma_lumotlar))

tahlil = Ma_lumotlarTahlili([1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 10])
print("Statistikalar:")
for kalit, qiymat in tahlil.statistikalar().items():
    print(f"{kalit}: {qiymat}")
print(f"Moda: {tahlil.moda()}")
print(f"Median: {tahlil.median()}")
print(f"Standart chetlanish: {tahlil.standart_chetlanish():.2f}")


# ===========================================
# EXERCISE 7: File Handler Class
# ===========================================

class FaylBoshqaruvchi:
    """Fayl boshqaruvchi class"""
    
    def __init__(self, fayl_nomi):
        self.fayl_nomi = fayl_nomi
    
    def __enter__(self):
        self.fayl = open(self.fayl_nomi, 'r+', encoding='utf-8')
        return self.fayl
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if hasattr(self, 'fayl'):
            self.fayl.close()
        return False
    
    def oqish(self):
        """Faylni o'qish"""
        with open(self.fayl_nomi, 'r', encoding='utf-8') as f:
            return f.read()
    
    def yozish(self, ma_lumot):
        """Faylga yozish"""
        with open(self.fayl_nomi, 'w', encoding='utf-8') as f:
            f.write(ma_lumot)
    
    def qoshish(self, ma_lumot):
        """Faylga qo'shish"""
        with open(self.fayl_nomi, 'a', encoding='utf-8') as f:
            f.write(ma_lumot)

# Test (fayl yaratish kerak)
# fayl = FaylBoshqaruvchi("test.txt")
# fayl.yozish("Salom Python!")
# print(fayl.oqish())


# ===========================================
# EXERCISE 8: Sorting Algorithms
# ===========================================

class SaralashAlgoritmlari:
    """Turli saralash algoritmlari"""
    
    @staticmethod
    def bubble_sort(arr):
        """Bubble sort"""
        n = len(arr)
        arr = arr.copy()
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr
    
    @staticmethod
    def quick_sort(arr):
        """Quick sort"""
        if len(arr) <= 1:
            return arr
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return SaralashAlgoritmlari.quick_sort(left) + middle + SaralashAlgoritmlari.quick_sort(right)
    
    @staticmethod
    def merge_sort(arr):
        """Merge sort"""
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = SaralashAlgoritmlari.merge_sort(arr[:mid])
        right = SaralashAlgoritmlari.merge_sort(arr[mid:])
        
        return SaralashAlgoritmlari._merge(left, right)
    
    @staticmethod
    def _merge(left, right):
        """Merge helper"""
        natija = []
        i, j = 0, 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                natija.append(left[i])
                i += 1
            else:
                natija.append(right[j])
                j += 1
        natija.extend(left[i:])
        natija.extend(right[j:])
        return natija

saralash = SaralashAlgoritmlari()
test_arr = [64, 34, 25, 12, 22, 11, 90]
print(f"Original: {test_arr}")
print(f"Bubble sort: {saralash.bubble_sort(test_arr)}")
print(f"Quick sort: {saralash.quick_sort(test_arr)}")
print(f"Merge sort: {saralash.merge_sort(test_arr)}")


# ===========================================
# EXERCISE 9: Observer Pattern
# ===========================================

class Observer:
    """Observer interface"""
    def update(self, ma_lumot):
        raise NotImplementedError

class Subject:
    """Subject class"""
    def __init__(self):
        self._observers = []
    
    def attach(self, observer):
        self._observers.append(observer)
    
    def detach(self, observer):
        self._observers.remove(observer)
    
    def notify(self, ma_lumot):
        for observer in self._observers:
            observer.update(ma_lumot)

class EmailObserver(Observer):
    def __init__(self, email):
        self.email = email
    
    def update(self, ma_lumot):
        print(f"Email {self.email} ga yuborildi: {ma_lumot}")

class SMSObserver(Observer):
    def __init__(self, telefon):
        self.telefon = telefon
    
    def update(self, ma_lumot):
        print(f"SMS {self.telefon} ga yuborildi: {ma_lumot}")

# Test
subject = Subject()
email_obs = EmailObserver("ali@example.com")
sms_obs = SMSObserver("+998901234567")

subject.attach(email_obs)
subject.attach(sms_obs)

subject.notify("Yangi xabar!")


# ===========================================
# EXERCISE 10: Complex Class Hierarchy
# ===========================================

from abc import ABC, abstractmethod

class Hayvon(ABC):
    """Abstract base class"""
    
    def __init__(self, nom, yosh):
        self.nom = nom
        self.yosh = yosh
    
    @abstractmethod
    def ovoz_chiqar(self):
        pass
    
    def ma_lumot(self):
        print(f"{self.nom}, {self.yosh} yoshda")

class Sutemizuvchi(Hayvon):
    """Sutemizuvchi hayvonlar"""
    
    def __init__(self, nom, yosh, sut_ichish=True):
        super().__init__(nom, yosh)
        self.sut_ichish = sut_ichish

class Mushuk(Sutemizuvchi):
    def ovoz_chiqar(self):
        print("Miyov-miyov!")
    
    def mushukcha_metod(self):
        print("Mushukcha metod")

class Kuchuk(Sutemizuvchi):
    def ovoz_chiqar(self):
        print("Vov-vov!")
    
    def kuchukcha_metod(self):
        print("Kuchukcha metod")

class Qush(Hayvon):
    """Qushlar"""
    
    def __init__(self, nom, yosh, qanot_uzunligi):
        super().__init__(nom, yosh)
        self.qanot_uzunligi = qanot_uzunligi
    
    def ovoz_chiqar(self):
        print("Chirq-chirq!")
    
    def uchish(self):
        print(f"{self.nom} uchmoqda!")

# Polymorphism misoli
hayvonlar = [
    Mushuk("Mosh", 3),
    Kuchuk("Rex", 5),
    Qush("Qushcha", 2, 10)
]

for hayvon in hayvonlar:
    hayvon.ma_lumot()
    hayvon.ovoz_chiqar()
    print()


print("="*60)
print("PRACTICE EXERCISES YAKUNLANDI!")
print("="*60)

