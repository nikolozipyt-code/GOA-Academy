# 6) ფუნქცია აბრუნებს სიაში დადებითი რიცხვების რაოდენობას.

def count_positives(lst):
    count = 0
    for i in lst:
        if i > 0: 
            count += 1
    return count

numbers = [1, -3, 5, 0, -2, 4]
print(count_positives(numbers)) 
