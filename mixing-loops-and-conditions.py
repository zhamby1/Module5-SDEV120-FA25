#lets mix and match conditionals with loops
#this program asks the user to guess a secret password..if the password is correct it breaks loops, if not asks again

#create an empty string for password
password = ""

#while the password does not equal the word secret...keep going
while password != "secret":
    password = input("Guess the password ")
    if password != "secret":
        print("Not the right answer...try again")


print("You guessed the password! Congrats!!!")