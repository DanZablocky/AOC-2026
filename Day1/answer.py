# 3 most common numbers in the input file, multiplied together
from collections import Counter

with open("sample_input.txt", "r", encoding="utf-8") as file:
    lines = file.read().splitlines()

counts = Counter(lines)
one = int(counts.most_common()[0][0])
two = int(counts.most_common()[1][0])
three = int(counts.most_common()[2][0])

most_common = one * two * three

# 3 least common numbers in the input file, multiplied together

one = int(counts.most_common()[-1][0])
two = int(counts.most_common()[-2][0])
three = int(counts.most_common()[-3][0])

least_common = one * two * three

print(f"Most common: {most_common}")
print(f"Least common: {least_common}")