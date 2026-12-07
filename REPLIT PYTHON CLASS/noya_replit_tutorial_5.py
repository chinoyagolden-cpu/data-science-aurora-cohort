#to check if a year is a leap year

year = int(input("Enter the year in question: "))

if year % 4 == 0:
    print(f"the year {year} is a leap year")
else: 
    print(f"the year {year} is not a leap year")
    