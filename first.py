"""
print("Hello world")
print("hello pushpasri")
print("i love python")
a=21
print("my age is:",a)


a=10 
b=20
print("addition=",a+b)


a,b=b,a
print(a,b)

a=100
b=10.89
c="pushpa"
print(type(a))
print(type(b))
print(type(c))
d=int(c)
print(type(d))

# creating a list
e=["mango","orange","guava","apple","banana"]
#print a list
print(e)
# print type of list
print(type(e))
#using append method
f=e.append("pomogranate")
print(e)
# using remove method
g=e.remove("mango")
print(e)
"""

a=int(input("one number:"))
b=int(input("another number:"))
add=a+b
sub=a-b
mul=a*b

print("addition:",add)
print("subtraction:",sub)
print("multiplication:",mul)

if b != 0:
   div=a/b
   print("division:",div)
else :
    print("division by zero is not possible ")