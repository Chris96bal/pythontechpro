# Using Recursion
def ackermann(m, n):
    if m == 0:
        return n + 1
    elif n == 0:
        return ackermann(m - 1, 1)
    else:
        return ackermann(m - 1, ackermann(m, n - 1))
    


# Python (loop + stack)
def ackermann_loop(m, n):
    stack = []

    while True:
        if m == 0:
            n = n + 1
            if not stack:
                return n
            m = stack.pop()

        elif n == 0:
            m = m - 1
            n = 1

        else:
            stack.append(m - 1)
            n = n - 1