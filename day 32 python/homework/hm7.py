# 12) for ციკლით დაამატეთ ცარიელ სეტში 1 - დან 20 - მდე რიცხვები(update - ის გამოყენებით).

nums = set()

for i in range(1,20+1):
    if i <= 20:
        nums.update([i])
        
print(nums)