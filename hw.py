#This code will get input from the user to create two sets and use the four set operations

#Get input from user for first set
num1 = int(input("Please enter a number between 1 and 50 : "))
num2 = int(input("Please enter a number between 51 and 100 : "))
num3 = int(input("Please enter a number between 1 and 50 : "))
num4 = int(input("Please enter a number between 51 and 100 : "))

#Create first set
a = set([])

a.add(num1)
a.add(num2)
a.add(num3)
a.add(num4)

#Get input from user for first set
num5 = int(input("Please enter a number between 51 and 100 : "))
num6 = int(input("Please enter a number between 1 and 50 : "))
num7 = int(input("Please enter a number between 51 and 100 : "))
num8 = int(input("Please enter a number between 1 and 50 : "))

#Create first set
b = set([])

b.add(num5)
b.add(num6)
b.add(num7)
b.add(num8)

#Print sets
print("Set a : ", a)
print("Set b : ", b)

#Union
print("\n")
print("Union of sets a and b")

print(a | b)

#Intersection
print("\n")
print("Intersection of sets a and b")

print(a & b)

#Difference Part 1
print("\n")
print("Difference of sets a and b")

print(a - b)

#Difference Part 2
print("\n")
print("Difference of sets b and a")

print(b - a)

#Symmetrical Difference
print("\n")
print("Symmetric Difference of sets a and b")
print(a^b)