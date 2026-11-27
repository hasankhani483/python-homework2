def t(x):
    if x >= 0:
        return (x ** 3) ** 0.5
    else:
        return (x / 2) + 1

print(t(4))
print(t(-2))


def z(num):
    if num % 2 == 0:
        return True
    else:
        return False

print(z(10))
print(z(7))


print(8 % 2 == 0)
print(4 % 2 == 0)


def g(x):
    if x < 0:
        return -x
    else:
        return x

print(g(-1))
print(g(-2))


