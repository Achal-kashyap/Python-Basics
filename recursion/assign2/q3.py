def count(n):
    if n == 0:
        return

    count(n + 1)

# The function does not reach its base case because n + 1 increases the value of n with every recursive call instead of decreasing it.
# When count(2) is called, the values become 2, 3, 4, 5... and never reach 0. Therefore, the recursion continues infinitely.


# incorrect line is count(n + 1)
# corected code
def count(n):
    if n == 0:
        return

    count(n - 1)
