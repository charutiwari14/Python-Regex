#Operators

# 1)Arithmetic operators => +,-,*,/,//(floor division),**(exponent)
# 2)Assignment operators => =,+=,-=
# 3)Comparison operators => <,>,<=,>=,==,!=
# 4)Logical operators => and, or, not

# Arithmetic Operators
a = 7
b = 4
c = a + b
print(c)

# Assignment Operators
a = 4-2 # Assign 4-2 in a
print(a)
b = 6
# b += 3 # Increment the value of b by 3 and then assign it to b
b -= 3 # Decrement the value of b by 3 and then assign it to b
print(b)

# Comparison Operators

d = 5==5

print(d)


# Logical Operators

e = True or False

# Truth table of 'or' 
print("True or False is ", True or False)
print("True or True is ", True or True)
print("False or True is ", False or True)
print("False or False is ", False or False)

# Truth table of 'and' 
print("True and False is ", True and False)
print("True and True is ", True and True)
print("False and True is ", False and True)
print("False and False is ", False and False)

#Not 
print(not(True))

# TYPECASTING

a = "31.2"
b = float(a) # a but the type should be float
t = type(b) 
print(t)

# Input function
a = int(input("Enter number 1: "))

b = int(input("Enter number 2: "))

print("Number a is: ", a)
print("Number b is: ", b) 
print("Sum is ", a + b)
print("Difference is", a-b)
print("Product is", a*b)

#Remainder is found out by %
num1=85
z=4
print(num1%4)

