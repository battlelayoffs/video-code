"""The final design, running: one start-up line per site. Run: python main.py"""

from datetime import datetime

from parking_lot import DailyPricing, FlatPricing, HourlyPricing, ParkingLot, Spot, SpotType, VehicleType

RATES = {
    VehicleType.BIKE: 10,
    VehicleType.CAR: 20,
    VehicleType.TRUCK: 50,
    VehicleType.ELECTRIC_CAR: 25,
}


def main() -> None:
    now = datetime(2026, 12, 23, 9, 0)
    spots = [Spot("F0-R1", 0, SpotType.REGULAR)]

    mall = ParkingLot(spots, HourlyPricing(RATES), clock=lambda: now)
    airport = ParkingLot(spots, DailyPricing(300), clock=lambda: now)
    stadium = ParkingLot(spots, FlatPricing(150), clock=lambda: now)

    tickets = [(lot, lot.park("KA 01 4321", VehicleType.CAR)) for lot in (mall, airport, stadium)]
    now = datetime(2026, 12, 24, 11, 0)
    print([lot.leave(ticket.ticket_id) for lot, ticket in tickets])


if __name__ == "__main__":
    main()
