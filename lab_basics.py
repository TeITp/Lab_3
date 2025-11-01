# Імпортуємо модулі, які знадобляться
import keyword
import random
import sys

# --- 1. Основні типи даних ---
print("--- 1. Основні типи даних ---")

a = "змінна з текстом"
b = 1  # числова Змінна
b1 = 1.1
c = ["a", 1, 1.25, "Слово", a]  # List (Список)
d = {"a": "Слово", "b": 1, a: b}  # Dict (Словник)
e = ("a", a)  # Tuple (Кортеж)
f = {"ss", a}  # Set (Набір)

# Виведемо їх, щоб побачити результат
print(f"String (str): {a} (тип: {type(a)})")
print(f"Integer (int): {b} (тип: {type(b)})")
print(f"Float (float): {b1} (тип: {type(b1)})")
print(f"List (list): {c} (тип: {type(c)})")
print(f"Dictionary (dict): {d} (тип: {type(d)})")
print(f"Tuple (tuple): {e} (тип: {type(e)})")
print(f"Set (set): {f} (тип: {type(f)})")


# --- 2. Вбудовані константи та зарезервовані слова ---
print("\n--- 2. Вбудовані константи та зарезервовані слова ---")

# 2-3 константи на вибір
print(f"Константа: {True}")
print(f"Константа: {False}")
print(f"Константа: {None}")

# Зарезервовані слова
print("\nЗарезервовані слова Python:")
print(keyword.kwlist)
# Команда help("keywords") тут не спрацює, вона для інтерактивної консолі,
# але keyword.kwlist - це те, що потрібно для скрипту.


# --- 3. Вбудовані функції ---
print("\n--- 3. Вбудовані функції ---")

# Приклад 1: abs()
print(f"Функція abs() (модуль): abs(-12.5) є {abs(-12.5)}")

# Приклад 2: len()
my_list = [1, 2, 3, 4, 5]
print(f"Функція len() (довжина): len({my_list}) є {len(my_list)}")

# Приклад 3: max()
print(f"Функція max() (максимум): max({my_list}) є {max(my_list)}")


# --- 4. Цикли ---
print("\n--- 4. Цикли ---")

# Приклад 1: for...in...
print("Цикл 'for':")
letters = ["a", "b", "c"]
for letter in letters:
    print(f"  Поточна буква: {letter}")

# Приклад 2: for...else... (з вашого завдання)
print("\nЦикл 'for...else':")
for i in range(len(letters)):
    print(f"  На позиції {i} знаходиться буква {letters[i]}")
else:
    print("  Ця конструкція (else) спрацювала, бо цикл завершився без 'break'!")

# Приклад 3: while
print("\nЦикл 'while':")
count = 3
while count > 0:
    print(f"  Відлік: {count}")
    count -= 1  # Те саме, що count = count - 1
print("  Старт!")


# --- 5. Розгалуження ---
print("\n--- 5. Розгалуження ---")

# Приклад 1: if-elif-else
temperature = random.randint(-10, 30)  # Випадкова температура
print(f"Зараз {temperature}°C")

if temperature > 20:
    print("  Рекомендація: Одягніть футболку")
elif temperature > 0:
    print("  Рекомендація: Одягніть куртку")
else:
    print("  Рекомендація: Залишайтеся вдома, дуже холодно!")

# Приклад 2: Тернарний оператор (з вашого завдання)
A = random.randint(0, 1)
print(f"\nТернарний оператор (значення A={A}):")
print(f"  Значить А={A}" if A else "  Але може бути що А={}".format(A))


# --- 6. Конструкція try-except-finally ---
print("\n--- 6. Конструкція try-except-finally ---")

A = 0  # Навмисно створюємо умову для помилки
try:
    print(f"  Що буде якщо 10 / {A} ?")
    result = 10 / A
    print("  Цей рядок не виконається")
except ZeroDivisionError as e:
    # Це спеціалізований блок для конкретної помилки
    print(f"  Невже це помилка > {e}")
except Exception as e:
    # Цей блок зловить будь-які інші помилки
    print(f"  Сталася якась інша помилка > {e}")
finally:
    # Цей блок виконається ЗАВЖДИ
    print("  О це так на тобі! Блок 'finally' спрацював.")


# --- 7. Контекст-менеджер with ---
print("\n--- 7. Контекст-менеджер with ---")

# 'with' гарантує, що файл буде закрито, навіть якщо станеться помилка
# Створимо (запишемо) файл, щоб було що читати
try:
    with open("my_test_file.txt", "w", encoding="utf-8") as f:
        f.write("Рядок 1: Привіт, це тест!\n")
        f.write("Рядок 2: Демонстрація 'with'.\n")
    print("  Успішно записано у файл 'my_test_file.txt'")

    # Тепер прочитаємо цей файл
    print("  Читання з файлу 'my_test_file.txt':")
    with open("my_test_file.txt", "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            # .strip() прибирає зайві символи, як-от '\n' (перенос рядка)
            print(f"    {i})> {line.strip()}")
except Exception as e:
    print(f"  Сталася помилка при роботі з файлом: {e}")


# --- 8. Python Lambdas (Лямбди) ---
print("\n--- 8. Python Lambdas (Лямбди) ---")

# Звичайна функція
def a_b_func(a, b):
    return a, b

# Лямбда (з вашого завдання)
this_is_lambda = lambda first, age: f'Цей код написав: {first}, Мені {age:10d} років'

print("Це просто функція:", a_b_func)
print("А це лямбда:", this_is_lambda)

print("\nЦе її виклик:")
print(this_is_lambda('Богдан', 1_00_000))

print("\nЦе виклик лямбди з параметрами з функції:")
# *a_b_func("a", 1) - це "розпакування" кортежу ("a", 1) у два параметри
print(this_is_lambda(*a_b_func("Студент", 20)))

print("\n\n--- Виконання коду завершено ---")