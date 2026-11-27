# Дан список A размера N и целое число K (1 < K < N). Преобразовать список,
# увеличив каждый его элемент на исходное значение элемента AK.

mylist = []

def change_list(n, k):
    print(f"Введите {n} целых чисел (каждое с новой строки):")
    for i in range(n):
        number = int(input())
        mylist.append(number)

    print(f"Исходный список: {mylist}")

    ak = mylist[k - 1]
    for i in range(n):
        mylist[i] = mylist[i] + ak

    print(f"Результат {mylist}")


try:
    n = int(input("Введите размер списка N: "))
    if n <= 2:
        print("Ошибка: Размер списка должен быть больше 2.")
    else:
        k = int(input("Введите число K: "))
        if k <= 1 or k >= n:
            print("Ошибка: Число K должно быть больше 1 и меньше N.")
        else:
            change_list(n, k)
except ValueError:
    print("Ошибка: Пожалуйста, вводите только целые числа.")




