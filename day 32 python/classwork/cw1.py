# 1) შექმენით ცარიელი სეტი, დაამატეთ მასში რამდენიმე რიცხვი და შემდეგ ამოიტანეთ ის რიცხვები რომლებიც ლუწია.

numbers = set()

numbers.update([3, 6, 9, 12, 15, 18])
for i in list(numbers):   
    if i % 2 != 0:
        numbers.remove(i)

print(numbers)