# 1)შექმენით ფუნქცია, შემოიტანეთ ერთი რიცხვი, თუ დადებითია დააბრუნეთ True, თუ უარყოფითი დააბრუნეთ False

def Positive_Negative(number):
    if number >= 0:
        return "Positive"
    else:
        return "Negative"
print(Positive_Negative(6))