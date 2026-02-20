import myModule1

myModule1.greeting("Jani") #This is how I call function from my module
myModule1.greeting("Jennifer") #This is how i call function second time with different name

a = myModule1.person2["name"]
b = myModule1.person2["age"]
c= myModule1.person2["country"]

print("Name: " + a)
print("Age: " + str(b)) #This is type cast to string
print("Country: " + c)

d = myModule1.person1["name"]
e = myModule1.person1["age"]
f = myModule1.person1["country"]

print("Name: " + d)
print("Age: " + str(c)) #This is type cast to string
print("Country: " + d)