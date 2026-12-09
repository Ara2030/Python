# 4.3 Считаем до 20
for number in range (1, 21):
    print (number)

# 4.4 Миллион
million = list(range(1, 1_000_001))
for number in million:
    print (number)

# 4.5 Суммирование миллиона чисел
million = list(range(1, 1_000_001))
print(min(million))
print(max(million))
print(sum(million))

# 4.6 Нечетные числа - odd 
odd_numbers = list(range(1, 21, 2))
for number in odd_numbers:
    print(number)

# 4.7 Тройки 
threes = list(range(3, 31, 3))
for number in threes:
    print(number)

# 4.8 Кубы
# В Python можно использовать оператор возведения в степень **. Например, 2**3 = 8. 
# 3 степень - куб
cubes = []
for value in range(1, 11):
    cubes.append(value**3)
print(cubes)

# 4.9 Генератор кубов
cubes = [value**3 for value in range(1, 11)]
print(cubes)