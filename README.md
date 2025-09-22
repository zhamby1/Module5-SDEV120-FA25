# Loops

Loops repeat code until a condition is met. Loops use the same conditional operators that if-else statements use.  They just repeat code instead.

Please consider the following when using a loop.

1. Do not make an infinite loop...these are caused by not changing the loop variable within the body of the loop.

2.  Decide if your loop will count or condition(sentinel/flag) controlled.

3. Make sure your logic and conditional operators are sound before creating a loop


# Types of Loops - While Loop

A while loop is used when you wish to loop until a condition is met.

Example - While I am eating...continue to do so until full.

Python uses the following syntax for while loops:

```python
while(condition):
```
Parenthesis are optional

In the condition part of the while loop, you can put in any comparision you would with an if-else statement.  The difference between this and Raptor is that the loop continues while the condition is true (which is most programming languages)

Example using flag/sentinel values

```python
keep_going == "y"
while keep_going == "y":
    print("Program is running")
    keep_going == input("Do you wish to keep going.  Press y and enter for yes, or n and enter for no")
```

Example with count-controlled loops

```python
#loop variable
#loops that are count controlled ALWAYS use ints.  If taking input, you need to convert
say_hello_number = int(input("Please enter the number of times you want to say hello "))

count = 0

while count < say_hello_number:
    print("Hello")
    count = count + 1

print("Thanks for using our program")
```

While loops or for loops (we will see this later), also do a great job of keeping up with running totals.  They do this by adding value each time the loop runs

## Types of Loops - For Loop
For loops are count controlled (only) loops that execute a certain number of times. The look a little different for a while loop in that all the variables use to control the loop are put within the loop condition.

Syntax for a for-loop in python

```python
for counter in range(start,stop,increment)
```

For loops basically say for this variable, count in the range where we start at a number, stop at a number, and increment by a certain amount

Example

```python
for counter in range(0,10,1):
    print(counter)
```
Often times, instead of the word counter for our loop variable, for loops often use the letter i.  The letter i represents the term iteration. So if you go looking on the internet for examples, it will probably look something like this

```python
for i in range(0,10,1):
    print(i)
```
