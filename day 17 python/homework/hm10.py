# 10)შექმენით კალკულატორის ფუნქცია რომელიც შეკრიბას გამოაკლებს გაამრავლებს და გაყოფს 2 რიცხვს ერთმანეთზე და შემდეგ გამოიძახეთ ეს ფუნქცია

number1=float(input("Enter number1: " ))
mathsymbol=input("Enter mathsymbol: +, -, * or %: " )
number2=float(input("Enter number2: " ))


def math(a, symbol, b):
    if mathsymbol == "+":
        return a + b
    elif mathsymbol == "-":
        return a - b
    elif mathsymbol == "*":
        return a * b
    elif mathsymbol == "/":
        return a / b
    else:
        return "You chose the wrong mathematical symbol or number1 or number2"


result = math(number1, mathsymbol, number2,)
print("Result:", result)




    
                        