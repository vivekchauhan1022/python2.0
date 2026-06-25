#Conditional statement

# if else condition

#Example 1: Even or Odd

num = int(input("enter numbe to check number is even or odd :"))

if num % 2 == 0:
    print("number is even")
else:
    print("number is odd")

#Example 2: Positive or Negative

num = int(input("enter number to check number is positive or negative :"))

if num >= 0:
    print("number is positive")
else:
    print("number is negative")

#Example 3: Pass or Fail

mark = int(input("enter your mark :"))

if mark >= 35:
    print("PASS")
else:
    print("FAIL")

#Example 4: Greater Number

A = int(input("enter first number :"))
B = int(input("enter second number :"))

if A > B:
    print("A is greater")
else:
    print("B is greater")

#Example 5: Voting Eligibility

age =  int(input("enterr your age :"))
 
if age >= 18:
    print("you are eligible for voting")
else:
    print("sorry you are not eligible for voting")