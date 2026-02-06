#  11)1-დან 10-მდე თუ რიცხვი იყოფა სამზე გამოიტანე True, სხვა შემთხვევაში False

for i in range(10):
    if i %3 == 0:
        print(i, "True")
    else:
        print(i, "False")
    