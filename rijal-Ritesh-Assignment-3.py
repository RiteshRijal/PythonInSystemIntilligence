#!/usr/bin/env python3
# Print 1+1, 1-1, 1x1 and 1/1 to screen .
print(1+1)
print(1-1)
print(1*1)
print(1/1)
print("\n")
# Create list called myfirstlist with values 1,2,3,4 and 5.
myfirstlist=[1,2,3,4,5]
# Printing list .
print(myfirstlist)
print("\n")
# Print each and every value of list individually .

print(myfirstlist[0])
print(myfirstlist[1])
print(myfirstlist[2])
print(myfirstlist[3])
print(myfirstlist[4])
print("\n")

# Sort your list in reverse order and print your reversed list to the screen.
#n= len(myfirstlist)
#p=[]
#y=n
#for x in range(n):
#    y = y - 1
#    p.append(myfirstlist[y])
#print(p)
print(list(reversed(myfirstlist)))
print("\n")
# Print each and every reversed value of the list individually to the screen .
for item in myfirstlist:
    print(item)
print("\n")

# Create tuple called myfirsttuple that contains values:  last name,  age, True and float 1.5.
a=("Rijal",27, True, 1.5)
# Print your tuple to the screen .
print(a)
print("\n")
# Create 3 sets: set1, set2, set3. Set1 contains values: one, two and three. Set2 contains values 1,2 and 3. Set3 contains values true and false.
set1={'one','two','three'}
set2={1,2,3}
set3={True,False}
# Print all 3 sets to the screen .
print(set1)
print(set2)
print(set3)
print("\n")
# Create dictionary that contains 3 keys: Course, language and year with values: Python for Systems Intelligence and Analytics, Python and 2025.
dictionary={
    "Course":"Python for Systems Intelligence and Analytics",
    "language":"Python",
    "year":2025
}
# Print dictionary to the screen .
print(dictionary)
print("\n")


