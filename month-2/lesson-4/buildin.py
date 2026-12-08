import math

# Выдает квадратный корень:
print(math.sqrt(16))

print(math.__file__)

# число pi
print(math.pi)

# округления вверх:
print(math.ceil(5.1))

# округления вниз:
print(math.floor(5.1))

# влезает 30 нас 65 сколько автобусов нужно?
people = 65
limit = 30
need_buses = math.ceil(people / limit)

print(need_buses)

# --------------------------------
import random

# указываете дипазон чисел от 1 до 10, функция выведет рандомную:
rand = random.randint(1, 10)

random_choice = random.choice(["azim", "gug", "sad", "asdad"])

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random.shuffle(numbers)
print(numbers)

# ----------------------
from datetime import date, datetime as dt

today = date.today() # 2026-12-23
date_time = dt.now() # today + time

new_year = date(2027, 1, 1)
difference = new_year - today

print(difference.days)

# -----------------
import time
print("Загружаю...")
time.sleep(2) # в секундах
print("Готово")

# ------------------
import statistics
grades = [3, 4, 5, 2, 3, 4, 5]
average_grade = statistics.mean(grades) # считает средни оценку по формуле sum(grades) / len(grades)


print(round(average_grade, 2)) # Здесь 2 — количество знаков после запятой.




