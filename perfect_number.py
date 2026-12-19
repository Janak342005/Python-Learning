# Find all the perfect number between 1 to 30 which we already know are 6 and 28.   
# A perfect num is the one  which if its all positive divisor are added results in the num. 


# Approach to take we first take the num through an outer loop, then we check for all of its divisor inside loop. Then at last we add all of the divisor and check if we get the same num or not.   


perfect_num = []

for num in range(1,100000):
    divisor = []

    for divisor_of_num in range(1, (num // 2 + 1)):
        if num % divisor_of_num == 0:
            divisor.append(divisor_of_num)


    if sum(divisor) == num:
        perfect_num.append(num)


print(perfect_num)