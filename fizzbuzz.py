# Todays problem solve the fizzBuzz problem
# So we have to print fizz if the number is divisible by 3 and if its divisible by 5 we print buzz and if by both we print fizzBuzz


fizzBuzz = []

num = 1

while num <= 100:
    if num % 5 == 0 and num % 3 == 0:
        fizzBuzz.append("FizzBuzz")
    elif num % 5 == 0:
        fizzBuzz.append("Buzz")
    elif num % 3 == 0:
        fizzBuzz.append("Fizz")
    else:
        fizzBuzz.append(num)
        
    num += 1


print(fizzBuzz)



