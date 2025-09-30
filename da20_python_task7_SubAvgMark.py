# 1) avg mark of each subject for all student 

from arc_data import studentData


def avgMarksSub(subject):
    subjectTotalMark = 0
    totalSudent = 9
    
    for m in subject:
        subjectTotalMark += m

    avgSubjectMark = (subjectTotalMark / totalSudent)
    return avgSubjectMark



if __name__ == '__main__':
 
    sub1 = []
    sub2 = []
    sub3 = []
    sub4 = []

    for stud in studentData:

        subMark = stud['marks']
        
        
        if subMark:
            firstSubMark = subMark[0]
            sub1.append(firstSubMark)

        if subMark:
            secondSubMark = subMark[1]
            sub2.append(secondSubMark)

        if subMark:
            thirdSubMark = subMark[2]
            sub3.append(thirdSubMark)

        if subMark:
            fourthSubMark = subMark[3]
            sub4.append(fourthSubMark)

    print('--'*25)
    avgSubMarks= avgMarksSub(sub1)
    print(f'Average mark for subject 1 is  {avgSubMarks}')
   
    print('--'*25)

    avgSubMarks= avgMarksSub(sub2)
    print(f'Average mark for subject 2 is  {avgSubMarks}')
    
    print('--'*25)

    avgSubMarks= avgMarksSub(sub3)
    print(f'Average mark for subject 3 is  {avgSubMarks}')

    print('--'*25)

    avgSubMarks= avgMarksSub(sub4)
    print(f'Average mark for subject 4 is  {avgSubMarks}')
    
    print('--'*25)

    # print(sub1)
    # print(sub2)
    # print(sub3)
    # print(sub4)

            

# --------------------------------------------------
# Average mark for subject 1 is  85.77777777777777
# --------------------------------------------------
# Average mark for subject 2 is  86.88888888888889
# --------------------------------------------------
# Average mark for subject 3 is  85.44444444444444
# --------------------------------------------------
# Average mark for subject 4 is  87.77777777777777
# --------------------------------------------------




