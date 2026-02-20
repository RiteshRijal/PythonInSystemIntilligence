#Here we are creating a list
oslist=["Windows", "Linux", "Mac"]

#This is how we print List
print(oslist)

print(oslist[0]) #print windows
print(oslist[1]) #print Linux
print(oslist[2]) #print Mac

#So here we are changing one item in the list
oslist[2] = "FreeBSD"
print(oslist)

#This is how we add item in list
oslist.append("Mac")
print(oslist)

#Sorting the List
oslist.sort()
print(oslist)
