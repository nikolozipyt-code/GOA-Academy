# 1) შექმენით რამე ჩვეულებრივი dictionary, იყოს მაგ. მეგობრის ან ოჯახის წევრის სახელი, გვარი, ასაკი და ერთი ნებისმიერი რამ
dict = {
    "name": "Nikolozi",
    "lastname": "Gurchiani",
    "age": 12,
    "hobby": "Football"
}


print(dict)

# 2) for ლუპის გამოყენებით იგივე dictionary-დან დაპრინტეთ ყველა key
for key in dict:
    print(key)

# 3) for ლუპის გამოყენებით იგივე dictionary-დან დაპრინტეთ ყველა value
for value in dict.values():
    print(value)

# 4) საკვანძო სიტყვის გამოყენებით წაშალეთ ერთი key თავისი value-თი
del dict["hobby"]
print(dict)

# 5) ახსნილი ფუნქციის გამოყენებით მთლიანი dictionary-დან ამოშალეთ ერთი ნებისმიერი key
age  = dict.pop("age")
print(dict)

# 6) ახსნილი ფუნქციის გამოყენებით გააპრიალეთ მთლიანი dictionary (წაშალეთ ყველაფერი ;დ)
dict.clear()
print(dict)

# 7) აიღეთ არსებული  dictionary-დან ასაკი, და შეუცვალეთ  მას მნიშვნელობა
dict["hobby"]="tiktokis sqrolva"
print(dict)


