#we want to us if-else to branch to stop if the condition is true, or keep the loop going if it is false
#we can use a keyword called break to just break a loop without a sentinel value
#we also do not have to use a loop variable, we can actual just say while true

#this program will keep asking the user to accept the terms and conditions of the program before it will let them use it

#first we say while true

while True:
    accept_tc = input("Please accept the T&C by press y and enter ")
    if accept_tc == "y":
        break
    else:
        print("You cannot use the program until you accept the T&C")

print("You can now use the program")

#another example using course grades

course_grade = input("Give me your letter grade for the class in capital letters ")
print("To pass this class you have to have a C or better.  You keep taking it until you get a C")

while True:
    if course_grade == "A":
        print("You Passed!")
        break
    elif course_grade == "B":
        print("You passed!")
        break
    elif course_grade == "C":
        print("You passed")
        break
    else:
        print("Keep going...you cannot pass until you get a C or better")
        course_grade = input("Did you pass yet?  Put in the letter grade you got!")

print("You passed the class....yay")