# Find the second maximum in an array of integers assume all elements are unique and no element is repeated again. 
num=[9,45,67,88,90]
max_val=num[0]
smax=0
for i in range(1,len(num),+1):
    if max_val<num[i]:
        max_val=num[i]
for i in range(1,len(num),+1):
    if smax<num[i] and max_val!=num[i]:
        smax=num[i]
print(smax)

# Given two arrays, emp_names and salary, where emp_names[i] represents the name of an employee and salary[i] represents their corresponding salary, find and print the name of the employee who earns the maximum salary.

# You can assume that both arrays have the same length.

# Sample Input 1:
# emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
# salary = [25000, 45000, 30000, 50000]
# Sample Output 1:
# Sneha
# Explanation: Sneha earns the maximum salary of 50,000.

# ample Input 2:
# emp_names = ["Kiran", "Meena", "John", "Divya", "Sam"]
# salary = [60000, 85000, 75000, 90000, 50000]

# Sample Output 2:
# Divya
# Explanation: Divya earns the maximum salary of 90,000, which is the highest among all employees.


emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
salary = [25000, 45000, 30000, 50000]

max_index = 0

for i in range(1, len(salary)):
    if salary[i] > salary[max_index]:
        max_index = i

print(emp_names[max_index])

# Given an array containing the marks of students, print all the marks greater than or equal to 40.

# Input: [25, 65, 80, 35, 90, 40]

# Output: [65, 80, 90, 40]

marks = [25, 65, 80, 35, 90, 40]
passing_marks = []

for mark in marks:
    if mark >= 40:
        passing_marks.append(mark)

print(passing_marks)




