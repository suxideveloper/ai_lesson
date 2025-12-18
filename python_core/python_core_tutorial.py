"""
===========================================
MEGA PYTHON CORE TUTORIAL
Barcha asosiy mavzular misollar bilan
===========================================
"""

# ===========================================
# 1. FUNCTIONS (FUNKSIYALAR)
# ===========================================

# 1.1 Oddiy funksiya
def salom_ber():
    """Oddiy funksiya - parametr olmaydi"""
    print("Salom, Python!")

salom_ber()

# 1.2 Parametrli funksiya
def salom_ber(ism):
    """Parametr oladigan funksiya"""
    print(f"Salom, {ism}!")

salom_ber("Suhrob")

# 1.3 Return qaytaradigan funksiya
def yigindi(a, b):
    """Qiymat qaytaradigan funksiya"""
    return a + b

natija = yigindi(5, 3)
print(f"Yig'indi: {natija}")

# 1.4 Default parametrlar
def salom_ber(ism="Foydalanuvchi"):
    """Default parametr bilan funksiya"""
    print(f"Salom, {ism}!")

salom_ber()  # Default qiymat ishlatiladi
salom_ber("Ali")  # Yangi qiymat beriladi

# 1.5 *args - ko'p parametrlar
def yigindi(*sonlar):
    """Ko'p sonlarni qabul qiladigan funksiya"""
    jami = 0
    for son in sonlar:
        jami += son
    return jami

print(f"Yig'indi: {yigindi(1, 2, 3, 4, 5)}")

# 1.6 **kwargs - keyword arguments
def ma_lumot_chiqar(**kwargs):
    """Keyword argumentlar bilan ishlash"""
    for kalit, qiymat in kwargs.items():
        print(f"{kalit}: {qiymat}")

ma_lumot_chiqar(ism="Ali", yosh=25, shahar="Toshkent")

# 1.7 Lambda funksiya (anonim funksiya)
kvadrat = lambda x: x ** 2
print(f"5 ning kvadrati: {kvadrat(5)}")

# Lambda bilan map
sonlar = [1, 2, 3, 4, 5]
kvadratlar = list(map(lambda x: x**2, sonlar))
print(f"Kvadratlar: {kvadratlar}")

# Lambda bilan filter
juft_sonlar = list(filter(lambda x: x % 2 == 0, sonlar))
print(f"Juft sonlar: {juft_sonlar}")

# 1.8 Funksiya ichida for/while loop
def sonlarni_hisobla(ro_yxat):
    """Funksiya ichida for loop"""
    jami = 0
    for son in ro_yxat:
        jami += son
    return jami

def faktorial(n):
    """Funksiya ichida while loop"""
    natija = 1
    while n > 0:
        natija *= n
        n -= 1
    return natija

print(f"Faktorial 5: {faktorial(5)}")

def tub_sonlarni_top(n):
    """Murakkab misol: tub sonlarni topish"""
    tub_sonlar = []
    son = 2
    while len(tub_sonlar) < n:
        tub = True
        for i in range(2, int(son**0.5) + 1):
            if son % i == 0:
                tub = False
                break
        if tub:
            tub_sonlar.append(son)
        son += 1
    return tub_sonlar

print(f"Birinchi 10 ta tub son: {tub_sonlarni_top(10)}")


# ===========================================
# 2. DECORATORS (DEKORATORLAR)
# ===========================================

def vaqt_olchash_dekorator(func):
    """Funksiya ishlash vaqtini o'lchaydigan dekorator"""
    def wrapper(*args, **kwargs):
        import time
        boshlash = time.time()
        natija = func(*args, **kwargs)
        tugash = time.time()
        print(f"{func.__name__} funksiyasi {tugash - boshlash:.4f} soniyada bajarildi")
        return natija
    return wrapper

@vaqt_olchash_dekorator
def sekin_funksiya():
    """Sekin ishlaydigan funksiya"""
    import time
    time.sleep(1)
    return "Tugadi"

