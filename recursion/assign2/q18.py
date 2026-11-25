# Explain what may happen if a recursive function makes too many nested calls. Name the Python error that can occur.
# Give one reason a loop may be a better choice for a very large counting task.



# If a recursive function makes too many nested calls, it may exceed Python's maximum recursion depth and stop executing.
# The Python error that can occur is RecursionError: maximum recursion depth exceeded.
# A loop may be a better choice for a very large counting task because it does not create a new function call for
#  every iteration and uses less memory.