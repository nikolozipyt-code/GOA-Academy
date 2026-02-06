# 5)შექმენით ფუნქცია, სადაც პარამეტრი იქნება ასაკი, if statement-ის გამოყენებით, თუ ასაკი მეტია 18ზე გამოიტანეთ True, სხვა შემთხვევაში False

def check_age(age):
    if age > 18:
        return True
    else:
        return False
print(check_age(20)) 
print(check_age(15)) 