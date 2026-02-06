# 10) უნქცია იღებს სტრინგს და აბრუნებს რამდენი 'a' ან 'A' არის მასში.

def how_many_a(a):
    count = 0
    for i in a:
        if i == "A" or i == "a":
            count += 1
    return count
print(how_many_a("Ananas"))