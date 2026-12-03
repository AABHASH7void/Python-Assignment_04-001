count = 5

def change():
    global count
    count = count + 10
    print("Inside function, count =", count)

print("Before call, count =", count)
change()
print("After call,  count =", count)