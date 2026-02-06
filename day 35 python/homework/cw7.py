# 7)ფუნქცია აბრუნებს რიცხვების ჯამს 1–დან n–მდე.


def until_n(n):
    total = 0
    for i in range(1,n+1):
        total += i
    return total
    
print(until_n(100))
