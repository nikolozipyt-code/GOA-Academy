# 4)იგივე თაფლის გამოყენებით გამოიტანეთ უდიდესი და უმცირესი რიცხვი (max() / min() ფუნქციების გარეშე)

t = (1, 2, 3, -4, 50, -6, 89, -100, 700, -3, 0.5, 0)

max_num = t[0]
min_num = t[0]

for i in t:
    if max_num < i:
        max_num = i
    if min_num > i:
        min_num = i

print("max:", max_num)
print("min:", min_num)