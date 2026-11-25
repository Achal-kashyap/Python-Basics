def answer(n):
    if n == 0:
        return 0

    n + answer(n - 1)

print(answer(3))

# it gives type error because return keyword is missing and python calculates it as 2+none that gives type error