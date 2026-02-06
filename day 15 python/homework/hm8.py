#  8)While ლუპის გამოყენებით გამოიტანეთ ლუწი რიცხვების ჯამი 1დან 20მდე

num=1
sum=0
while num<21:
    if num %2 == 0:
        sum += num
    num += 1
print(sum)