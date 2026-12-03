import random

print("Five random integers between 1 and 100:")
for i in range(5):
    print(random.randint(1, 100), end=" ")

print()
numbers = [random.randint(1, 100) for _ in range(5)]
print("Using a list:", numbers)