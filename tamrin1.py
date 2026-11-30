import math as mooz

def func1(x):
    if x >= 0:
        return mooz.sqrt(x**3)
    elif x <= 0:
        return (x / 2) + 1
    else:
        return 0

func1(145)

def zoj_fard(x):
    if x % 2 == 0:
        return "zoj"
    else:
        return "fard"

zoj_fard(4)

def func2(x):
    if x < 0:
        return x * -1
    else:
        return x

func2(-20)




