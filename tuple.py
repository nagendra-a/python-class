# thistuple=("apple","banana","cherry")
# print(thistuple)
# print(len(thistuple))
# print(tuple[2])

# thistuplemain=(1,)
# print(thistuplemain)

# thistuple=("apple","banana","cherry")
# print(type(thistuple))

# thistuple3=tuple(("apple","banana","cherry"))
# print(thistuple3)


# thistuple3=tuple(("apple","banana","cherry"))
# print(thistuple3[-1])


# thistuple3=tuple(("apple","banana","cherry" ,1,2,3,4,5,6,7,8))
# print(thistuple3[-6:])

# tuple33=("simran","karina","shivani","krishna")
# if "NIELITS" in tuple33:
#     print("yes,'NIELITS' is in the tuple")
# else :
#     print("no")

# x=("apple","banana","cherry")
# y=list(x)

# y[1]="kiwwi"
# x=tuple(y)
# print(x)

# nexttuple =("cherry","kiwi","banana","melon","mango")
# y=list(nexttuple)
# y.append("orange")
# nexttuple = tuple(y)
# print(nexttuple)

# thistuple = ("apple","banana","cherry")
# y =("orange",)
# thistuple += y
# print(thistuple)

# nexttuple =("cherry","kiwi","banana","melon","mango")
# y=list(nexttuple)
# y.remove("kiwi")
# nexttuple = tuple(y)
# print(nexttuple)

# thistuple = ("apple","banana","cherry")
# del thistuple
# print(thistuple)

#=================================================unpacking tuple===========================================================#

# thistuple = ('apple',"banana","cherry","sidd")
# (a,b,c,d)= thistuple
# print(a)
# print(b)
# print(c)
# print(d)


# fruits= ('apple',"banana","cherry","kiwi","melon","orange")
# (a,b,c,*other)= fruits
# print(a)
# print(b)
# print(c)
# print(other)

# #============================================================for loop in tuples=====================================================

# thistuple = ("apple","banana","cherry")
# for x in thistuple:
#     print(x)

# loop  through the index numbrrs of tuple

# thistuple=("apple","banana","cherry")
# for i in range(len(thistuple)):
#     print(thistuple[i])

# join two tuples

tuple1 = ("a","b","c")
tulpe2 = (1,2,3)

tuple3 = tuple1 + tulpe2
print(tuple3)
 
 # multiply the tuple 
x = tuple1* 2
print(x)

# count method
thistuple =( "mango","banana","cherry","apple")
x = thistuple.index("apple")
print(x)

# decare a set using curly braces

myset = {"apple","banana","cherry"}