import os
f= r"C:\Users\TECNO\Desktop"
text = open(os.path.join(f, "input.txt"), encoding="utf-8")
new_file = open(os.path.join(f, "output.txt"), "w", encoding="utf-8")
try:
    a = int(text.readline())
    c = 0
    for line in text:
            c += 1
    if a == c:
        new_file.write("YES")
    else:
        new_file.write("NO")
except ValueError:
    new_file.write("ERROR")
text.close()
new_file.close()