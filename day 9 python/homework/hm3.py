#  3) გააკეთეთ სისტემა სადაც თუ მომხმარებლის ასაკი ნაკლებია 18-ზე დაპტინტეთ 'დაბლოკილი ხარ', სხვა შემთხვევაში 'ზრდასრული ხარ'

age=int(input("Enter your age: "))

if age >= 18:
    print("You are an adult")
else:
    print("You are blocked")