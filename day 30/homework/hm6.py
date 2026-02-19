# 6) შექმენი ცარიელი set, for ციკლით დაამატე მას ყველა კენტი რიცხვი 2-დან 8-მდე.

Odd = set()
for i in range(2,8):
    if i % 2 == 1:
        Odd.add(i)
print(Odd)
    