from file49_1 import total, average, percentage, grade

marks = []
for i in range(1, 6):
    m = int(input("Enter marks of subject " + str(i) + ": "))
    marks.append(m)

per = percentage(marks)

print("Total      =", total(marks))
print("Average    =", average(marks))
print("Percentage =", per, "%")
print("Grade      =", grade(per))