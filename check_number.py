num = int(input("input a number : "))
def check_number(num):


    if num % 2 == 0:
        return "even"
    else:
        return "odd"

result = check_number(num)
print(result)