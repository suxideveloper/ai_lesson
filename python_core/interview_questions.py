"""
===========================================
PYTHON CORE INTERVIEW QUESTIONS
va ML ENGINEER INTERVIEW QUESTIONS
===========================================
"""

# ===========================================
# PYTHON CORE INTERVIEW QUESTIONS
# ===========================================

print("="*60)
print("PYTHON CORE INTERVIEW QUESTIONS")
print("="*60)

# 1. List va Tuple farqi
print("\n1. LIST va TUPLE farqi:")
print("   - List: O'zgaruvchan (mutable)")
print("   - Tuple: O'zgarmas (immutable)")
print("   - List: [] bilan yaratiladi")
print("   - Tuple: () bilan yaratiladi")

ro_yxat = [1, 2, 3]
ro_yxat[0] = 10  # Mumkin
# kortej = (1, 2, 3)
# kortej[0] = 10  # Xato!

# 2. Dictionary va Set farqi
print("\n2. DICTIONARY va SET farqi:")
print("   - Dictionary: Key-value juftliklar")
print("   - Set: Faqat unique qiymatlar")
print("   - Dictionary: Ordered (Python 3.7+)")
print("   - Set: Unordered")

# 3. *args va **kwargs
print("\n3. *args va **kwargs:")
print("   - *args: Ko'p positional argumentlar")
print("   - **kwargs: Ko'p keyword argumentlar")

def misol(*args, **kwargs):
    print(f"args: {args}")
    print(f"kwargs: {kwargs}")

misol(1, 2, 3, ism="Ali", yosh=25)

# 4. List Comprehension
print("\n4. LIST COMPREHENSION:")
# Oddiy usul
sonlar = []
for i in range(10):
    sonlar.append(i**2)

# List comprehension
sonlar_lc = [i**2 for i in range(10)]
print(f"List comprehension: {sonlar_lc}")

# 5. Generator vs List
print("\n5. GENERATOR vs LIST:")
# List - barcha qiymatlar xotirada
list_memory = [x**2 for x in range(1000000)]  # Ko'p xotira

# Generator - faqat kerakli vaqtda
gen_memory = (x**2 for x in range(1000000))  # Kam xotira
print("Generator xotira tejamkor!")

# 6. Decorator nima?
print("\n6. DECORATOR:")
print("   - Funksiyani o'zgartirmasdan yangi funksiyallik qo'shadi")
print("   - @ belgisi bilan ishlatiladi")

def dekorator(func):
    def wrapper():
        print("Oldin")
        func()
        print("Keyin")
    return wrapper

@dekorator
def salom():
    print("Salom!")

salom()

# 7. Dunder methods
print("\n7. DUNDER METHODS (Magic Methods):")
print("   - __init__: Constructor")
print("   - __str__: String ko'rinish")
print("   - __add__: + operatori")
print("   - __len__: len() funksiyasi")
print("   - __getitem__: [] indexing")

# 8. Mutable vs Immutable
print("\n8. MUTABLE vs IMMUTABLE:")
print("   Mutable: list, dict, set")
print("   Immutable: int, str, tuple, frozenset")

# 9. Shallow Copy vs Deep Copy
print("\n9. SHALLOW COPY vs DEEP COPY:")
import copy

original = [[1, 2, 3], [4, 5, 6]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0][0] = 999
print(f"Original: {original}")
print(f"Shallow: {shallow}")  # O'zgaradi!
print(f"Deep: {deep}")  # O'zgarmaydi!

# 10. GIL (Global Interpreter Lock)
print("\n10. GIL (Global Interpreter Lock):")
print("   - Python da bir vaqtning o'zida faqat bitta thread")
print("   - CPU-bound tasks uchun muammo")
print("   - I/O-bound tasks uchun muammo emas")

# 11. Context Manager
print("\n11. CONTEXT MANAGER:")
print("   - with statement bilan ishlaydi")
print("   - __enter__ va __exit__ metodlari")

class ContextManager:
    def __enter__(self):
        print("Kirish")
        return self
    
    def __exit__(self, *args):
        print("Chiqish")

# with ContextManager() as cm:
#     print("Ichida")

# 12. Exception Handling
print("\n12. EXCEPTION HANDLING:")
try:
    son = 10 / 0
except ZeroDivisionError:
    print("Nolga bo'lish mumkin emas!")
except Exception as e:
    print(f"Xato: {e}")
finally:
    print("Har doim bajariladi")

# 13. Lambda funksiya
print("\n13. LAMBDA FUNKSIYA:")
kvadrat = lambda x: x**2
print(f"Lambda: {kvadrat(5)}")

# 14. Map, Filter, Reduce
print("\n14. MAP, FILTER, REDUCE:")
from functools import reduce

sonlar = [1, 2, 3, 4, 5]
kvadratlar = list(map(lambda x: x**2, sonlar))
juftlar = list(filter(lambda x: x % 2 == 0, sonlar))
yigindi = reduce(lambda x, y: x + y, sonlar)

