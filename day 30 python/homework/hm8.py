# 8) შექმენი ორი ცარიელი set, პირველს დაამატე რიცხვები 1 და 2, მეორეს დაამატე რიცხვები 2 და 3, შემდეგ გააერთიანე ისინი.

numbers = set()
numbers1 = set()
numbers.add(1)
numbers.add(2)
numbers1.add(2)
numbers1.add(3)
mix = numbers.union(numbers1)
print(mix)