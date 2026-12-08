import os
f = r"C:\Users\TECNO\Desktop"
a = os.path.join(f, "input.txt")
text = open(a, encoding="utf-8")
lines = []
for line in text:
    if line.strip() != "100":
        lines.append(line)
new_file = open(a, "w", encoding="utf-8")
for line in lines:
    new_file.write(line)
text.close()
new_file.close()
