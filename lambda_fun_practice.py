""" Level 1 - Basic
1. Create a lambda function to calculate squares.
2. Calculate the cube of a number.
3. Add two numbers.
4. Find the largest of two numbers.

Level 2 - Intermediate
5. Check even or odd.
6. Calculate employee bonuses.
7. Calculate discounts on product prices.
8. Convert temperatures.

Level 3 - Real-world applications
9. Use lambda with map().
10. Use lambda with filter().
11. Sort employee records using lambda.
12. Sort products based on prices.

Level 4  - Challenges
13. Debug incorrect lambda expressions.
14. Predict outputs.
15. Solve interview coding questions. 

squares=lambda x :x**2
print(squares(9))

cubes=lambda y:y**3
print(cubes(3))

sumofnum=lambda x,y:x+y
print(sumofnum(10,30))

evenorodd=lambda a:"even" if a%2==0 else "odd"
print(evenorodd(33))

bonus=lambda salary,percentage :(salary*percentage)/100
print(bonus(4000,10))

discount=lambda price , percentage: (price*percentage)/100
print(discount(400,5))

choice = int(input("Enter your choice (1-6): "))
temp = float(input("Enter temperature: "))
convert = lambda temp, choice: (
    (temp * 9/5) + 32 if choice == 1 else
    (temp - 32) * 5/9 if choice == 2 else
    temp + 273.15 if choice == 3 else
    temp - 273.15 if choice == 4 else
    (temp - 32) * 5/9 + 273.15 if choice == 5 else
    (temp - 273.15) * 9/5 + 32 if choice == 6 else
    "Invalid choice"
)
result = convert(temp, choice)
print("Converted Temperature:", result) 

numbers=[1,2,3,4,5]
k=list(map(lambda a : a**2,numbers))
print(k)

numbers=[3,9,5,7]
l=list(filter(lambda x:x%2==0,numbers))
print(l)

#using reduce : the reduce function reduce the values by applying some condition 
from functools import reduce

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda a, b: a + b, numbers)

print(result) 

employees = [
    {"id": 101, "name": "Ravi", "salary": 45000},
    {"id": 102, "name": "Priya", "salary": 30000},
    {"id": 103, "name": "Arun", "salary": 55000},
    {"id": 104, "name": "Sneha", "salary": 40000},
    {"id": 105, "name": "Kiran", "salary": 25000}
]
# sorted syntax 
# sorted(iterable, key=function, reverse=False)
result=sorted(employees , key=lambda employee : employee["salary"])
print(result, end=" ")


products = [
    {"name": "Laptop", "price": 55000},
    {"name": "Mouse", "price": 500},
    {"name": "Keyboard", "price": 1500},
    {"name": "Monitor", "price": 12000},
    {"name": "Headphones", "price": 2500},
    {"name": "Mobile", "price": 25000}
]
result=sorted(products, key=lambda product:product["price"],reverse=True)
print(result)

"""

# largest = lambda a, b: "a is big" if a > b else "b is big" if a < b else "Both are equal"
# lambda arguments: result1 if condition1 else result2 if condition2 else result
largest = lambda a, b: "a is big" if a > b else "b is big" if a < b else "Both are equal" 

print(largest(90, 100))
print(largest(100, 90))
print(largest(100, 100))





