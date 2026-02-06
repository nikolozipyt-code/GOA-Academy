# 2) დაწერეთ ფუნქცია, რომელიც აბრუნებს "Even" თუ რიცხვი ლუწია, "Odd" თუ კენტია.

def even_or_odd(x):
    if x % 2 == 0:
        return "Even"
    else:
        return "Odd"
    

print(even_or_odd(4))
print(even_or_odd(7))