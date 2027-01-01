from actions import Add, AllOrNothing, Take
from history import History
from step4_simple import NotEnough, Stock


def order(stock: Stock, items: dict[str, int]) -> AllOrNothing:
    return AllOrNothing([Take(stock, i, n) for i, n in items.items()])


def move(source: Stock, target: Stock, item: str, n: int) -> AllOrNothing:
    return AllOrNothing([Take(source, item, n), Add(target, item, n)])


if __name__ == "__main__":
    pune, delhi, history = Stock(), Stock(), History()
    history.run(Add(pune, "keyboard", 2))
    try:
        history.run(order(pune, {"keyboard": 2, "mouse": 1}))
    except NotEnough as error:
        print("Order refused,", error)
    print("Keyboards in Pune:", pune.count("keyboard"))
    history.run(move(pune, delhi, "keyboard", 2))
    print("Moved: ", pune.count("keyboard"), delhi.count("keyboard"))
    history.undo()
    print("Undone:", pune.count("keyboard"), delhi.count("keyboard"))
