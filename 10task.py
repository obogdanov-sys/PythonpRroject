import os
f = r"C:\Users\TECNO\Desktop"
text = open(os.path.join(f, "input.txt"), encoding="utf-8")
new_file = open(os.path.join(f, "output.txt"), "w", encoding="utf-8")
months = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
for i in range(1, 13):
    months[i] = months[i] + months[i - 1]
date = list(map(int, text.readline().split(".")))
N = int(text.readline())
for _ in range(N):
    c_d = text.readline().split()
    c_d[1] = list(map(int,   c_d[1].split(".")))
    now_day = months[date[1] - 1] + date[0]
    check_day = months[c_d[1][1] - 1] + c_d[1][0]
    if now_day > check_day + 3:
        new_file.write(c_d[0] + "\n")
text.close()
new_file.close()