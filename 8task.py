import os
f = r"C:\Users\TECNO\Desktop"
text = open(os.path.join(f, "input.txt"), encoding="utf-8")
new_file = open(os.path.join(f, "output.txt"), "w", encoding="utf-8")
m = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
lines = [int(line) for line in text  if line.strip()]
pos = 0
for days in m:
    month = lines[pos:pos + days]
    avg = sum(month) / days
    new_file.write(str(avg) + "\n")
    pos += days
text.close()
new_file.close()