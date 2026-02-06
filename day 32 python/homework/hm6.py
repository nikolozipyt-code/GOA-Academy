# 11) for ციკლით დაამატეთ ცარიელ სეტში 1 - დან 20 - მდე რიცხვები(add - ის გამოყენებით).

nums = set()

for i in range(1,20+1):
    if i <= 20:
        nums.add(i)
        
print(nums)