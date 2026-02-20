#Basic Dictionaries
person={
    "name":"Ritesh Rijal",
    "age":29,
    "age":30
}
person2 ={
    "name":"Swastika Sitaula",
    "age":26
}

#This is how we print Dict
print(person)
print(person2)
print(person["name"],person["age"])
print(person2["name"], person2["age"])
person["age"] =31
print(person)

#Add something
person2["favourite color"]= "Red"
print(person2)

#Remove something
person2.pop("age")
print(person2)
