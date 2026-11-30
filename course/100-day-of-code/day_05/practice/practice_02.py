student_score = [150, 142, 171, 132, 178, 199, 140, 156, 200, 201]
print(len(student_score))

# sum all the score in the list using sum function
total_exam_score = sum(student_score)
print(total_exam_score)

# sum all the score in the list using the loop
sum = 0
for score in student_score:
    sum += score
print(sum)

# find the maximum score using max function
max_score = max(student_score)
print(max_score)

# find the maximum score using list, for loop and condition
max_score = 0
for score in student_score:
    if score > max_score:
        max_score = score
print(max_score)