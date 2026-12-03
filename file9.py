import math

angle = float(input("Enter angle in degrees: "))
rad = math.radians(angle)

print("sin =", round(math.sin(rad), 4))
print("cos =", round(math.cos(rad), 4))
print("tan =", round(math.tan(rad), 4))