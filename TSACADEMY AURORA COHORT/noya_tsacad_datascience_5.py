#Inbuit functions (input, type, str, print, int... etc)
# ever datatype has a set of methods that can be used to manipulate them

name = input("what is your name? ").split(sep = " ")

name = input("what is your name? ").split(sep = " ")[-2]

print(f"Hello, {name.upper()}..... ")

print(f"Hello, {name.upper()}..... ")

book = input("what is the name of the book that you are currently reading? ").split(sep = " ")[-1]

print(f"The name of the book i am currently reading is, {book.upper()}  ")


father_name = input("what is your dads name? ")
mother_name = input("what is your moms name? ")

print(f"Myfather's name is {father_name.upper()}, while my mothers name is {mother_name.lower()} ")