def reverse(s):
    rev = ""
    for ch in s:
        rev = ch + rev
    return rev

print("Reversed string =", reverse(input("Enter a string: ")))