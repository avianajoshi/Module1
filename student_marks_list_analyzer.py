empty_list = []
print()

marks = [54, 93, 87, 45, 32]
print("Students marks:", marks)

sample_marks_quadruples = [34, 52, 76] * 4
print("Repeated sample marks", sample_marks_quadruples)

print("The number of marks are", len(marks))

print("First mark:", marks[0])
print("Last mark:", marks[-1])

first_3 = marks[0:3]
print("First 3 marks:", first_3)

reversed = marks[::-1]
print("Reversed marks using slicing:", reversed)

def match_marks(mark_list):
    count = 0
    matched_marks = []

    for mark in marks:
        marktext = str(mark)
        if len(marktext) > 1 and marktext[0] == marktext[-1]:
            count += 1
            matched_marks.append(mark)

    print("Marks with first and last digit the same:", match_marks)
    return count

same_digit_count = match_marks([88, 72, 99, 62, 77])
print("The number of matching marks: ", same_digit_count)

total = 0
for mark in marks:
    total += mark

avg = total / len(marks)

print("Sum of marks:", total)
print("Average marks:", avg)

marks.sort()

print("Smallest mark is:", marks[0])
print("Largest mark is:", marks[-1])

print()
print("Student Mark List Analyzer")
print("Sorted marks:", marks)
print("Total marks", total)
print("Average marks", avg)
print("Lowest mark", marks[0])
print("Highest mark", marks[-1])
