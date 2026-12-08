import os
f = r"C:\Users\TECNO\Desktop"
simple = os.path.join(f, "simple")
os.makedirs(simple, exist_ok=True)
inp = os.path.join(f, "input.txt")
out = os.path.join(simple, "output.txt")
text = open(inp, encoding="utf-8")
new_file = open(out, "w", encoding="utf-8")
c=0
for line in text:
    c += 1
    if c % 2 == 0:
        new_file.write(line)
text.close()
new_file.close()
