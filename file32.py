def total(*args):
    s = 0
    for n in args:
        
        s += n
    return s

print("Sum of 3 numbers :", total(10, 20, 30))
print("Sum of 5 numbers :", total(1, 2, 3, 4, 5))