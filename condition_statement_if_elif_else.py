#Conditional statement

# if elif else

#Find the largest of three numbers.
A = int(input("enter first number :"))
B = int(input("enter second number :"))
C = int (input("enter third number :"))

if A > B and A > C:
    print("A is greater")
elif B > C and B > A:
    print("B is greater")
else:
    print("C is greater")
    
#Display the day name based on a number (1–7).

day = int(input("enter number 1 to 7 for display day :"))

if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thusday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturdat")
elif day == 7:
    print("Sunday")
else:
    print("Wrong number entered..")







#Display grades (A, B, C, Fail) based on marks.
#Check whether a number is positive, negative, or zero.
#Calculate a discount based on the purchase amount.