# Q1. Number Pair Generator
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# Q2. Multiplication Pair
n = int(input())

for i in range(1, n + 1):
    for j in range(1, n + 1):
        print(i, "x", j, "=", i * j)


# Q3. Repeated Character Grid
ch = input()
rows = int(input())
cols = int(input())

for i in range(rows):
    for j in range(cols):
        print(ch, end="")
    print()


# Q4. Coordinate Grid
rows = int(input())
cols = int(input())

for i in range(rows):
    for j in range(cols):
        print(f"({i},{j})", end=" ")
    print()


# Q5. Row Number Pattern
n = int(input())

for i in range(1, n + 1):
    for j in range(n):
        print(i, end="")
    print()


# Q6. Column Number Pattern
n = int(input())

for i in range(n):
    for j in range(1, n + 1):
        print(j, end="")
    print()


# Q7. Increasing Number Grid
n = int(input())

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()


# Q8. Decreasing Number Grid
n = int(input())

for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")
    print()


# Q9. Star Rectangle
rows = int(input())
cols = int(input())

for i in range(rows):
    for j in range(cols):
        print("*", end="")
    print()


# Q10. Alternating 0 and 1
n = int(input())

for i in range(n):
    for j in range(n):
        if j % 2 == 0:
            print(0, end="")
        else:
            print(1, end="")
    print()


# Q11. Even Number Grid
rows = int(input())
cols = int(input())

for i in range(rows):
    for j in range(1, cols + 1):
        if j % 2 == 0:
            print(j, end=" ")
    print()


# Q12. Odd Number Grid
n = int(input())

for i in range(n):
    for j in range(1, n + 1):
        if j % 2 != 0:
            print(j, end=" ")
    print()


# Q13. Even-Odd Classification
for i in range(1, 5):
    for j in range(1, 5):
        if (i + j) % 2 == 0:
            print("E", end=" ")
        else:
            print("O", end=" ")
    print()


# Q14. Equal Coordinate Detector
n = int(input())

for i in range(1, n + 1):
    for j in range(1, n + 1):
        if i == j:
            print("Same", end=" ")
        else:
            print("Different", end=" ")
    print()


# Q15. Diagonal Values
n = int(input())

for i in range(n):
    for j in range(n):
        if i == j:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()


# Q16. Number Divisibility Grid
for i in range(1, 6):
    for j in range(1, 6):
        if i % j == 0:
            print("X", end=" ")
        else:
            print("-", end=" ")
    print()


# Q17. Multiples Detector
n = int(input())
for i in range(1, n + 1):
    for j in range(1, n + 1):
        if j % i == 0:
            print(j, end=" ")
    print()