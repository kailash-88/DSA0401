import numpy as np

student_scores = np.array([
    [85, 90, 78, 88],
    [92, 85, 80, 75],
    [78, 88, 92, 80],
    [90, 95, 85, 89]
])

avg = np.mean(student_scores, axis=0)

subjects = ["Math", "Science", "English", "History"]

for i in range(4):
    print(subjects[i], "Average:", avg[i])

print("Highest Average Subject:", subjects[np.argmax(avg)])
