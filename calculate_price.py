item = int(input("input item price  : "))
off = int(input("input off : "))
def calculate_price(item, off):


     result = (int(item-(item*(off*0.01))))
     return result

result = calculate_price(item , off)
print(result)
