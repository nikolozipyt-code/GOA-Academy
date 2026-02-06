#  3)While ლუპის გამოყენებით გამოიტანეთ კენტი და ლუწი რიცხვები, 1დან 20მდე, არ გააკეთოთ ორჯერ, ერთ while ლუპში გააკეთეთ

num=0
while num<=20:
    if num %2 == 0:
      print(num, "This number is even.")
    else:
      print(num, "This number is odd.")
    num += 1