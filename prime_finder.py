prime_num = []

for num in range(1,8):
    for maybePrime in range(2,num):
        if num % maybePrime != 0:
            prime_num.append(maybePrime)


print(prime_num)