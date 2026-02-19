# 3)(hard) იგივე თაფლის გამოყენებით, გაიგეთ მეორდება თუ არა ელემენტები ორჯერ ან მეტჯერ (hint: set() function), უნდა დააბრუნოს true ან false

t = (1, 2, 3, -4, 50, -6, 89, -100, 700, -3, 0.5, 0)

x2 = set()
has_duplicates = False

for i in t:
    if i in x2:
        has_duplicates = True
    else:
        x2.add(i)

print(has_duplicates)

