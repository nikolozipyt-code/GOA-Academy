# 6)შექმენი ცარიელი set.for ციკლის გამოყენებით დაამატე მას ყველა ლუწი რიცხვი 0-დან 10-მდე.

my_set=set()
for i in range(0,11):
    if i % 2 == 0: 
        my_set.add(i)

print(my_set)