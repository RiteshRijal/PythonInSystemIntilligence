#!/usr/bin/env python3
# Create variable x with min() function and with values 1, 2 and 3. Create variable y with max() function and values 5, 10, 15).
from re import findall

import math # Import math module.
import json #Import Json
import re
x=min(1,2,3)
y=max(5,10,15)
# Print x and y to the screen as shown in screenshot.
print(x)
print(y)
# Create variable z with abs() function and with value -5.00.
z=abs(-5.00)
# Print z to the screen as shown in screenshot.
print(z)
# Create variable a with pow() function and with value of 2 to the power of 3.
a=pow(2,3)
# Print a to the screen as shown in screenshot.
print(a)
# Create variable b with math.sqrt() method with value 256.
b=math.sqrt(256)
# Print b to the screen as shown in screenshot.
print(b)
# Create variable c with math.ceil() method with value 1.5 and create variable d with math.floor() method with value 2.5.
c=math.ceil(1.5)
d=math.floor(2.5)
# Print c and d to the screen as shown in screenshot.
print(c)
print(d)
# Create variable e with math.pi constant. Print e to the screen as shown in screenshot.
e=math.pi
print(e)
# Create variable f with JSON content: { "name":"John Doe", "age":50, "city":"Vaasa" }
f= '{ "name":"John Doe", "age":50, "city":"Vaasa" }'
# Parse f and print name, age and city to the screen as shown in screenshot.
f1=json.loads(f)
print(f1.get("name"))
print(f1.get("age"))
print(f1.get("city"))
# Create variable h with content: { "name":"John Doe", "age":50, "city":"Vaasa" }
h = { "name":"John Doe", "age":50, "city":"Vaasa" }
# Create variable i where you convert h to JSON and print i to the screen as shown in screenshot.
i = json.dumps(h)
print(i)
# Create variable txt with string "Python for Systems Intelligence and Analytics".
txt="Python for Systems Intelligence and Analytics"
# Create variable j with findall("Python", txt) function.
j=findall("Python",txt)
# Print j to the screen as shown in screenshot.
print(j)
# Create variable k with search("Python", txt) function.
k = re.search("Python", txt)
# Print k to the screen as shown in screenshot.
print(k)
# Create variable l with split("\s", txt) function.
l = re.split(r"\s", txt)
# Print l to the screen as shown in screenshot.
print(l)
# Create variable m with sub("\s", "0", txt) function.
m=re.sub(r"\s", "0", txt)
# Print m to the screen as shown in screenshot.
print(m)
# Create try, except and finally. In try add print n. In except add print("An exception occurred") and in finally add print("The Try Except is finished").
try:
    print(n)
except:
    print("An exception occurred")
finally:
    print("The Try Except is finished")