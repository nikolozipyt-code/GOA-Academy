#  4) შეამოწმე, რომ ორივე დადებითია (ანუ ორივე მეტია 0-ზე). თუ ასეა დაბეჭდე "ორივე პირობა სწორია", წინააღმდეგ შემთხვევაში  "პირობა არასწორია". 

number1=int(input("Enter your number "))
number2=int(input("Enter your number "))

if number1 > 0 and number2 > 0:
    print("Both conditions are correct")
else:
    print("One or both conditions are met")

