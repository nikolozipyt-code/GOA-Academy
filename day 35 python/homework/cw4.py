# 4) ფუნქცია იღებს რიცხვს და თუ ის ლუწია, გაორმაგებს, წინააღმდეგ შემთხვევაში 3–ით გაიმრავლებს.

def number(a):
    if a % 2 == 0:
        return a * 2
    else:
        return a * 3

print(number(10))
print(number(9))