#Simple Array
oses=["Windows","Linux","Darwin"]
a= oses[0]
print(a)

#Change something
oses[2]="FreeBSD"
print(oses)

#Calculating number of elements in the oses array
b = len(oses)
print(b)

#overwriting the existing content of the file
f = open("demofile2.txt", "w") # Open the file in write mode
f.write("This is my new text in demofile2.txt") # This will overwrite the existing content
f.close() # Good practice
g =open("demofile2.txt", "r") # Open the file in read mode
print(g.read()) # Read the content of the file
g.close() #Good practice
