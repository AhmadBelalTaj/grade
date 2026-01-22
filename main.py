print("Enter marks Obtained in 5 subjects: ")

maths = int(input())
computer = int(input())
hindi = int(input())
english = int(input())
scince = int(input())

total = maths + computer + hindi + english + scince
avg = total / 5 

if avg >= 91 and avg <= 100:
    print("Your grade is A1")
if avg >= 81 and avg <= 91:
    print("Your grade is A2")
if avg >= 71 and avg <= 81:
    print("Your grade is B1")
if avg >= 61 and avg <= 71:
    print("Your grade is B2")
if avg >= 51 and avg <= 61:
    print("Your grade is C1")
if avg >= 41 and avg <= 51:
    print("Your grade is C2")
if avg >= 33 and avg <= 41:
    print("Your grade is D1")
if avg >= 21 and avg <= 31:
    print("Your grade is D2")
if avg >= 0 and avg <= 21:
    print("Your grade is E1")
else : 
    print("invalid input")