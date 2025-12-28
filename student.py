import sys

if len(sys.argv) == 7:
    script_name = sys.argv[0]
    name = sys.argv[1]
    department = sys.argv[2]
    semester = sys.argv[3]
    m1 = int(sys.argv[4])
    m2 = int(sys.argv[5])
    m3 = int(sys.argv[6])
    print("User provided input")
else:
    script_name = sys.argv[0]
    name = "Misbah"
    department = "CSE"
    semester = "3"
    m1 = 85
    m2 = 78
    m3 = 90
    print("Default input used")

# Calculate average
average = (m1 + m2 + m3) / 3

# Grade calculation
if average >= 90:
    grade = "S"
elif average >= 80:
    grade = "A"
elif average >= 65:
    grade = "B"
elif average >= 50:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "F"

# Output
print("\nScript Name:", script_name)
print("Student Name:", name)
print("Department:", department)
print("Semester:", semester)
print("Marks:", m1, m2, m3)
print("Average:", average)
print("Grade:", grade)
