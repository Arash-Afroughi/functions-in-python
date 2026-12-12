def calculate_price():
    item  = int(input("input item price  : "))
    off   = int(input("input off : "))
    print(int(item-(item*(off*0.01))))


calculate_price()