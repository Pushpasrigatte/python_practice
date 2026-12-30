#factorial of a number
"""n=int(input("enter a number:"))
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)

#count digits in a number
n=input("enter a number:")
m=str(n)
print(len(m))

n = input("Enter a number: ")
count = 0
for i in n:
    count += 1
print("Number of digits:", count)

a=[10,20,40,30,50]
large=a[0]
for i in a:
    if i>large:
        large=i
print("large number:",large)


#vowels count        
a = input("Enter word:")
b = "aeiou"
count = 0
for i in a:
    if i in b:
        count += 1

print("Vowels count:", count)
"""
#print unique elements in the list
a=[10,20,30,30,30]
unique=[]
for i in a:
    if i not in unique:
        unique.append(i)
print(unique)

#count elements in the list
count=0
for i in a:
    count+=1
print(count)

