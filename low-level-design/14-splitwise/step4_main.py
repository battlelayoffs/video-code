from step4_simple import balances

if __name__ == "__main__":
    bills = [("A", 120_000), ("B", 40_000)]  # 1,200 and 400 rupees
    for person, paise in balances(bills, ["A", "B", "C", "D"]).items():
        print(person, paise / 100)
