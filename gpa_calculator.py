print ("=== GPA CALCULATOR ===")

num_subjects = int(input("how many subjects do you have: "))
total_grades = 0
for i in range(num_subjects) :
    grade=float(input ("enter grades: "))
    total_grades = total_grades + grade
average = total_grades/ num_subjects 
print (f"your average is{average}")