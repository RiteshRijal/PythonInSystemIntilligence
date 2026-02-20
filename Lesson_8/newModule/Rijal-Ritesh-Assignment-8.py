#!/usr/bin/env python3

import myModule # import module myModule
import platform # import inbuild module platform
from numpy import random
import pandas as pd
from scipy import constants
import matplotlib.pyplot as plt
import os


base_dir = os.path.dirname(__file__)
file_path = os.path.join(base_dir, "visitor_statistics.csv")

#print mymodule greeting and person details to the screen.
myModule.greeting("John") #This is how I call function from my module

a=myModule.person1["name"]
b=myModule.person1["age"]
c=myModule.person1["country"]

print("Name: " + a)
print("Age: " + str(b))
print("Country: " + c)

d=myModule.person2["name"]
e=myModule.person2["age"]
f=myModule.person2["country"]

print("Name: " + d)
print("Age: " + str(e))
print("Country: " + f)

#print text "Platform: and your platform name" by using platform name to the screen.
print("Platform: "+ platform.platform())

#Next, use numpy library and generate a random number from 0 to 1000 and print it to the screen as shown in screenshot.
g = random.randint(0, 1001) #This generates random number between 0 - 1000.
print("Random number: " + str(g)) #Type casting to random number

#Use Pandas module and load CSV file visitor_statistics.csv to the DataFrame and print it to the screen as shown in screenshot.
df = pd.read_csv(file_path)
print(df.to_string())

#Use SciPy module and print minute, hour, day, week and year in seconds to screen.
print("Unit of seconds")

# I am trying to do by calling function
def conver_to_sec(name):
    name = name.lower()
    if "min" in name:
        print("Minute:", constants.minute)
    elif "hour" in name:
        print("Hour:", constants.hour)
    elif "day" in name:
        print("Day:", constants.day)
    elif "week" in name:
        print("Week:", constants.week)
    elif "year" in name:
        print("Year:", constants.year)

conver_to_sec("Let's convert to min")
conver_to_sec("hour")
conver_to_sec("Convert sec to day")
conver_to_sec(" In week how many sec is actually presented?")
conver_to_sec(" year")


#Finally use Pandas plotting and plot visitors_statistics.csv to the screen.
df2= pd.read_csv(file_path)

# Plot
plt.figure()
plt.plot(df["Date"], df["All visitors"])
plt.show()