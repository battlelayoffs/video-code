from step4_simple import NotEnough, Stock

if __name__ == "__main__":
    stock = Stock()
    stock.add("keyboard", 10)
    stock.take("keyboard", 4)
    print("Keyboards:", stock.count("keyboard"))
    try:
        stock.take("keyboard", 40)
    except NotEnough as error:
        print("Refused:", error)
