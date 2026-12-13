input_sales = (input("input sales (space for next) :  "))
def analyze_sales(input_sales):

    sales = []

    for i in input_sales.split():
        sales.append(int(i))
    analyze = {"Total_sales" : sum((sales)) ,
            "avg" : sum(sales) / len(sales),
             "most" : max(sales),
            "least" : min(sales)
    }
    return (analyze)

result = analyze_sales(input_sales)
print(result)