sekin_funksiya()

# Dekorator bilan parametrlar
def takrorlash(n):
    """Funksiyani n marta takrorlaydigan dekorator"""
    def dekorator(func):
        def wrapper(*args, **kwargs):
            for i in range(n):
                print(f"Takror {i+1}:")
                func(*args, **kwargs)
        return wrapper
    return dekorator

@takrorlash(3)
def salom():
    print("Salom!")

salom()

# ===========================================
# 3. GENERATORS (GENERATORLAR)
# ===========================================

def sonlar_generator(n):
    """Oddiy generator"""
    i = 0
    while i < n:
        yield i
        i += 1

# Generator ishlatish
for son in sonlar_generator(5):
    print(son)

# Generator expression
kvadratlar_gen = (x**2 for x in range(10))
print(list(kvadratlar_gen))

# Fibonacci generator
def fibonacci_generator(n):
    """Fibonacci sonlar generatori"""
    a, b = 0, 1
    count = 0
    while count < n:
        yield a
        a, b = b, a + b
        count += 1

print(f"Fibonacci: {list(fibonacci_generator(10))}")

# Memory efficient generator
def katta_ro_yxat_generator():
    """Katta ma'lumotlarni xotira tejamkor tarzda qaytaradi"""
    for i in range(1000000):
        yield i * 2

# Bu xotira tejamkor - faqat kerakli vaqtda qiymat yaratadi


# ===========================================
# 4. CLASSES (KLASSLAR)
# ===========================================

class Shaxs:
    """Oddiy class misoli"""
    
    # Class variable
    aholi_soni = 0
    
    def __init__(self, ism, yosh):
        """Constructor - dunder method"""
        self.ism = ism
        self.yosh = yosh
        Shaxs.aholi_soni += 1
    
    def ma_lumot_chiqar(self):
        """Instance method"""
        print(f"Ism: {self.ism}, Yosh: {self.yosh}")
    
    @classmethod
    def aholi_sonini_ol(cls):
        """Class method"""
        return cls.aholi_soni
    
    @staticmethod
    def yoshni_tekshir(yosh):
        """Static method"""
        return yosh >= 18

# Class ishlatish
shaxs1 = Shaxs("Ali", 25)
shaxs2 = Shaxs("Vali", 30)
shaxs1.ma_lumot_chiqar()
print(f"Aholi soni: {Shaxs.aholi_sonini_ol()}")


# ===========================================
# 5. DUNDER METHODS (MAGIC METHODS)
# ===========================================

