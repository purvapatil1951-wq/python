# STRING METHODS

# Case Conversion 
n1="vedant"
print(n1)
print(n1.upper())
print(n1.lower())
print(n1.capitalize())

# Searching and Counting
s1="I am studying python"
print(s1)
print(s1.find("studying"))
print(s1.count("i"))
print(s1.index("python"))
print(s1.startswith("I"))
print(s1.startswith("i"))
print(s1.endswith("hon"))
print(len(s1))
s2="python"
print(s2.strip())
print(s2.lstrip())
print(s2.rstrip())
s3="I am learning python"
print(s3.replace("python","java"))
s4="red,yellow,green"
ans=s4.split(" ")
print(ans)
s5=["red","green","yellow"]
print(" ".join(s5))


