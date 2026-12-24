def grade(score):
    if score >= 75:
        return "Distinction"
    elif score >=  50:
        return "Pass"
    else:
        return "Fail"

print(grade(86))
print(grade(75))
print(grade(49))

def average(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total/len(numbers)
   
print(average([62, 85, 47, 91, 73, 55]))
    

