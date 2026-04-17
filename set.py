# decare a set using curly braces

# myset = {"apple","banana","cherry"}
# print(myset)

# myset = {"apple","banana","cherry",True,1,0,2,3,}
# print(myset)

# myset = {True,1,True,False,0,True,1,False,0}
# print(myset)

# x ={"apple","banana","cherry"}
# print("The length of x set is :", len(x))

# x ={"apple","banana","cherry"}
# print(type(x))

# myset2=set(("apple","banana","cherry"))
# print(myset2)

# x={"apple","banana","cherry"}
# for i in x :
#     print(i)

# x={"apple","banana","cherry"}
# for apple in x:
#     print("yes , apple is in set x")

# thisset= {"apple", "banana","cherry"}
# print("banana" in thisset)

# thisset  ={ "apple","banana","cherry"}
# thisset.add("simran")
# print(thisset)

# anotherset = {"mango","grapes","orange"}
# main={"apple","nagendra","cherry"}
# main.update(anotherset)
# print(main)

# thisset = {"apple","banana","cherry"}
# thislist = ["apple","banana","cherry"]
# thisset.update(thislist)
# print(thisset)

# thisset = {"apple","banana","cherry"}
# thisset.remove("banana")
# print(thisset)

# thisset = {"apple","banana","cherry"}
# thisset.discard("banana")
# print(thisset)

#==============================================joining sets using multiole methods======================================

# set1 = {1,2,3}
# set2 = {"a","b","c"}
# set3 = set1.union(set2)
# print(set3)


# set1 = {"a","b","c"}
# set2 = {1,2,3}
# set3 = {"x","y","z"}
# x = set1.union(set2, set3)
# print(x)

# another method to join multiple stes using | ope
# rator

# set1 = {"a","b","c"}
# set2 = {1,2,3}
# set3 = {"x","y","z"}
# x = set1 | set2 |set3
# print(x)

# merge sets and tuple using union() methhod=====
# set1 = {"a","b","c"}
# tup1 = {1,2,3}
# x =set1.union(tup1)
# print(x)

# set1 ={"a","b","c"}
# set2 = {1,2,3}
# set1.update(set2)
# print(set1)

# a123y ={"a","b","c",1,2,3,4,5}
# set2 = {1,2,3,'a','b','c'}
# a123y.update(set2)
# print(a123y)

#==============intersection of sets===================
# set1 = {"apple","banana","cherry","c"}
# set2 = {"Google","Microsoft","apple","c"}
# x = set1.intersection(set2)
# print(x)

# set1 ={True,"banana",1, "c"}
# set2 ={False,0,"microsoft","apple","c"}
# set3 =set1.intersection(set2)
# print(set3)

# #=======================================symmetric difference of sets=================================== #
# set1 = {"apple","banana","cherry","c"}
# set2 = {"Google","Microsoft","apple","c"}
# x = set1.symmetric_difference(set2)
# print(x)

#======================================

# set1 = {"apple","banana","cherry","c"}
# set2 = {"Google","Microsoft","apple","c"}
# set1.symmetric_difference_update(set2)
# print(set1)

# #==========================================creating a frozen set using the frozenset() constructor =====================================

# myfeozenset = frozenset(["apple","banana","cherry"])
# print(myfeozenset)

# Name = input("enter your name:")
# print(Name) 

print("enter first number:")

x = int(input())
print("enter second number:")

y = int(input())

z=x/y
print(z)