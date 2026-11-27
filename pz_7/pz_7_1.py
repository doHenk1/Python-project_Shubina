#. Дан символ C и строки S, S0. После каждого вхождения символа C в строку S
#вставить строку S0.
s = "барабан"
s0 = "123"
c = "а"

print(f"Изначальная строка: {s}")
result = ""

for ch in s:
    result += ch
    if ch == c:
        result += s0

print(result)
