def times(a, b: int):
    if b == 0:
        return 0
    return a + times(a, b - 1)


def digit_sum(n):
    if n == 0:
        return 0
    return (n % 10) + digit_sum(n // 10)


def remainder(a,b):
    return 

print(times(6, 7))

print(digit_sum(2222))
