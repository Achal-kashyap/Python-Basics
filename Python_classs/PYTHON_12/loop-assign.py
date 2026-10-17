
print("1. Print a 3x3 Star Grid")
for i in range(3):
    for j in range(3):
        print("*", end=" ")
    print()
print()

# 2.
print("2. Print Numbers in Rows")
for i in range(3):
    for j in range(1, 4):
        print(j, end=" ")
    print()
print()

# 3. Print Row Numbers
print("3. Print Row Numbers")
for i in range(1, 4):
    for j in range(3):
        print(i, end=" ")
    print()
print()

# 4. Increasing Star Pattern
print("4. Increasing Star Pattern")
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()
print()

# 5. Decreasing Star Pattern
print("5. Decreasing Star Pattern")
for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()
print()

# 6. Increasing Number Pattern
print("6. Increasing Number Pattern")
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
print()

# 7. Repeated Number Pattern
print("7. Repeated Number Pattern")
for i in range(1, 6):
    for j in range(i):
        print(i, end=" ")
    print()
print()

# 8. Multiplication Tables from 1 to 5
print("8. Multiplication Tables from 1 to 5")
for i in range(1, 6):
    print(f"Table of {i}")
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
    print()

# 9. Multiplication Grid
print("9. Multiplication Grid")
for i in range(1, 4):
    for j in range(1, 6):
        print(i * j, end=" ")
    print()
print()

# 10. Print Squares in Rows
print("10. Print Squares in Rows")
for i in range(5):
    for j in range(1, 6):
        print(j * j, end=" ")
    print()
print()

# 11. Alphabet Pattern
print("11. Alphabet Pattern")
for i in range(1, 6):
    for j in range(i):
        print(chr(65 + j), end=" ")
    print()
print()

# 12. Repeated Alphabet Pattern
print("12. Repeated Alphabet Pattern")
for i in range(5):
    letter = chr(65 + i)
    for j in range(i + 1):
        print(letter, end=" ")
    print()
print()

# 13. Odd Number Pattern
print("13. Odd Number Pattern")
for i in range(1, 6):
    for j in range(i):
        print(2 * j + 1, end=" ")
    print()
print()

# 14. Even Number Pattern
print("14. Even Number Pattern")
for i in range(1, 6):
    for j in range(1, i + 1):
        print(2 * j, end=" ")
    print()
print()

# 15. 5x5 Star Square
print("15. 5x5 Star Square")
for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()
print()

# 16. 5x5 Number Square
print("16. 5x5 Number Square")
for i in range(5):
    for j in range(1, 6):
        print(j, end=" ")
    print()
print()

# 17. Row-wise Numbers
print("17. Row-wise Numbers")
num = 1
for i in range(3):
    for j in range(3):
        print(num, end=" ")
        num += 1
    print()
print()

# 18. Print 1 to 20 in 4 Rows
print("18. Print 1 to 20 in 4 Rows")
num = 1
for i in range(4):
    for j in range(5):
        print(num, end=" ")
        num += 1
    print()
print()

# 19. Print Coordinate Pairs
print("19. Print Coordinate Pairs")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"({i},{j})", end=" ")
    print()
print()

# 20. Print All Number Combinations
print("20. Print All Number Combinations")
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
print()

# 21. 10x10 Multiplication Grid
print("21. 10x10 Multiplication Grid")
for i in range(1, 11):
    for j in range(1, 11):
        print(i * j, end="\t")
    print()
print()

# 22. Repeated Number Pattern (digits concatenated)
print("22. Repeated Number Pattern")
for i in range(1, 6):
    for j in range(i):
        print(i, end="")
    print()
print()

# 23. Decreasing Number Pattern
print("23. Decreasing Number Pattern")
for i in range(5, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
print()

# 24. Reverse Number Pattern
print("24. Reverse Number Pattern")
for i in range(5, 0, -1):
    for j in range(5, 5 - i, -1):
        print(j, end="")
    print()
print()

# 25. Repeated Row Number Pattern
print("25. Repeated Row Number Pattern")
for i in range(1, 6):
    for j in range(5):
        print(i, end="")
    print()
print()