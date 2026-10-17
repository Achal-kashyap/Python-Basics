
for i in range(1, 8):
    if i == 5:
        break
    print(i)
print("Finished")
# Output:
# 1
# 2
# 3
# 4
# Finished


# Q2. Stop at the First Vowel
word = "skyline"
for ch in word:
    if ch in "aeiou":
        break
    print(ch)
# Output:
# s
# k
# y
# l


# Q3. break in a while Loop
n = 2
while n <= 10:
    print(n)
    if n == 6:
        break
    n += 2
# Output:
# 2
# 4
# 6


# Q7. break Only Exits the Inner Loop
for row in range(1, 4):
    for col in range(1, 5):
        if col == 3:
            break
        print(row, col)
# Output:
# 1 1
# 1 2
# 2 1
# 2 2
# 3 1
# 3 2
# (Explanation: Outer loop continue rehta hai kyunki break sirf apne nearest inner loop ko hi exit karta hai.)


# Q9. Skip Number 4
for i in range(1, 7):
    if i == 4:
        continue
    print(i)
# Output:
# 1
# 2
# 3
# 5
# 6


# Q10. Skip Vowels
for ch in "education":
    if ch in "aeiou":
        continue
    print(ch, end="")
# Output:
# dctn


# Q11. continue in a while Loop
n = 0
while n < 5:
    n += 1
    if n == 3:
        continue
    print(n)
# Output:
# 1
# 2
# 4
# 5


# Q15. continue Does Not Skip the Whole Loop
for i in range(1, 5):
    if i == 2:
        continue
    print("A", i)
    print("B", i)
# Output:
# A 1
# B 1
# A 3
# B 3
# A 4
# B 4
# (Explanation: Jab i == 2 hota hai, toh sirf us iteration ke baaki statements (print statements) skip hote hain, poora loop nahi.)


# Q18. Normal Completion
for i in range(1, 4):
    print(i)
else:
    print("Done")
# Output:
# 1
# 2
# 3
# Done


# Q19. Completion After continue
for i in range(1, 5):
    if i == 2:
        continue
    print(i)
else:
    print("Completed")
# Output:
# 1
# 3
# 4
# Completed


# Q20. Completion After break
for i in range(1, 5):
    if i == 3:
        break
    print(i)
else:
    print("Completed")
print("Outside loop")
# Output:
# 1
# 2
# Outside loop


# Q21. Empty Iterable
for item in []:
    print("Inside")
else:
    print("Else block")
# Output:
# Else block


# Q25. Trace the else
values = [2, 4, 6, 8]
for value in values:
    if value % 2 != 0:
        print("Odd found")
        break
else:
    print("All are even")
# Output:
# All are even


# Q28. pass Inside a Loop
for i in range(1, 4):
    if i == 2:
        pass
    print(i)
# Output:
# 1
# 2
# 3


# Q29. Empty if Block
x = 10
if x > 5:
    pass
print("Finished")
# Output:
# Finished


# Q30. pass in a Loop Body
for letter in "cat":
    pass
print("Loop ended")
# Output:
# Loop ended


# Q33. Compare pass and continue
# Program A:
for i in range(1, 5):
    if i == 3:
        pass
    print(i)
# Output A:
# 1
# 2
# 3
# 4

# Program B:
for i in range(1, 5):
    if i == 3:
        continue
    print(i)
# Output B:
# 1
# 2
# 4
# (Difference: pass koi action nahi leta aur print(i) execute hota hai, jabki continue value 3 ke liye print ko skip kar deta hai.)


# Q35. Output Prediction
for i in range(1, 6):
    if i == 2:
        continue
    if i == 4:
        break
    print(i)
else:
    print("Finished")
# Output:
# 1
# 3
# (Explanation: else block run nahi hoga kyunki loop break statement ki wajah se prematurely terminate hua hai.)


# Q38. Understand Nested Loops
for row in range(1, 4):
    for col in range(1, 4):
        if col == 2:
            continue
        if row == 3:
            break
        print(row, col)
    else:
        print("Inner loop completed")
# Output:
# 1 1
# 1 3
# Inner loop completed
# 2 1
# 2 3
# Inner loop completed
