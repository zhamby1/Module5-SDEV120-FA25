#the following program will take in a number and double it
#we need to validate the data to make sure that we are taking in a number
#for instance if the user gives us a string we need some way to either stop the program
#or better re ask the question until we get the correct data type

is_number = False

while is_number == False:
    my_number = input("Please give me a number to double ")

    #we can use a built in function in python to check if a string value can be converted into a numerical value
    #isdigit() checks to see if a string is a digit
    #isdigit() is technically something called a method...all this means is that it is a function that is part of a variable or object..we use . notation

    if my_number.isdigit():
        my_number = float(my_number)
        my_number = my_number * 2
        print(my_number)
        is_number = True
    else:
        print("Please enter a numerical value.  You cannot use text in this program")