# 14) while ციკლით დაამატეთ ცარიელ სეტში 1- დან 20 - მდე რიცხვებ(update - ის გამოყენებით).

nums = set()
i = 1

while i <= 20:
    nums.update([i])
    i += 1
    
print(nums)