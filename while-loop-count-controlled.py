#loop variable
#loops that are count controlled ALWAYS use ints.  If taking input, you need to convert
say_hello_number = int(input("Please enter the number of times you want to say hello "))

count = 0

while count < say_hello_number:
    print("Hello")
    count = count + 1

print("Thanks for using our program")