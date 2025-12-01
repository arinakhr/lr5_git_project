# x = [1, 4, 2, 5, 5, 4, 4, 1]
# smezh_x = []
# for i in range (1, len(x)):
#     if x[i] == x[i-1]:
#         smezh_x.append(x[i])
#         smezh_x.append(x[i-1])
# print(smezh_x)
# print("Начало работы с Git!")



print("Эта строка изменена В ВЕТКЕ MAIN!")
def find_same_neighbors(numbers):
    result = []
    for i in range(len(numbers) - 1):
        if numbers[i] == numbers[i + 1]:
            result.append(numbers[i])
    return result

# Основной код
x = [1, 4, 2, 5, 5, 4, 4, 1]

# Старый способ (оставляем для сравнения)
smezh_x = []
for i in range(1, len(x)):
    if x[i] == x[i-1]:
        smezh_x.append(x[i])
        smezh_x.append(x[i-1])
print("Старый результат:", smezh_x)

# Новый способ с функцией
neighbors = find_same_neighbors(x)
print("Новый результат:", neighbors)