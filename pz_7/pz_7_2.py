#Дана строка, содержащая по крайней мере один символ пробела. Вывести подстроку,
#расположенную между первым и вторым пробелом исходной строки. Если строка
#содержит только один пробел, то вывести пустую строку.
s = input("Введите строку: ")

words = s.split()
result_words = []

for i in range(1, len(words) - 1):
    result_words.append(words[i])

result = " ".join(result_words)

print(result)
