#defining a function instead of using python given functions



def add_numbers(x1, x2, x3):
    print ("the result of adding the inputed numbers are: ", (x1 + x2 + x3))

first_value = int(input('Enter your first value: '))
second_value = int(input('Enter your second value: '))
third_value = int(input('Enter your third value: '))

add_numbers(first_value, second_value, third_value)


new_first_value = int(input('Enter your new first value: '))
new_second_value = int(input('Enter your new second value: '))
new_third_value = int(input('Enter your new third value: '))

add_numbers(new_first_value, new_second_value, new_third_value)

#note that the print function converts any data type to none type, henvce it cannot be usee for any further operations, to mitigate the issue, use the 'return' function


def name_function(school):
    print('THE NAME OF MY SCHOOL IS: ', school)

name_function('CSSA')

name_function(input('what is the name of your secondary school?: '))
