"""Eight rupees of change from one 5 and four 2s."""

import step6_change
from change import coin_chain

BOX = {5: 1, 2: 4}

if __name__ == "__main__":
    before = coin_chain([5, 2], step6_change.CoinTube)
    print("Before:", before.give(8, BOX))
    print("After: ", coin_chain([5, 2]).give(8, BOX))
