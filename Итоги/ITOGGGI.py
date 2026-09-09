def find_max(lst): 
  #Функции
    if not lst:
        return None
    
    max_val = lst[0]
    for num in lst:
        if num > max_val:
            max_val = num
    return max_val

print(find_max([3, 1, 7, 4, 5]))

#Лямбда-Функции
strings = ["яблоко", "банан", "груша", "киви", "ананас"]
sorted_strings = sorted(strings, key=lambda s: len(s))

print(sorted_strings)

#REKURSION
def sum_digits(n):
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)
print(sum_digits(1234567))

#STROKI I METODY STROK
def is_palindrome(s):
    clean_s = "".join(s.split()).lower()
    return clean_s == clean_s[::-1]

print(is_palindrome("А роза упала на лапу Азора"))
print(is_palindrome("Привет"))

#SPISKI I GENERATORY SPISOK
numbers = [1, 3, 5, 9, 10, 14, 15, 22]
filtered_numbers = [num for num in numbers if num % 3 == 0 or num % 5 == 0]

print(filtered_numbers)


#СЛОВАРИИИ
def merge_dicts(dict1, dict2):
    result = dict1.copy()
    for key, value in dict2.items():
        if key in result:
            result[key] += value
        else:
            result[key] = value
    return result

d1 = {'a': 10, 'b': 20}
d2 = {'b': 5, 'c': 30}
print(merge_dicts(d1, d2))


#РАБОТА С ФАЙЛАМИ
try:
    with open("numbers.txt", "r") as f_in:
        total_sum = sum(int(line.strip()) for line in f_in if line.strip())
        
    with open("sum.txt", "w") as f_out:
        f_out.write(str(total_sum))
except FileNotFoundError:
    print("Файл numbers.txt не найден")

#Обработка Исключении
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Ошибка: Деление на ноль невозможно!")
        return None

print("Результат 1:", safe_divide(10, 2))
print("Результат 2:", safe_divide(5, 0))

#ДЕКОРАТОРЫ
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Функция {func.__name__} выполнилась за {end_time - start_time:.6f} сек.")
        return result
    return wrapper

@timer
def heavy_calculation():
    time.sleep(0.5)
    return "Готово"

print(heavy_calculation())

#Логирование
import logging
import math


logging.basicConfig(
    filename="app.log", 
    level=logging.INFO,
    format="%(levelname)s - %(message)s"
)

def calculate_sqrt(x):
    if x < 0:
        logging.error(f"Минус под корнем: {x}")
        return None
    
    res = math.sqrt(x)
    logging.info(f"Корень из {x} равен {res}")
    return res

print("Результат 1:", calculate_sqrt(16))
print("Результат 2:", calculate_sqrt(-5))
print("Готово! Проверьте файл app.log в панели слева.")


