stu1 = int(input("Student 1: "))
stu2 = int(input("Student 2: "))
stu3 = int(input("Student 3: "))
def calculate_average(stu1, stu2,  stu3):

    avg = (stu1 + stu2 + stu3) / 3

    pass_stu1 =  " stu_1 is pass" if stu1 >= 10 \
        else "stu_1 is fail"
    pass_stu2 =  "stu_2 is pass" if stu2 >= 10 \
        else "stu_2 is fail"
    pass_stu3 = "stu_3 is pass" if stu3 >= 10 \
        else "stu_3 is fail"
    return avg , pass_stu1, pass_stu2, pass_stu3




result = calculate_average(stu1, stu2, stu3)
print(result)
