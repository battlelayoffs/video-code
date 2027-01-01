from step4_simple import SimpleShow

if __name__ == "__main__":
    show = SimpleShow(["F7", "F8"])
    print("C1:", show.buy("F7", "C1", pay=lambda: None))
    print("C2:", show.buy("F7", "C2", pay=lambda: None))

    # C2 presses pay while C1 is still typing the card number.
    show, payments = SimpleShow(["F7"]), []

    def c2_pays() -> None:
        payments.append("C2")

    def c1_pays() -> None:
        show.buy("F7", "C2", pay=c2_pays)
        payments.append("C1")

    show.buy("F7", "C1", pay=c1_pays)
    print("Paid:", payments, "Seat F7:", show.sold_to["F7"])
