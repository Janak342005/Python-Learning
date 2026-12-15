# Take money then count the lowest denomination to reach it using 500, 200, 100, 50, 20, 10 , 5, 2, 1

amount_received = float(input("Enter the amount you received from customer:- "))


available_denominations = [500, 200, 100, 50, 20, 10, 5, 2, 1]

remaining = amount_received

for note in available_denominations:
    count = remaining // note
    remaining = remaining % note

    if count != 0:
      print(note, "x", count)
