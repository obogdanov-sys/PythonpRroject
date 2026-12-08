import os
f= r"C:\Users\TECNO\Desktop"
text = open(os.path.join(f, "input.txt"), encoding="utf-8")
new_file = open(os.path.join(f, "output.txt"), "w", encoding="utf-8")
try:
    a = int(text.readline())
    b = int(text.readline())
    c = int(text.readline())
    result = a / b + c
    new_file.write(str(result))
except ValueError:
    new_file.write("Ошибка: в файле не целые числа")
except ZeroDivisionError:
    new_file.write("Ошибка: деление на ноль")
