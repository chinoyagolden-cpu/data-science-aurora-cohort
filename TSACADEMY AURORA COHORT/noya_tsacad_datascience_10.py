# define a function


def is_even(number):
    if number % 2 == 0:
        return True
    else: 
        return False

print(is_even(7))
print(is_even(9))
print(is_even(10))



def is_odd(number):
    return number % 2 != 0

print(is_odd(7))
print(is_odd(9))
print(is_odd(10))