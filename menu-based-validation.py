#create a program that where you ask the user for 2 numbers
#then then have to choose if they want to add or subtract those two numbers

number1 = 0
number2 = 0
answer = 0

choice = input("Welcome to my program!  Do you wish to add or subtract.  To add type in the word 'add' and enter to subtract type in the word 'subtract' and enter ")

#the user will be able to choose between adding or subtracting...as an exit condition, they can also type in the word exit that we will take care of in a bit.

while choice != "exit":
    if choice == "add":
        number1 = float(input("Please give me the first number you wish to add "))
        number2 = float(input("Please give me the second number you wish to add "))
        answer = number1 + number2
        print("Your answer is", answer)

    elif choice == "subtract":
        number1 = float(input("Please give me the first number you wish to subtract "))
        number2 = float(input("Please give me the second number you wish to subtract "))
        answer = number1 - number2
        print("Your answer is", answer)

    else:
        print("You did not enter a valid menu option..please try again")

    choice = input("Please type in the word exit and enter to exit the program...or type in the word add or subtract to run the program again. ")

print("Thanks for using our program!")