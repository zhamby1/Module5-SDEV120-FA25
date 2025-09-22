#print all the vlaues of 0 through 9
#for loops are count controlled
#syntax is for variablename in range(start,stop,increment)

#the stop is always a < not less than or equal to

for i in range(0,10,1):
    print(i)


print("****************************")

#some shorthand - you can shorthand a for loop by using its defaults
#one default is assuming that the start is 0, and the increment is 1.  you just have to give the stop
#the following will do the same thing as the for loop above

for i in range(10):
    print(i)

print("************************************")

#you can also increment by something other than one...like count by 2s
for i in range(0,10,2):
    print(i)

print("**************************************")

#you can also count down.  the increment just has to be a negative value, and the start and stop are reversed
for i in range(10,0,-1):
    print(i)