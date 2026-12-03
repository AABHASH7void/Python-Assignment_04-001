def largest(lst):
    big = lst[0]
    for x in lst:
        if x > big:
            big = x
    return big

print("Largest element =", largest([14, 56, 23, 89, 41]))