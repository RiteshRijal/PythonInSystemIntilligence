#!/usr/bin/env python3
import os

#Read demofile.txt by using Python and print everything to the screen .
a = open("demofile.txt", "r") #r means read, w means write, a means append
print(a.read()) # Read the entire file
a.close() #Good practice

#Read first 6 letters on demofile.txt by using Python and print everything to the screen .
b = open("demofile.txt", "r") # This will open my File in read mode
print(b.read(6)) # Read the first 6 characters of the file
b.close() #Good practice

#Read last two lines on demofile.txt by using Python and print last two lines to the screen .
c = open("demofile.txt", "r") # This will open my file in read mode
c.readline()
print(c.readline()) # Read the second line of the file
print(c.readline()) # Read the third Line of the file
c.close() # Good practice

#Read first two lines on demofile.txt by using Python and print first two lines to the screen  and close your file.
c = open("demofile.txt", "r") # This will open my file in read mode
print(c.readline()) # Read the second line of the file
print(c.readline()) # Read the third Line of the file

#Create demofile2.txt by using Python. Add this text to demofile2.txt by using Python "This is my demofile2.txt".
d = open("demofile2.txt", "w") # This will create a file named demofile2.txt
d.write("This is my demofile2.txt") # Write this text to the file
d.close() # Good practice

#Read your demofile2.txt by using Python and print everything to the screen.
e = open("demofile2.txt", "r") # Open the file in read mode
print(e.read()) # Read the content of the file
e.close() # Good practice

#Copy your demofile2.txt to demofile3.txt.
source = open("demofile2.txt", "r")
content = source.read()
source.close()

f = open("demofile3.txt", "w")
f.write(content)
f.close()

#Overwrite text "This is my demofile2.txt" on demofile3.txt with text "This is my demofile3.txt" by using Python.
g = open("demofile3.txt", "w")
g.write("This is my demofile3.txt")
g.close()

#Read demofile3.txt by using Python and print everything to the screen .
h = open("demofile3.txt", "r")
print(h.read())
h.close()

# Remove demofile2.txt
if os.path.exists("demofile2.txt"):
    os.remove("demofile2.txt")
    print("demofile2.txt has been removed.")
else:
    print("The file demofile2.txt does not exist.")



