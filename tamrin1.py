def tabeh(x):
    if x >= 0:
        return (x ** 3) ** 0.5
    else:
        return (x / 2) + 1

def zooj(num):
    if num % 2 == 0:
        return True
    else:
        return False

def ghadr(x):
    if x < 0:
        return -x
    else:
        return x

print(tabeh(4))
print(tabeh(-2))
print(zooj(10))
print(zooj(7))
print(8 % 2 == 0)
print(4 % 2 == 0)
print(ghadr(-1))
print(ghadr(-2))


