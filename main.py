import pandas as pd

data1 = pd.read_csv("data.csv", delimiter=";").astype(object)

def average():
    res = 0
    for i in range(9):
        i = i+1
        num = int(data1.iat[i, 1])
        res = res+num
    print((res+int(data1.iat[0, 1]))/10)


def add():
    row = int(input("введите строку (от 0 до 9)\n"))
    column = int(input("введите столбец (от 0 до 2)\n"))
    value = int(input("введите значение\n"))
    data1.iat[row, column] = value
    data1.to_csv("data.csv", sep=";", index=False)
def delete():
    row = int(input("введите строку (от 0 до 9)\n"))
    column = int(input("введите столбец (от 0 до 2)\n"))
    data1.iat[row, column] = pd.NA
    data1.to_csv("data.csv", sep=";", index=False)
def read():
    print(data1)

while True:
    choice = int(input("введите что вы хотите сделать\n"
                    "1. вывести таблицу\n"
                    "2. добавить значение\n"
                    "3. удалить значение\n"
                    "4. среднее арифметическое\n"
                    "5. дисперсия\n"
                    "0. выйти\n"))

    if choice == 0:
        break
    elif choice == 1:
        read()
    elif choice == 2:
        add()
    elif choice == 3:
        delete()
    elif choice == 4:
        average()
     elif choice == 5:
        variance()


