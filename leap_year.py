# Check if the given year is leap year or not
# Leap year checkers are if divisble by 4, but not if divisble by 100 but lepa year is also divisble by 400

years = [2024, 1900, 2000, 2023]



def leapYearChecker(year):

 if year %  4 == 0 and ( year % 400 == 0  or year % 100 != 0):
    print(f"{year} is a leap year")

 else:
    print(f"{year} is not a leap year")


for year in years:

    leapYearChecker(year)




