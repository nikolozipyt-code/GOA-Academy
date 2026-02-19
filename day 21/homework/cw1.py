# 1) გააკეთე თითოეულ ფუნქციაზე 3 - 3 დავალება: find(), append(), upper(), lower(), capitalize(), remove(), type(), min(), max().

#  find()
text = "python"
print(text.find("y"))


text = "hello world"
print(text.find("world")) 


text = "banana"
print(text.find("z"))



# append()
numbers = [1, 2, 3]
numbers.append(4)
print(numbers) 


fruits = []
fruits.append("apple")
fruits.append("banana")
print(fruits)  


mixed = [1, "hello"]
mixed.append(3.14)
print(mixed) 




# upper()
word = "python"
print(word.upper())   


text = "hello world"
print(text.upper())  


name = "messi"
print(name.upper())  




# lower()
word = "PYTHON"
print(word.lower())  


text = "MESSI"
print(text.lower())  


name = "NEYMAR"
print(name.lower())  




# capitalize()
text = "ilia topuria"
print(text.capitalize())  


word = "mMa"
print(word.capitalize()) 


sentence = "modric"
print(sentence.capitalize())




# remove()
numbers = [1, 2, 3, 2]
numbers.remove(2)
print(numbers)  


fruits = ["apple", "banana", "orange"]
fruits.remove("banana")
print(fruits)  


mixed = [1, "hello", 3.14]
mixed.remove("hello")
print(mixed) 




# type()
x = 5
print(type(x)) 


y = "hello"
print(type(y))  


z = [1, 2, 3]
print(type(z))




# min()
numbers = [4, 2, 7, 1]
print(min(numbers)) 


letters = ["b", "a", "c"]
print(min(letters)) 


values = [3.5, 2.1, 5.0]
print(min(values))






#  max()
numbers = [4, 2, 7, 1]
print(max(numbers)) 


letters = ["b", "a", "c"]
print(max(letters))  


values = [3.5, 2.1, 5.0]
print(max(values)) 
