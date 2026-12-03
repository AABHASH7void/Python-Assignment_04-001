x = 10              # global

def show():
    x = 20          # local, separate variable
    print("Inside function (local x)  :", x)

show()
print("Outside function (global x):", x)