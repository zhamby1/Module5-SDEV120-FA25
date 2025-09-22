#this is a while loop and will keep going until a condition is met
#this program will keep going until you press n and enter

#loop variable / flag
keep_going = "y"

while keep_going == "y":
    print("Program is running")
    #you must change the loop variable so that the loop can exit
    keep_going = input("Do you wish to continue? Press y and enter for yes, or n and enter for no ")

print("Thanks for using our program")