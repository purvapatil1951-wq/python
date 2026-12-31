# OPERATORS IN PYTHON 

# 1. Arithmetic Operators 
a = 10
b = 5

print (a)
print(b)
print( a + b)
print( a - b)
print( a * b)
print( a / b)
print( a // b)
print( a ** b)
print( a % b)

# 2. Comparision Operators
x=15
y=20

print(x==y)
x=x+3
print(x)
print(x>y)
print(x<y)

# 3. Logical Operators
age = 18
document ="Adhaar"

print(age>=18 and document == "pan")
print(age>=18 or document =="pan")

ans = (age>=18 or document =="pan")
print(not(ans))

# 4. Assignment Operators
a="mihir"
x=15
y=10

x=y
print(x)
print(x==y)

# 5. Identity Operators
a=10
b=10

l1=[1,2,3]
l2=[1,2,3]

x=10
y=10
z=10
print(x is y)
print(x is z)
print(y is z)

# 6. Membership Operators 
l1 = ["apple","mango","pineapple","strawberry"]

s1= "vedant"
print("v" in s1)

print("apple" in l1)
print("Mango" not in l1)

# 7. Bitwise Operators 
a=5
b=3

print(a|b)
print(a&b)