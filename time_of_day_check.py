hour = int(input("What is the time right now? (24 hour format)"))
if 0 <= hour <= 5:
    print ("Midnight")
elif 6 <= hour <= 12:
    print ("Morning")
elif 13 <= hour <= 15:
    print("Afternoon")
elif 16 <= hour <= 18:
    print("Evening")
elif 19 <= hour <= 23:
    print("Night")
else:
    print("Invalid hour!")
