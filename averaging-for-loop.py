score = 0
sum = 0
average = 0
how_many_numbers = int(input("Please enter the number of scores you wish to enter "))

#you can also use variables as start,stop, or increments instead of raw values if you wish

for i in range(0,how_many_numbers,1):
    score = float(input("Please enter your score "))
    sum = sum + score

average = sum / how_many_numbers
print("Your average is", average)