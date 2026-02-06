#  5) დაწერეთ კოდი, სადაც პროდუქტები რისიც ყიდვა გვინდა, ჯამში ღირს 22.50 ლარი, თუ გვაქვს ამაზე მეტი, მაშინ გამოვიტანოთ 'ხურდა: 22.50 - ფული რაც გვაქვს', თუ არ გვყოფნის მაშინ გამოვიტანოთ: 'გაკლია 22.50 - რაც გვაქვს'
price = 22.50
amount=float(input("Enter your amount: "))

if amount > price:
    change=amount-price
    print(f"change is {change} lari")
elif amount == price:
    print("You are not entitled to the change")
else:
    change1=price-amount
    print(f"You are missing {change1} lari")