class Vektor:
    """Dunder methodlar bilan class"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        """String ko'rinish (print uchun)"""
        return f"Vektor({self.x}, {self.y})"
    
    def __repr__(self):
        """Developer ko'rinish"""
        return f"Vektor({self.x}, {self.y})"
    
    def __add__(self, other):
        """+ operatori"""
        return Vektor(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        """- operatori"""
        return Vektor(self.x - other.x, self.y - other.y)
    
    def __mul__(self, skalyar):
        """* operatori"""
        return Vektor(self.x * skalyar, self.y * skalyar)
    
    def __eq__(self, other):
        """== operatori"""
        return self.x == other.x and self.y == other.y
    
    def __len__(self):
        """len() funksiyasi"""
        return int((self.x**2 + self.y**2)**0.5)
    
    def __getitem__(self, index):
        """Indexing []"""
        if index == 0:
            return self.x
        elif index == 1:
            return self.y
        else:
            raise IndexError("Index 0 yoki 1 bo'lishi kerak")
    
    def __call__(self):
        """Object ni funksiya kabi chaqirish"""
        return f"Vektor chaqirildi: ({self.x}, {self.y})"

v1 = Vektor(3, 4)
v2 = Vektor(1, 2)
print(f"v1: {v1}")
print(f"v1 + v2: {v1 + v2}")
print(f"v1 * 2: {v1 * 2}")
print(f"v1 == v2: {v1 == v2}")
print(f"v1 uzunligi: {len(v1)}")
print(f"v1[0]: {v1[0]}")
print(v1())


# ===========================================
# 6. ENCAPSULATION (INKAPSULYATSIYA)
# ===========================================

class BankHisob:
    """Encapsulation misoli"""
    
    def __init__(self, ism, balans):
        self.ism = ism
        self.__balans = balans  # Private attribute
    
    def balansni_ol(self):
        """Getter method"""
        return self.__balans
    
    def pul_qosh(self, miqdor):
        """Setter method"""
        if miqdor > 0:
            self.__balans += miqdor
            return True
        return False
    
    def pul_ol(self, miqdor):
        """Balansdan pul olish"""
        if 0 < miqdor <= self.__balans:
            self.__balans -= miqdor
            return True
        return False

hisob = BankHisob("Ali", 1000)
print(f"Balans: {hisob.balansni_ol()}")
hisob.pul_qosh(500)
print(f"Yangi balans: {hisob.balansni_ol()}")


# ===========================================
# 7. INHERITANCE (MEROS OLISH)
# ===========================================

class Hayvon:
    """Base class"""
    
    def __init__(self, nom, yosh):
        self.nom = nom
        self.yosh = yosh
    
    def ovoz_chiqar(self):
        print("Hayvon ovoz chiqaradi")
    
    def ma_lumot(self):
        print(f"{self.nom}, {self.yosh} yoshda")

class Mushuk(Hayvon):
    """Child class"""
    
    def ovoz_chiqar(self):
        print("Miyov-miyov!")
    
    def mushukcha_metod(self):
        print("Bu faqat mushuk uchun")

class Kuchuk(Hayvon):
    """Child class"""
    
    def ovoz_chiqar(self):
        print("Vov-vov!")

mushuk = Mushuk("Mosh", 3)
kuchuk = Kuchuk("Rex", 5)

mushuk.ovoz_chiqar()
kuchuk.ovoz_chiqar()


# ===========================================
# 8. POLYMORPHISM (POLIMORFIZM)
# ===========================================

class Shakl:
    """Polymorphism base class"""
    
    def yuzani_hisobla(self):
        raise NotImplementedError("Subclass tomonidan implement qilinishi kerak")
    
    def perimetr_hisobla(self):
        raise NotImplementedError("Subclass tomonidan implement qilinishi kerak")

class Uchburchak(Shakl):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def yuzani_hisobla(self):
        # Heron formulasi
        s = (self.a + self.b + self.c) / 2
        return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5
    
    def perimetr_hisobla(self):
        return self.a + self.b + self.c

class To_rtburchak(Shakl):
    def __init__(self, uzunlik, kenglik):
        self.uzunlik = uzunlik
        self.kenglik = kenglik
    
    def yuzani_hisobla(self):
        return self.uzunlik * self.kenglik
    
    def perimetr_hisobla(self):
        return 2 * (self.uzunlik + self.kenglik)

# Polymorphism ishlatish
shakllar = [
    Uchburchak(3, 4, 5),
    To_rtburchak(4, 5),
    Uchburchak(5, 6, 7)
]

for shakl in shakllar:
    print(f"Yuzasi: {shakl.yuzani_hisobla():.2f}")
    print(f"Perimetr: {shakl.perimetr_hisobla()}")


# ===========================================
# 9. ABSTRACTION (ABSTRAKTSIYA)
# ===========================================

from abc import ABC, abstractmethod

class Transport(ABC):
    """Abstract base class"""
    
    @abstractmethod
    def harakatlanish(self):
        pass
    
    @abstractmethod
    def toxtash(self):
        pass
    
    def umumiy_metod(self):
        print("Bu barcha transport uchun umumiy")

class Avtomobil(Transport):
    def harakatlanish(self):
        print("Avtomobil yurmoqda")
    
    def toxtash(self):
        print("Avtomobil to'xtadi")

class Velosiped(Transport):
    def harakatlanish(self):
        print("Velosiped yurmoqda")
    
    def toxtash(self):
        print("Velosiped to'xtadi")

# Transport()  # Xato - abstract classdan object yaratib bo'lmaydi
avto = Avtomobil()
avto.harakatlanish()


# ===========================================
# 10. DATA STRUCTURES
# ===========================================

# 10.1 LIST (RO'YXAT)
ro_yxat = [1, 2, 3, 4, 5]
ro_yxat.append(6)  # Oxiriga qo'shish
ro_yxat.insert(0, 0)  # Index ga qo'shish
ro_yxat.remove(3)  # Qiymatni olib tashlash
ro_yxat.pop()  # Oxirgi elementni olib tashlash
print(f"Ro'yxat: {ro_yxat}")

# List comprehension
kvadratlar = [x**2 for x in range(10)]
print(f"Kvadratlar: {kvadratlar}")

# Shartli list comprehension
juft_kvadratlar = [x**2 for x in range(10) if x % 2 == 0]
print(f"Juft kvadratlar: {juft_kvadratlar}")

# Nested list comprehension
matrix = [[i*j for j in range(3)] for i in range(3)]
print(f"Matrix: {matrix}")

# 10.2 TUPLE (KORTEJ)
kortej = (1, 2, 3, 4, 5)
# kortej[0] = 10  # Xato - tuple o'zgarmas
print(f"Kortej: {kortej}")

# Tuple unpacking
x, y, z = (1, 2, 3)
print(f"x={x}, y={y}, z={z}")

# 10.3 DICTIONARY (LUG'AT)
lugat = {
    "ism": "Ali",
    "yosh": 25,
    "shahar": "Toshkent"
}

lugat["tel"] = "1234567"  # Yangi kalit
lugat["yosh"] = 26  # Yangi qiymat
print(f"Lug'at: {lugat}")

# Dictionary methods
print(f"Kalitlar: {lugat.keys()}")
print(f"Qiymatlar: {lugat.values()}")
print(f"Juftliklar: {lugat.items()}")

# Dictionary comprehension
sonlar_kvadrat = {x: x**2 for x in range(5)}
print(f"Sonlar kvadrat: {sonlar_kvadrat}")

# 10.4 SET (TO'PLAM)
to_plam = {1, 2, 3, 4, 5}
to_plam.add(6)
to_plam.remove(3)
print(f"To'plam: {to_plam}")

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(f"Union: {a | b}")
print(f"Intersection: {a & b}")
print(f"Difference: {a - b}")


# ===========================================
# 11. LOOPS (SILKLAR)
# ===========================================

# 11.1 FOR LOOP
# Oddiy for loop
for i in range(5):
    print(i)

# For loop bilan list
mevalar = ["olma", "banan", "anor"]
for meva in mevalar:
    print(meva)

# For loop bilan enumerate
for index, meva in enumerate(mevalar):
    print(f"{index}: {meva}")

# Nested for loop
for i in range(3):
    for j in range(3):
        print(f"({i}, {j})", end=" ")
    print()

# For loop bilan dictionary
for kalit, qiymat in lugat.items():
    print(f"{kalit}: {qiymat}")

# 11.2 WHILE LOOP
son = 0
while son < 5:
    print(son)
    son += 1

# While loop bilan shart
parol = ""
while parol != "secret":
    parol = input("Parolni kiriting: ")

# Break va Continue
for i in range(10):
    if i == 3:
        continue  # Keyingi iteratsiyaga o'tadi
    if i == 7:
        break  # Loop ni to'xtatadi
    print(i)

# 11.3 Murakkab misollar
# Fibonacci while loop
def fibonacci_while(n):
    a, b = 0, 1
    count = 0
    while count < n:
        print(a, end=" ")
        a, b = b, a + b
        count += 1
    print()

fibonacci_while(10)

# Nested loops bilan matrix
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        print(matrix[i][j], end=" ")
    print()


# ===========================================
# 12. GARBAGE COLLECTION
# ===========================================

import gc

class Test:
    def __init__(self, name):
        self.name = name
        print(f"{self.name} yaratildi")
    
    def __del__(self):
        print(f"{self.name} o'chirildi")

# Garbage collection qanday ishlaydi
obj1 = Test("Object1")
obj2 = Test("Object2")
obj1 = None  # Reference yo'qoladi
del obj2  # Explicit delete

# Garbage collection ni majburiy ishga tushirish
gc.collect()

# Circular reference misoli
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

node1 = Node(1)
node2 = Node(2)
node1.next = node2
node2.next = node1  # Circular reference

# Weak reference
import weakref

class Data:
    def __init__(self, value):
        self.value = value

data = Data(100)
weak_ref = weakref.ref(data)
print(f"Weak ref: {weak_ref()}")
del data
print(f"Weak ref o'chirilgandan keyin: {weak_ref()}")


# ===========================================
# 13. CLASS ICHIDA LOOPS
# ===========================================

class Matematika:
    """Class ichida loops ishlatish"""
    
    def __init__(self, sonlar):
        self.sonlar = sonlar
    
    def yigindini_hisobla(self):
        """For loop bilan yig'indi"""
        jami = 0
        for son in self.sonlar:
            jami += son
        return jami
    
    def maksimalni_top(self):
        """While loop bilan maksimal"""
        if not self.sonlar:
            return None
        maks = self.sonlar[0]
        i = 1
        while i < len(self.sonlar):
            if self.sonlar[i] > maks:
                maks = self.sonlar[i]
            i += 1
        return maks
    
    def tub_sonlarni_top(self):
        """Nested loops bilan tub sonlar"""
        tub_sonlar = []
        for son in self.sonlar:
            if son < 2:
                continue
            tub = True
            i = 2
            while i * i <= son:
                if son % i == 0:
                    tub = False
                    break
                i += 1
            if tub:
                tub_sonlar.append(son)
        return tub_sonlar

mat = Matematika([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13])
print(f"Yig'indi: {mat.yigindini_hisobla()}")
print(f"Maksimal: {mat.maksimalni_top()}")
print(f"Tub sonlar: {mat.tub_sonlarni_top()}")


# ===========================================
# 14. ADVANCED EXAMPLES
# ===========================================

# 14.1 Decorator bilan class
def log_decorator(func):
    def wrapper(self, *args, **kwargs):
        print(f"{func.__name__} chaqirildi")
        return func(self, *args, **kwargs)
    return wrapper

class Kalkulyator:
    @log_decorator
    def qoshish(self, a, b):
        return a + b
    
    @log_decorator
    def ayirish(self, a, b):
        return a - b

calc = Kalkulyator()
print(calc.qoshish(5, 3))

# 14.2 Generator bilan class
class Fibonacci:
    def __init__(self, n):
        self.n = n
    
    def __iter__(self):
        a, b = 0, 1
        count = 0
        while count < self.n:
            yield a
            a, b = b, a + b
            count += 1

fib = Fibonacci(10)
print(f"Fibonacci: {list(fib)}")

# 14.3 Context Manager
class FaylManager:
    def __init__(self, fayl_nomi, rejim):
        self.fayl_nomi = fayl_nomi
        self.rejim = rejim
        self.fayl = None
    
    def __enter__(self):
        self.fayl = open(self.fayl_nomi, self.rejim)
        return self.fayl
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.fayl:
            self.fayl.close()

# with statement bilan ishlatish
# with FaylManager("test.txt", "w") as f:
#     f.write("Salom Python!")


print("\n" + "="*50)
print("TUTORIAL YAKUNLANDI!")
print("="*50)

