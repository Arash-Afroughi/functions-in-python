def analyze_sales():
    input_sales = (input("input sales (space for next) :  "))
    sales = []

    for i in input_sales.split():
        sales.append(int(i))
    analyze = {"Total_sales" : sum((sales)) ,
            "avg" : sum(sales) / len(sales),
             "most" : max(sales),
            "least" : min(sales)
    }
    print(analyze)

analyze_sales()



