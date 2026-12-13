input_str = input("input your str : ")
def count_vowels(input_str):

    count = 0
    for i in input_str:
        if i.lower() in "a""e""i""o""u":
            count += 1
    return count


result = count_vowels(input_str)
print(result)