print(f"Map: {kvadratlar}")
print(f"Filter: {juftlar}")
print(f"Reduce: {yigindi}")

# 15. Property Decorator
print("\n15. PROPERTY DECORATOR:")
class Shaxs:
    def __init__(self, yosh):
        self._yosh = yosh
    
    @property
    def yosh(self):
        return self._yosh
    
    @yosh.setter
    def yosh(self, qiymat):
        if qiymat < 0:
            raise ValueError("Yosh manfiy bo'lishi mumkin emas")
        self._yosh = qiymat

shaxs = Shaxs(25)
print(f"Yosh: {shaxs.yosh}")

# 16. Classmethod vs Staticmethod
print("\n16. CLASSMETHOD vs STATICMETHOD:")
class Misol:
    class_var = "Class variable"
    
    @classmethod
    def class_method(cls):
        return cls.class_var
    
    @staticmethod
    def static_method():
        return "Static method"

print(Misol.class_method())
print(Misol.static_method())

# 17. Multiple Inheritance
print("\n17. MULTIPLE INHERITANCE:")
class A:
    def method(self):
        return "A"

class B:
    def method(self):
        return "B"

class C(A, B):
    pass

c = C()
print(f"Method Resolution Order: {C.__mro__}")

# 18. Abstract Base Class
print("\n18. ABSTRACT BASE CLASS:")
from abc import ABC, abstractmethod

class Shakl(ABC):
    @abstractmethod
    def yuzani_hisobla(self):
        pass

class Doira(Shakl):
    def __init__(self, radius):
        self.radius = radius
    
    def yuzani_hisobla(self):
        return 3.14 * self.radius ** 2

doira = Doira(5)
print(f"Doira yuzasi: {doira.yuzani_hisobla()}")

# 19. Iterator vs Generator
print("\n19. ITERATOR vs GENERATOR:")
class Iterator:
    def __init__(self, n):
        self.n = n
        self.current = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current < self.n:
            self.current += 1
            return self.current - 1
        raise StopIteration

def generator(n):
    for i in range(n):
        yield i

print(f"Iterator: {list(Iterator(5))}")
print(f"Generator: {list(generator(5))}")

# 20. Closure
print("\n20. CLOSURE:")
def tashqi_funksiya(x):
    def ichki_funksiya(y):
        return x + y
    return ichki_funksiya

qoshish_5 = tashqi_funksiya(5)
print(f"Closure: {qoshish_5(3)}")


# ===========================================
# ML ENGINEER INTERVIEW QUESTIONS
# ===========================================

print("\n" + "="*60)
print("ML ENGINEER INTERVIEW QUESTIONS")
print("="*60)

# 1. Overfitting va Underfitting
print("\n1. OVERFITTING va UNDERFITTING:")
print("   Overfitting: Model train data ni yaxshi, test data ni yomon")
print("   Underfitting: Model umuman yaxshi o'rganmaydi")
print("   Yechim: Regularization, Cross-validation, Early stopping")

# 2. Bias va Variance
print("\n2. BIAS va VARIANCE:")
print("   Bias: Model qanchalik soddalashtirilgan")
print("   Variance: Model qanchalik sezgir")
print("   Bias-Variance Tradeoff: Muvozanat topish kerak")

# 3. Cross-Validation
print("\n3. CROSS-VALIDATION:")
print("   - K-Fold Cross-Validation")
print("   - Stratified K-Fold")
print("   - Leave-One-Out")

# 4. Feature Engineering
print("\n4. FEATURE ENGINEERING:")
print("   - Missing values boshqarish")
print("   - Categorical encoding (One-Hot, Label)")
print("   - Feature scaling (Normalization, Standardization)")
print("   - Feature selection")

# 5. Model Evaluation Metrics
print("\n5. MODEL EVALUATION METRICS:")
print("   Classification:")
print("   - Accuracy, Precision, Recall, F1-Score")
print("   - ROC-AUC, Confusion Matrix")
print("   Regression:")
print("   - MSE, RMSE, MAE, R²")

# 6. Gradient Descent
print("\n6. GRADIENT DESCENT:")
print("   - Batch Gradient Descent")
print("   - Stochastic Gradient Descent (SGD)")
print("   - Mini-batch Gradient Descent")
print("   - Learning rate tuning")

# 7. Regularization
print("\n7. REGULARIZATION:")
print("   - L1 Regularization (Lasso)")
print("   - L2 Regularization (Ridge)")
print("   - Elastic Net")
print("   - Dropout (Neural Networks)")

# 8. Neural Networks
print("\n8. NEURAL NETWORKS:")
print("   - Forward propagation")
print("   - Backpropagation")
print("   - Activation functions (ReLU, Sigmoid, Tanh)")
print("   - Loss functions")

# 9. Deep Learning Frameworks
print("\n9. DEEP LEARNING FRAMEWORKS:")
print("   - TensorFlow/Keras")
print("   - PyTorch")
print("   - Scikit-learn (traditional ML)")

