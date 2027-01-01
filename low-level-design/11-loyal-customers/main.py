"""The same visits, asked twice."""

from samples import MONDAY, TUESDAY
from steps import count, loyal, read_visits
from visit_log import VisitLog

if __name__ == "__main__":
    visits = read_visits(MONDAY + TUESDAY)
    print("Visits:", count(visits))
    print("Loyal: ", loyal(visits))

    visits = VisitLog(lambda: MONDAY + TUESDAY)
    print("Visits:", count(visits))
    print("Loyal: ", loyal(visits), "| bad lines:", visits.bad_lines)
