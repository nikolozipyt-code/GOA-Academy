# 2)იგივე თაფლის გამოყენებით, გამოიტანეთ კენტი და ლუწი რიცხვები

t = (1, 2, 3, -4, 50, -6, 89, -100, 700, -3, 0.5, 0)

lst = list(t)

Odd = []
Even = []

for i in lst:
    if type(i) == int:
        if i % 2 == 0:
            Odd.append(i)
        else:
            Even.append(i)

odd = tuple(Odd)
even = tuple(Even)

print("Odd: ", odd)
print("Even:", even)