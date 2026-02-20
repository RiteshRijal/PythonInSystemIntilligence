
# All most every thing in the python is an object, with its properties and method
# A class is like an object constructor, or a blueprint to create for creating object

class MyFirstClass: #This is how we create a class
    a=10           #This is a class variable

# This is an object
a1 = MyFirstClass() #Thid is how we create object of a class
print(a1.a)

# class with constructor

class Person:
    def __init__(self,name,age): #This is how we create a constructor
        self.name=name
        self.age=age

    def my_first_class_function(self):
        print("Hi, my name is " +self.name+" and my age is"+ str(self.age))

#This is how we c
p1=Person("Ram",25)
p2=Person("Ritesh",27)

print(p1.name + "," + str( p1.age))
print(p2.name + "," + str( p2.age))