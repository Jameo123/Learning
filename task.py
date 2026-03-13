import random
target_number = random.randint(1,100)

firstguess = int(input("Enter your first guess: "))
if target_number == firstguess:
    print("Your guess is correct")
elif target_number > firstguess:
    print("Your guess is too low")
else:
    print("Your guess is too high")

if target_number != firstguess:
    secondguess = int(input("Enter your second guess: "))
    if target_number == secondguess:
        print("Your guess is correct")
    elif target_number > secondguess:
        print("Your guess is too low")
    else:
        print("Your guess is too high")

    if target_number != secondguess:
        thirdguess = int(input("Enter your third guess: "))
        if target_number == thirdguess:
            print("Your guess is correct")
        elif target_number > thirdguess:
            print("Your guess is too low")
        else:
            print("Your guess is too high")

