student_score = [150, 142, 171, 132, 178, 199, 140, 156]
print(len(student_score))

total_exam_score = sum(student_score)
print(total_exam_score)

sum = 0
for score in student_score:
    sum += score

print(sum)