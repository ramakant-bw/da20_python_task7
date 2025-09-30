# 2) on the condtion of male or female calculate total avg mark


from arc_data import studentData


def avgMarksSub(subject,totalCount):
    subjectTotalMark = 0
    totalSudent = totalCount
    
    for m in subject:
        subjectTotalMark += m

    avgSubjectMark = (subjectTotalMark / totalSudent)
    return avgSubjectMark



if __name__ == '__main__':
 
    m_sub1 = []
    m_sub2 = []
    m_sub3 = []
    m_sub4 = []

    f_sub1 = []
    f_sub2 = []
    f_sub3 = []
    f_sub4 = []

    totalMaleStud = 0

    totalFemaleStud = 0



    for stud in studentData:
        if stud['isMale']:
            subMark = stud['marks']
            
            if subMark:
                firstSubMark = subMark[0]
                m_sub1.append(firstSubMark)

            if subMark:
                secondSubMark = subMark[1]
                m_sub2.append(secondSubMark)

            if subMark:
                thirdSubMark = subMark[2]
                m_sub3.append(thirdSubMark)

            if subMark:
                fourthSubMark = subMark[3]
                m_sub4.append(fourthSubMark)

            totalMaleStud += 1

        if stud['isMale'] == False:
            subMark = stud['marks']
            
            if subMark:
                firstSubMark = subMark[0]
                f_sub1.append(firstSubMark)

            if subMark:
                secondSubMark = subMark[1]
                f_sub2.append(secondSubMark)

            if subMark:
                thirdSubMark = subMark[2]
                f_sub3.append(thirdSubMark)

            if subMark:
                fourthSubMark = subMark[3]
                f_sub4.append(fourthSubMark)

            totalFemaleStud += 1

    print('--'*25)


    # print(totalMaleStud)
    # print(totalFemaleStud)

    avgSubMarks= avgMarksSub(m_sub1, totalMaleStud)
    print(f'Average mark of male in subject 1 is  {avgSubMarks}')
   
    avgSubMarks= avgMarksSub(f_sub1, totalFemaleStud)
    print(f'Average mark of female in subject 1 is  {avgSubMarks}')

    print('--'*25)

    avgSubMarks= avgMarksSub(m_sub2, totalMaleStud)
    print(f'Average mark of male in subject 2 is  {avgSubMarks}')

    avgSubMarks= avgMarksSub(f_sub2, totalFemaleStud)
    print(f'Average mark of female in subject 2 is  {avgSubMarks}')
    
    print('--'*25)

    avgSubMarks= avgMarksSub(m_sub3, totalMaleStud)
    print(f'Average mark of male in subject 3 is  {avgSubMarks}')
    
    avgSubMarks= avgMarksSub(f_sub3, totalFemaleStud)
    print(f'Average mark of female in subject 3 is  {avgSubMarks}')
          
    print('--'*25)

    avgSubMarks= avgMarksSub(m_sub4, totalMaleStud)
    print(f'Average mark of male in subject 4 is  {avgSubMarks}')

    avgSubMarks= avgMarksSub(f_sub4, totalFemaleStud)
    print(f'Average mark of female in subject 4 is  {avgSubMarks}')
    
    print('--'*25)



            

# --------------------------------------------------
# Average mark for male in subject 1 is  90.4
# Average mark for female in subject 1 is  80.0
# --------------------------------------------------
# Average mark for male in subject 2 is  91.4
# Average mark for female in subject 2 is  81.25
# --------------------------------------------------
# Average mark for male in subject 3 is  91.8
# Average mark for female in subject 3 is  77.5
# --------------------------------------------------
# Average mark for male in subject 4 is  91.4
# Average mark for female in subject 4 is  83.25
#--------------------------------------------------





