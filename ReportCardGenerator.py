# Input Student's Information
a = input("Enter name of student: ")
b = input("Enter name of student's father name: ")
c = input("Enter name of student's mother name: ")
d = input("Enter student's Roll Number: ")
f = input("Enter school code: ")
g = input("Enter School name: ")

num = int(input(f"Enter the number of subjects: "))
subjects = []
studentmarks = []
practicalmarks = []
totalmarks = []
appreciation = []  

for j in range(num):
    subject = input(f"Enter the name of subject {j + 1}: ")
    mark = float(input(f"Enter the marks for {subject}: "))
    practicalmark = float(input(f"Enter the practical marks for {subject}: "))
    
    # Check for grace marks
    if mark <= 31:
        mark += 2 
        print("Grace Marks added")
    
    # Calculate total marks for the subject
    total = mark + practicalmark
    
    # Check for 100 marks for appreciation certificate
    if total == 100:
        appreciation.append(f"Congratulations! You have achieved 100 marks in {subject}.")

    subjects.append(subject)
    studentmarks.append(mark)
    practicalmarks.append(practicalmark)
    totalmarks.append(total)

# Total and percentage
total = sum(totalmarks)
percentage = total / num  

# Assign grade
grade = ""
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B+"
elif percentage >= 60:
    grade = "B"
elif percentage >= 50:
    grade = "C"
else:
    grade = "Fail"

# Print the marksheet
print("                     CENTRAL BOARD OF SECONDARY EDUCATION              ")
print("                                CLASS 12 MARKSHEET            ")
print("                  SENIOR SCHOOL CERTIFICATE EXAMINATION ,2025       ")
print("                                                                ")
print("Student Name:", a)
print("Father Name:", b)
print("Mother Name:", c)
print("Student's Roll Number:", d)
print("School Code:", f)
print("School Name :", g)
print("                                                                    ")
print("Subject Name    Theory marks     Practical     Total Marks  ")

for i in range(num):
    print(f"{subjects[i]:<15} {studentmarks[i]:<15} {practicalmarks[i]:<15} {totalmarks[i]:<15}")

print("                                                                    ")
print("                                                                    ")

print(f"The student has achieved {total} out of {num * 100}")
print(f"Percentage is : {percentage}%")
print(f"Grade: {grade}")

# Print appreciation messages
if appreciation:
    print("\nAppreciation Certificates:")
    for message in appreciation:
        print(message)

print("                                                                         ")
print("--------------------------------------------------------------")