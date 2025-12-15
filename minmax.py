numGrades=int(input('how many grades do you have?'))
grades=[]
bucket=0
lowGrade=100
highGrade=0
for i in range(0,numGrades,1):
    grade=float(input('Please Enter your Grade: '))
    grades.append(grade)
print('your Grades are: ')
for i in range(0,numGrades,1):
    print(grades[i])
for i in range(0,numGrades,1):
    if grades[i]<lowGrade:
        lowGrade=grades[i]
print('your low grade is:', lowGrade)

for i in range(0,numGrades,1):
    if grades[i]>highGrade:
        highGrade=grades[i]
print('your high grade is:', highGrade)

for i in range(0,numGrades-1,1):
    for j in range(0,numGrades-1,1):
        if grades[j]>grades[j+1]:
            swap=grades[j]
            grades[j]=grades[j+1]
            grades[j+1]=swap
print('your sorted grade is:', grades)

for i in range(0,numGrades-1,1):
    for j in range(0,numGrades-1,1):
        if grades[j]<grades[j+1]:
            swap=grades[j]
            grades[j]=grades[j+1]
            grades[j+1]=swap
print('your sorted grade is:', grades)