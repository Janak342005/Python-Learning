
while True:

    try:
        number = int(input("Enter a whole number : "))

        if number <= 0 :
            print("Re enter the number : ")
        else:
            break
    except ValueError:
        print("You have entered a wrong value")