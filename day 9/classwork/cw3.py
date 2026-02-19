#  2) მიიღებთ ტემპერატურა, რომელიც იქნება მთელი რიცხვი, თუ ტემპერატურა ნაკლებია ნულზე გამოიტანეთ 'ცივა', თუ ტემპერატურა ნაკლებია 15ზე გამოიტანეთ 'გრილა', სხვა შემთხვევაში გამოიტანეთ 'ცხელა'

temperature=int(input("Enter temperature "))

if temperature < 15 and temperature > 0:
   print("grila")
elif temperature < 0:
   print("civa")
else:
   print("cxela")