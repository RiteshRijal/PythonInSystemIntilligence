#!/usr/bin/env python3
#Create two integer variables: x = 10 and y = 11.
x=10
y=11
#Create if statement: if x is greater than y then print "x is greater than y" to the screen.
if x>y:
    print("x is greater then y") #Print if x is greater.
#Create elif statement: if x is equal to y then print "x and y are equal" to the screen.
elif x==y:
    print("x is equal to y")   #Print if x and y is equal.
#Create else statement: print "y is greater than x" to the screen.
else:
    print("y is greater than x") #Print else if both is not meet and y is greater.
print("\n")


#Create three variables: a = 100, b = 50 and c 200.
a=100
b=50
c=200
#Create: if a is greater than b and if c is greater than a statement which prints "a and c greater than b" to the screen.
if a>b:
    if b>c:
        print("a and b  is greater then c")
    else:
        print("a and c  is greater then b")
else:
    if a>c:
        print("a and b is greater then c")
    else:
        print("c and b is greater then a")

print("\n")
#Create variable i which is 1. Create while loop which prints a number to the screen until number is 10.
i=1
for x in range(100):
    print(i)
    i=i+1
    # When number is 10, print i is no longer less than 10" to the screen.
    if i>=10:
        # Printing when the condition meet
        print("i is no longer less then 10")
        break
print("\n")


#Create lis called oses which contains these values: Windows 10, Windows 11, macOS, Linux and BSD.
lis=["Windows 10", "Windows 11", "macOS", "Linux", "BSD"]

#Print entire list to the screen using for loop one by one and finally "Finished!" when all the items are printed as shown in screenshot.
for x in lis:
    print(x)
else:
    print("Finished!")
print("\n")

#Create another list called oses2 which contains only one item: macOS
oses2=["macOS"]
#Start printing oses and compare result to the oses2. When oses2 is found, stop printing items to the screen as shown in screenshot.
for x in lis:
    if x in oses2:
        break
    print(x)


