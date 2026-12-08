import os
f= r"C:\Users\TECNO\Desktop"
text = open(os.path.join(f, "input.txt"), encoding="utf-8")
new_file = open(os.path.join(f, "output.txt"), "w", encoding="utf-8")
for line in text:
    if len(line.rstrip("\n")) > 20:
        new_file.write(line)
    else:
        new_file.write("\n")
text.close()
new_file.close()