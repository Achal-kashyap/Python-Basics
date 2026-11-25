# The function below never changes n. Rewrite it so it counts down to 0 and stops.

def stop_at_zero(n):
    if n == 0:
        return 0

    stop_at_zero(n)

print(stop_at_zero(4))

# corrected
def stop_at_zero(n):
    if n == 0:
        return

    print(n)
    stop_at_zero(n - 1)

stop_at_zero(3)