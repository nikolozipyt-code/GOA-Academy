# 3) ფუნქცია იღებს სიას რიცხვებისგან და აბრუნებს მხოლოდ დადებითების ჯამს.

def sum_of_positives(numbers):
    total = 0
    for i in numbers:
        if i > 0:  
            total += i
    return total

print(sum_of_positives([-1, -3, 99, -103, 56.9, -99, 107, 1, 8, -9]))
