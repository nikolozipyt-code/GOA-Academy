# 20) BONUS დავალება !  შექმენი სისტემა ნებისმიერ თემაზე პროგრამა სადაც განვლილი მასალა და რა თქმა უნდა for-loop გექნება გამოყენებული  ყველაზე კარგად ვისაც ექნება დავალება შესრულებული მას დავუწერ მაქსიმალურ აურას!  შემდგომ გაკვეთილზე p.s თუ შევამჩნიე ხელოვნური ინტელექტის გამოყენება ქულები გაგინულდებათ.

print("Quiz about FC Barcelona")
print("This is an interesting quiz about the football club Barcelona")
print()

print("Who has scored the most  for Barcelona?")
print("a) Lionel Messi")
print("b) Xavi")
print("c) Andres Iniesta")
Quiz= input("Enter your answer (a/b/c): ")

if Quiz == "a":
    print("Correct! Lionel Messi has scored the most goals for Barcelona.")
elif Quiz == "b":
    print("Incorrect. ")
elif Quiz == "c":
    print("Incorrect. ")
else:
    print("Please choose one of the options: a, b, or c.")
print()
 


print("Who has won the most trophies at FC Barcelona?")
print("a) Neymar")
print("b) Lionel Messi")
print("c) Puyol")
Quiz= input("Enter your answer (a/b/c): ")

if Quiz == "b":
    print("Correct! Lionel Messi has won the most trophies at FC Barcelona.")
elif Quiz == "a":
    print("Incorrect. ")
elif Quiz == "c":
    print("Incorrect. ")
else:
    print("Please choose one of the options: a, b, or c.")
print()




print("How many La Liga trophies has FC Barcelona won?")
print("a) 19")
print("b) 33")
print("c) 28")
Quiz= input("Enter your answer (a/b/c): ")

if Quiz == "c":
    print("Correct! FC Barcelona has won 28 La Liga")
elif Quiz == "a":
    print("Incorrect. ")
elif Quiz == "b":
    print("Incorrect. ")
else:
    print("Please choose one of the options: a, b, or c.")
print()



Corect_Answers=["a) Lionel Messi", "b) Lionel Messi", "c) 28"]
for i in Corect_Answers:
    print("Corect Answers", i)

   