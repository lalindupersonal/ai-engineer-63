marks = [62, 85, 47, 91, 73, 55]
total = 0
for mark in marks:
    total = total + mark
print ("Total:", total)

print("Average:", total/len(marks))

highest = marks[0]
for mark in marks:
    if mark > highest:
        highest = mark
print("Highest:", highest)

