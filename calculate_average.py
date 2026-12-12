def calculate_average():
    stu1 = int(input("Student 1: "))
    stu2 = int(input("Student 2: "))
    stu3 = int(input("Student 3: "))
    avg = (stu1 + stu2 + stu3) / 3
    print(f"avg is {avg}")

    if stu1 >= 10:
        print("stu1 is pass")
    if stu2 >= 10:
        print("stu2 is pass")
    if stu3 >= 10:
        print("stu3 is pass")




calculate_average()
