"""Step 4, running: who creates each object, and where it goes. Run: python step4_main.py"""

from datetime import datetime

from step4_simple import ParkingLot, Spot, SpotType, VehicleType


# One floor of the building. Both floors are painted the same way.
FLOOR_PLAN = [
    ("S1", SpotType.SMALL),
    ("R1", SpotType.REGULAR),
    ("R2", SpotType.REGULAR),
    ("L1", SpotType.LARGE),
]


def build_spots() -> list[Spot]:
    spots = []
    for floor in [0, 1]:
        for name, spot_type in FLOOR_PLAN:
            spots.append(Spot(f"F{floor}-{name}", floor, spot_type))
    return spots


def main() -> None:
    now = datetime(2026, 12, 23, 9, 0)
    spots = build_spots()
    lot = ParkingLot(spots, clock=lambda: now)
    print(len(spots), "spots")

    ticket = lot.park("KA 01 4321", VehicleType.CAR)
    print("ticket", ticket.ticket_id, "spot", ticket.spot.spot_id)

    now = datetime(2026, 12, 23, 11, 30)
    fee = lot.leave(ticket.ticket_id)
    print("fee", fee)


if __name__ == "__main__":
    main()
