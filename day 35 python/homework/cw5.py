# 5) ფუნქცია იღებს სტრინგს და აქრობს ბოლო სიმბოლოს, თუ ის "!" არის.

def symbol(a):
    lst = list(a)
    if lst[-1] == "!":
        lst.pop()
    return "".join(lst)

print(symbol(".>!"))
print(symbol(".>")) 