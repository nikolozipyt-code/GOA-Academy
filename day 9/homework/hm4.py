#  4) დაწერეთ კოდი რომელიც იქნება შუქნიშანის მსგავსი სისტემა, თუ სიტყვა არის 'მწვანე' გამოიტანეთ 'წადი', თუ ფერი არის ყვითელი მაშინ გამოიტანე 'მოემზადე', სხვა შემთხვევაში, ანუ წითელზე 'გაჩერდი'

colour=input("Enter colour (green, yellow or red): ")

if colour == "green":
    print("Go")
elif colour == "yellow":
    print("get ready")
else:
    print("stop")