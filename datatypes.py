#BASIS DATATYPES
# string
name =" purva"
print(name)
print(type(name))
# Int
num1 = 15
print(num1)
print(type(num1))
# float
num2=9.5
print(num2)
print(type(num2))
# boolean
bool1 = True
print(bool1)
print(type(bool1))
#tuple
t1 = (1,2,3,9.5,"hi")
print(t1)
print(type(t1))
#complex
comp1 = 1+2j
print(comp1)
print(type(comp1))
#list
list1 = [1,3.3, False,[2,4,3,5],"apple"]
print(list1)
print(type(list1))
#dictionaries
dict1 = {"name":"mihir","age": 24, "course":"dads", "inactive": True}
print(dict1)
print(type(dict1))
#sets
set1 ={2,3,5,7}
print(set1)
print(type(set1))

#INDEXING OVER DATATYPES
#string
str1="python"
print((str1))
print((str1)[0])
print((str1)[1])
print((str1)[2])
print((str1)[3])
print((str1)[4])
print((str1)[5])
#list
list1=[2,6,8,9]
print(list1[3])
#nested list
list2=["aman",True,17,[1,2,3],10]
print(list2[3])
print(list2[3][1])
#nested dictionaries
dict1= {
    "name":"mihir",
    "age":24,
    "qualification" :"BTech",
    "married": False,
    "fruits":["mango","pineapple"],
    "activities":{
        "location":"panvel",
        "hobbies":["roaming","doom scrolling","talkative"]
    }
    
}
print(dict1)
print(dict1["name"])
print(dict1["fruits"])
print(dict1["activities"]["location"])
print(dict1["activities"]["hobbies"][1])










