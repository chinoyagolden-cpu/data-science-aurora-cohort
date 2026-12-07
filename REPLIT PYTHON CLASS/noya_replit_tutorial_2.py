#modulo %

num_1 = int(input("enter the first value: "))
num_2 = int(input("enterthe second value: "))

print (" ")

modulo = float(num_1 % num_2)

print(modulo)

if modulo == 2:
    print("the modulo is an even number")
else:
    print("the modulo is an odd number")

if num_1 % 2 == 0:
    print("the num_1 is an even number")
else:
    print("the num_1 is an odd number")