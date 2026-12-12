def count_vowels():
    count = 0
    input_str = input("input your str : ")
    for i in input_str:
        if i in "a""e""i""o""u""A""E""I""O""U":
            count += 1
    print(count)


count_vowels()


