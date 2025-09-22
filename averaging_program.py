#this program will average a certain number of scores
#declare some variables
#average = sum of scores / how many scores
sum = 0
average = 0
how_many_numbers = int(input("Please enter the amount of scores you wish to average "))
count = 0
score = 0

while count < how_many_numbers:
    score = float(input("Please enter a score to average "))
    sum = sum + score #keep a running total
    count = count + 1

average = sum / how_many_numbers
print("Your average is", average)