# 10. Data Preprocessing
print("\n10. DATA PREPROCESSING:")
print("    - Data cleaning")
print("    - Handling missing values")
print("    - Outlier detection")
print("    - Data normalization/standardization")

# 11. Ensemble Methods
print("\n11. ENSEMBLE METHODS:")
print("    - Bagging (Random Forest)")
print("    - Boosting (XGBoost, LightGBM)")
print("    - Stacking")
print("    - Voting")

# 12. Hyperparameter Tuning
print("\n12. HYPERPARAMETER TUNING:")
print("    - Grid Search")
print("    - Random Search")
print("    - Bayesian Optimization")
print("    - Optuna, Hyperopt")

# 13. Time Series
print("\n13. TIME SERIES:")
print("    - ARIMA")
print("    - LSTM")
print("    - Stationarity")
print("    - Seasonality")

# 14. NLP Basics
print("\n14. NLP BASICS:")
print("    - Tokenization")
print("    - Word embeddings (Word2Vec, GloVe)")
print("    - Transformers (BERT, GPT)")
print("    - Attention mechanism")

# 15. Computer Vision
print("\n15. COMPUTER VISION:")
print("    - CNN (Convolutional Neural Networks)")
print("    - Image preprocessing")
print("    - Data augmentation")
print("    - Transfer learning")

# 16. Model Deployment
print("\n16. MODEL DEPLOYMENT:")
print("    - Model serialization (pickle, joblib)")
print("    - API yaratish (Flask, FastAPI)")
print("    - Docker containerization")
print("    - Cloud deployment (AWS, GCP, Azure)")

# 17. MLOps
print("\n17. MLOPS:")
print("    - Version control (DVC, MLflow)")
print("    - CI/CD for ML")
print("    - Model monitoring")
print("    - A/B testing")

# 18. Python ML Libraries
print("\n18. PYTHON ML LIBRARIES:")
print("    - NumPy: Numerical computing")
print("    - Pandas: Data manipulation")
print("    - Scikit-learn: Traditional ML")
print("    - TensorFlow/PyTorch: Deep Learning")
print("    - Matplotlib/Seaborn: Visualization")

# 19. Data Pipeline
print("\n19. DATA PIPELINE:")
print("    - ETL (Extract, Transform, Load)")
print("    - Data validation")
print("    - Feature store")
print("    - Data versioning")

# 20. Production ML Challenges
print("\n20. PRODUCTION ML CHALLENGES:")
print("    - Model drift")
print("    - Data drift")
print("    - Scalability")
print("    - Latency optimization")
print("    - Model interpretability")


# ===========================================
# PRACTICAL CODING QUESTIONS
# ===========================================

print("\n" + "="*60)
print("PRACTICAL CODING QUESTIONS")
print("="*60)

# 1. Reverse string
print("\n1. REVERSE STRING:")
def reverse_string(s):
    return s[::-1]

print(f"Reverse 'Python': {reverse_string('Python')}")

# 2. Find duplicates
print("\n2. FIND DUPLICATES:")
def find_duplicates(arr):
    seen = set()
    duplicates = []
    for item in arr:
        if item in seen:
            duplicates.append(item)
        seen.add(item)
    return duplicates

print(f"Duplicates: {find_duplicates([1, 2, 3, 2, 4, 3])}")

# 3. Two sum problem
print("\n3. TWO SUM PROBLEM:")
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

print(f"Two sum: {two_sum([2, 7, 11, 15], 9)}")

# 4. Fibonacci
print("\n4. FIBONACCI:")
def fibonacci(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

print(f"Fibonacci(10): {fibonacci(10)}")

# 5. Palindrome check
print("\n5. PALINDROME CHECK:")
def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

print(f"Is 'race car' palindrome: {is_palindrome('race car')}")

# 6. Factorial
print("\n6. FACTORIAL:")
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(f"Factorial(5): {factorial(5)}")

# 7. Binary search
print("\n7. BINARY SEARCH:")
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

print(f"Binary search: {binary_search([1, 2, 3, 4, 5], 3)}")

# 8. Merge two sorted lists
print("\n8. MERGE TWO SORTED LISTS:")
def merge_sorted_lists(list1, list2):
    merged = []
    i, j = 0, 0
    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1
    merged.extend(list1[i:])
    merged.extend(list2[j:])
    return merged

print(f"Merge: {merge_sorted_lists([1, 3, 5], [2, 4, 6])}")

# 9. Count words
print("\n9. COUNT WORDS:")
def count_words(text):
    words = text.lower().split()
    count = {}
    for word in words:
        count[word] = count.get(word, 0) + 1
    return count

print(f"Count words: {count_words('hello world hello')}")

# 10. Prime number check
print("\n10. PRIME NUMBER CHECK:")
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print(f"Is 17 prime: {is_prime(17)}")
print(f"Is 18 prime: {is_prime(18)}")


print("\n" + "="*60)
print("INTERVIEW QUESTIONS YAKUNLANDI!")
print("="*60)

