million = list(range(1,1_000_001))
max_num = max(million)
min_num = min(million)

print(f"Min number: {min_num}")
print(f"Max number: {max_num}")

sum_million = 0

for number in million:
    sum_million += number

print(f"The sum of million is: {sum_million}")