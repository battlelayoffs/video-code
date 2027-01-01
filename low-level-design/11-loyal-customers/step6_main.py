from samples import MONDAY, TUESDAY
from steps import count, loyal, read_visits, without_bots

if __name__ == "__main__":
    visits = without_bots(read_visits(MONDAY + TUESDAY))
    print("Loyal: ", loyal(visits))
    visits = without_bots(read_visits(MONDAY + TUESDAY))
    print("Visits:", count(visits))
