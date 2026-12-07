# nested if/else statements
print("welcome to the chinoya's rollercoaster!")

print(" ")

weight = int(input("what is your weight in kg?: "))

if weight <70:
    print("you can ride on the rollercoaster👌👌")
    age = int(input("what is your age in years?: "))
    if age >= 18:
        print("you have to pay $ 100 to access the rollercoaster")
    elif age < 16 and age >=10:
        print("you have to pay $ 35 to access the rollercoaster")
    else:
        print("you have to pay $ 50 to access the rollercoaster")
    
else: 
    print("Access denied to the rollercoaster")