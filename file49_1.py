def total(marks):
    return sum(marks)

def average(marks):
    return sum(marks) / len(marks)

def percentage(marks, max_marks_per_subject=100):
    return (sum(marks) / (len(marks) * max_marks_per_subject)) * 100

def grade(percent):
    if percent >= 90:
        return "A+"
    elif percent >= 80:
        return "A"
    elif percent >= 70:
        return "B"
    elif percent >= 60:
        return "C"
    elif percent >= 50:
        return "D"
    else:
        return "F"