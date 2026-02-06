# 4) შექმენით სეტი და დაამატეთ რამდენიმე რიცხვი შემდეგ ჯერ remove ით ამოაგდეთ რიცხვები და შემდეგ discard ით დაბეჭდეთ დახელახლა დაამატეთ update ით რიცხვები

my_set = set()

my_set.update([1,2,6,9,0,3,5])

my_set.remove(1)
my_set.remove(9)

my_set.discard(0)
my_set.discard(5)

my_set.update([1,9,0,5])

print(my_set)