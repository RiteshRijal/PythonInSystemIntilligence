#this is how we create tuples
osTuple=("Mac","Linux","Windows")
print(osTuple)

#Print with idex
print(osTuple[2])

#Negative indexing
print(osTuple[-1])

#let's change it to list (change->list->then to tuple
osTuple=list(osTuple)
osTuple[1] ="FreeBSD"
osTuple=tuple(osTuple)
print(osTuple)




