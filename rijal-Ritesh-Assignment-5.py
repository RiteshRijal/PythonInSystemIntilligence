#!/usr/bin/env python3

#Basic Structure of Function
def my_fist_function(): #This is how we create function
    print("This is my first function in assignment 5")

#This will call function my_first_function
my_fist_function()
print("\n")

#This is function with parameter
def my_second_function(name):
    print( name+" Doe")

#This will call function my_second_function and pass parameter
my_second_function("John ")
my_second_function("Jane ")
print("\n")

class Person:
    def __init__(self,name,age): #This is how we create a constructor
        self.name=name
        self.age=age

    def printnameage(self):
        print(self.name, )

p1 = Person("John", 50)
p2 = Person("Jane", 50)

print(p1.name)
print(p1.age)
print(p2.name)
print(p2.age)
print("\n")
p1.printnameage()
p2.printnameage()
