print("===== Student Grade Calculator =====")

name = input("Enter student name: ")

sub1 = float(input("Enter marks of Subject 1: "))
sub2 = float(input("Enter marks of Subject 2: "))
sub3 = float(input("Enter marks of Subject 3: "))

average = (sub1 + sub2 + sub3) / 3

if average >= 90:
    grade = "A+"

elif average >= 75:
    grade = "A"

elif average >= 60:
    grade = "B"

elif average >= 40:
    grade = "C"

else:
    grade = "Fail"

print("\n RESULT ")
print("Student Name:", name)
print("Average Marks:", average)
print("Grade:", grade)
