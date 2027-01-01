"""The order that half happened, then the redo from another life."""

import history
import step6_history
from actions import Add, Take
from step4_simple import NotEnough, Stock, pack_order

if __name__ == "__main__":
    stock = Stock()
    stock.add("keyboard", 2)
    try:
        pack_order(stock, {"keyboard": 2, "mouse": 1})
    except NotEnough as error:
        print("Order failed,", error)
    print("Keyboards on the shelf:", stock.count("keyboard"))

    for module in (step6_history, history):
        stock, past = Stock(), module.History()
        past.run(Add(stock, "keyboard", 10))
        past.run(Take(stock, "keyboard", 3))
        past.undo()  # that was a mistake
        past.run(Take(stock, "keyboard", 1))  # this is what I meant
        past.redo()
        print("Should be 9:", stock.count("keyboard"))
