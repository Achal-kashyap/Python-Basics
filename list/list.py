
# Q1. First and Last Elements

numbers = [10, 20, 30, 40, 50]
print(numbers[0])
print(numbers[-1])


# Q2. Update Second Name

names = ["Aman", "Rahul", "Rohit", "Karan", "Ankit"]
names[1] = "Vikas"
print(names)


# Q3. Traverse List Using For Loop

numbers = [10, 20, 30, 40, 50]
for i in numbers:
    print(i)


# Q4. append(), insert(), extend()

numbers = [10, 20, 30]

numbers.append(40)
numbers.insert(1, 15)
print("Insert:", numbers)
numbers.extend([50, 60])
print("Extend:", numbers)


# Q5. remove() and pop()

numbers = [10, 20, 30, 40, 50]

numbers.remove(30)
numbers.pop(1)
print("Pop:", numbers)


# Q6. Check Value Using in

numbers = [10, 20, 30, 40, 50]
if 30 in numbers:
    print("Value exists")
else:
    print("Value does not exist")


# Q7. Find Length of List

numbers = [10, 20, 30, 40, 50, 60]
print(len(numbers))


# Q8. First Five Elements Using Slicing

numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print(numbers[0:5])


# Q9. Every Second Element

numbers = [10, 20, 30, 40, 50, 60, 70, 80]
print(numbers[::2])


# Q10. Reverse List Without Changing Original

numbers = [10, 20, 30, 40, 50]

reverse = numbers[::-1]

print("Original:", numbers)
print("Reverse:", reverse)


# Q11. Nested List - Middle Element

matrix = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]
print(matrix[1][1])
