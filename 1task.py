import os
f= r"C:\Users\TECNO\Desktop"
text = open(os.path.join(f, "input.txt"), encoding="utf-8")
new_file = open(os.path.join(f, "output.txt"), "w", encoding="utf-8")
for line in text:
    upper_line = line.upper()
    new_file.write(upper_line)
text.close()
new_file.close()

