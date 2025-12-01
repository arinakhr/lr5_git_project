x = [1, 4, 2, 5, 5, 4, 4, 1]
smezh_x = []
for i in range (1, len(x)):
    if x[i] == x[i-1]:
        smezh_x.append(x[i])
        smezh_x.append(x[i-1])
print(smezh_x)
print("Начало работы с Git!")