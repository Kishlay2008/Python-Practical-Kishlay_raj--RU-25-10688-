# Name : Kishlay Raj, ERP : RU-25-10688, UNIT : 5, Q : 5.2

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Create student data
data = {
    'Name': [f'Student{i}' for i in range(1, 26)],
    'Python': [85, 78, 92, 45, 67, 88, 56, 90, 72, 65,
               95, 48, 81, 76, 59, 84, 91, 63, 70, 55,
               89, 74, 68, 96, 50],

    'Java': [90, 75, 88, 50, 70, 82, 60, 95, 78, 68,
             92, 55, 85, 80, 62, 87, 94, 66, 73, 58,
             91, 77, 71, 98, 53],

    'SQL': [80, 82, 95, 40, 65, 90, 58, 85, 75, 70,
            88, 45, 79, 83, 61, 86, 93, 60, 76, 52,
            87, 72, 69, 94, 48],

    'Maths': [75, 80, 90, 35, 72, 85, 55, 88, 68, 62,
              96, 42, 82, 78, 57, 89, 92, 65, 74, 50,
              90, 76, 70, 97, 46],

    'DBMS': [88, 77, 91, 48, 69, 84, 62, 92, 74, 66,
             94, 50, 86, 79, 60, 90, 95, 68, 72, 56,
             93, 75, 67, 99, 54]
}

df = pd.DataFrame(data)

# 2. Calculate total, percentage and grade
subjects = ['Python', 'Java', 'SQL', 'Maths', 'DBMS']

df['Total'] = df[subjects].sum(axis=1)
df['Percentage'] = df['Total'] / 5

def calculate_grade(per):
    if per >= 90:
        return 'A'
    elif per >= 75:
        return 'B'
    elif per >= 60:
        return 'C'
    elif per >= 40:
        return 'D'
    else:
        return 'F'

df['Grade'] = df['Percentage'].apply(calculate_grade)

# 3. Subject averages
averages = df[subjects].mean()

print("\nStudent Data:")
print(df)

print("\nSubject Averages:")
print(averages)

# 4. Bar Chart
plt.figure(figsize=(9, 5))

bars = plt.bar(
    averages.index,
    averages.values,
    color=['skyblue', 'orange', 'green', 'purple', 'pink'],
    label='Average Marks'
)

plt.bar_label(bars, fmt='%.2f')
plt.title('Average Marks per Subject')
plt.xlabel('Subjects')
plt.ylabel('Average Marks')
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('subject_average.png', dpi=300)
plt.show()

# 5. Pie Chart - Grade Distribution
grade_counts = df['Grade'].value_counts()

plt.figure(figsize=(7, 7))

explode = [0.1] + [0] * (len(grade_counts) - 1)

plt.pie(
    grade_counts.values,
    labels=grade_counts.index,
    autopct='%1.1f%%',
    explode=explode,
    startangle=90,
    shadow=True
)

plt.title('Student Grade Distribution')
plt.legend(grade_counts.index, title='Grades')
plt.savefig('grade_distribution.png', dpi=300)
plt.show()

# 6. Histogram - Overall Percentage
plt.figure(figsize=(9, 5))

plt.hist(
    df['Percentage'],
    bins=8,
    color='lightgreen',
    edgecolor='black',
    label='Students'
)

plt.title('Distribution of Overall Percentages')
plt.xlabel('Percentage')
plt.ylabel('Number of Students')
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('percentage_histogram.png', dpi=300)
plt.show()

# 7. Save final DataFrame
df.to_csv('student_result.csv', index=False)

print("\nAll charts and CSV file saved successfully!")
