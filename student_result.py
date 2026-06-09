name = input("Enter Student Name: ")

sub1 = int(input("Enter Subject 1 Marks: "))
sub2 = int(input("Enter Subject 2 Marks: "))
sub3 = int(input("Enter Subject 3 Marks: "))
if sub1 > 100 or sub2 > 100 or sub3 > 100:
    print("Marks cannot be greater than 100")
    exit()
total = sub1 + sub2 + sub3
if percentage >= 75:
    distinction = "Yes"
else:
    distinction = "No"
percentage = total / 3
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
else:
    grade = "Fail"
if sub1 >= 35 and sub2 >= 35 and sub3 >= 35:
    result = "PASS"
else:
    result = "FAIL"
print("\nStudent Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage)
print("Grade:", grade)
print("Result:", result)
print("Distinction:", distinction)
