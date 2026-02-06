score=int(input("Enter your score "))
if score >= 81:
    print("you passed the test")
else:
    print("you failed at test")
    print("you missed", 81-score)