# 1) შექმენი ცარიელი სია numbers და მომხმარებელს 3-ჯერ შეეკითხე რიცხვი (input()), თითო შეყვანილი მნიშვნელობა დაამატე append()-ით. ბოლოს დაბეჭდე სია.

numbers = []

for i in range(3):
    num = input("შეიყვანე რიცხვი: ")
    numbers.append(num)


# 2) და დაამატე "green", "yellow" და "purple" — ყველაფერს append()-ით, დაბეჭდე საბოლოო სია.

numbers.append("green")
numbers.append("yellow")
numbers.append("purple")

print(numbers)