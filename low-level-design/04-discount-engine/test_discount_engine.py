"""Run: python -m unittest   (from this folder, nothing to install)"""

import itertools
import random
import unittest
from datetime import date
from decimal import Decimal as D

import step4_simple as step4
import step5_changes as step5
import step6_checkout
import step6_main
from discount_engine import (
    ZERO, BestOf, BuyGetFree, Cart, CartItem, Checkout, FlatOff, InOrder,
    OnlyBetween, PercentOff, UpTo,
)
from exercise_solution import NeverMoreThan

TEN = PercentOff(D(10))
FLAT = FlatOff(D(200), minimum=D(1000))
SHIRTS = BuyGetFree("shirt", buy=2, free=1)
FIRST, LAST = date(2026, 12, 1), date(2026, 12, 15)


def cart(price, quantity=1, name="bag"):
    return Cart((CartItem(name, D(price), quantity),))


def total(offer, a_cart):
    return Checkout(offer).price(a_cart).total


def on(day, offer=SHIRTS):
    return OnlyBetween(offer, FIRST, LAST, today=lambda: day)


class Hook(unittest.TestCase):
    def test_two_orders_two_prices(self):
        self.assertEqual(total(InOrder([TEN, FLAT]), cart("1100")), D(990))
        self.assertEqual(total(InOrder([FLAT, TEN]), cart("1100")), D(810))

    def test_order_matters_even_when_both_apply(self):
        self.assertEqual(total(InOrder([TEN, FLAT]), cart("2000")), D(1600))
        self.assertEqual(total(InOrder([FLAT, TEN]), cart("2000")), D(1620))

    def test_two_percentages_can_swap(self):
        five = PercentOff(D(5))
        for price in ("1100", "299.99"):
            self.assertEqual(
                total(InOrder([TEN, five]), cart(price)),
                total(InOrder([five, TEN]), cart(price)),
            )


class PlainOffers(unittest.TestCase):
    def test_minimum_is_included(self):
        self.assertEqual(total(FLAT, cart("1000")), D(800))
        self.assertEqual(total(FLAT, cart("999.99")), D("999.99"))

    def test_free_items_by_quantity(self):
        for quantity, paid in {1: 1, 2: 2, 3: 2, 5: 4, 6: 4, 7: 5}.items():
            with self.subTest(quantity=quantity):
                got = total(SHIRTS, cart("500", quantity, "shirt"))
                self.assertEqual(got, paid * 500)

    def test_free_items_only_on_that_product(self):
        self.assertEqual(total(SHIRTS, cart("500", 3)), D(1500))

    def test_each_line_of_the_cart_counts_alone(self):
        def shirts(*lines):
            return Cart(tuple(CartItem("shirt", D(p), q) for p, q in lines))

        self.assertEqual(total(SHIRTS, shirts((500, 2), (300, 1))), D(1300))
        self.assertEqual(total(SHIRTS, shirts((500, 3), (300, 3))), D(1600))

    def test_never_more_than_what_is_left(self):
        most = FlatOff(D(1400), ZERO)
        three = cart("500", 3, "shirt")
        self.assertEqual(total(InOrder([most, SHIRTS]), three), ZERO)

    def test_bad_values_are_refused(self):
        for bad in (
            lambda: PercentOff(D(0)), lambda: PercentOff(D(101)),
            lambda: FlatOff(D(0), ZERO), lambda: BuyGetFree("x", 0, 1),
            lambda: UpTo(TEN, D(-1)), lambda: cart("10", 0),
            lambda: cart("-1"), lambda: OnlyBetween(TEN, LAST, FIRST),
        ):
            with self.assertRaises(ValueError):
                bad()


class GroupsAndDecorators(unittest.TestCase):
    def test_best_of_takes_one(self):
        best = BestOf([SHIRTS, TEN, FLAT])
        self.assertEqual(total(best, cart("500", 3, "shirt")), D(1000))
        self.assertEqual(total(best, cart("1500")), D(1300))

    def test_empty_groups_take_nothing(self):
        for group in (BestOf([]), InOrder([])):
            self.assertEqual(total(group, cart("100")), D(100))

    def test_first_and_last_day_count(self):
        three = cart("500", 3, "shirt")
        for day, expected in (
            (date(2026, 11, 30), 1500), (FIRST, 1000),
            (LAST, 1000), (date(2026, 12, 16), 1500),
        ):
            with self.subTest(day=day):
                self.assertEqual(total(on(day), three), expected)

    def test_cap(self):
        self.assertEqual(total(UpTo(TEN, D(150)), cart("1000")), D(900))
        self.assertEqual(total(UpTo(TEN, D(150)), cart("5000")), D(4850))

    def test_decorators_wrap_anything(self):
        both = on(FIRST, UpTo(InOrder([TEN, FLAT]), D(250)))
        self.assertEqual(total(both, cart("2000")), D(1750))
        self.assertEqual(
            total(on(date(2027, 1, 1), both), cart("2000")), D(2000)
        )

    def test_where_the_cap_goes_changes_the_price(self):
        inside = InOrder([UpTo(TEN, D(120)), FLAT])
        outside = UpTo(InOrder([TEN, FLAT]), D(120))
        self.assertEqual(total(inside, cart("2000")), D(1680))
        self.assertEqual(total(outside, cart("2000")), D(1880))


class Money(unittest.TestCase):
    def test_float_loses_a_paisa(self):
        self.assertNotEqual(0.1 + 0.2, 0.3)
        self.assertEqual(round(2.675, 2), 2.67)
        self.assertEqual(step4.to_paise(D("2.675")), D("2.68"))
        # Both usual rounding rules agree, so float is what went wrong.
        self.assertEqual(round(D("2.675"), 2), D("2.68"))

    def test_half_goes_up_only_if_we_ask(self):
        self.assertEqual(round(D("0.505"), 2), D("0.50"))
        self.assertEqual(step4.to_paise(D("0.505")), D("0.51"))

    def test_the_discount_can_be_the_rounded_one(self):
        # The other fair choice: the customer gets the half paisa.
        off = step4.to_paise(D("10.10") * 5 / 100)
        self.assertEqual((off, D("10.10") - off), (D("0.51"), D("9.59")))

    def test_rounding_separately_breaks_the_receipt(self):
        receipt = step6_checkout.Checkout(PercentOff(D(5))).price(cart("10.10"))
        self.assertEqual(receipt.off + receipt.total, D("10.11"))
        fixed = Checkout(PercentOff(D(5))).price(cart("10.10"))
        self.assertEqual((fixed.off, fixed.total), (D("0.50"), D("9.60")))

    def test_receipt_always_adds_up_and_never_goes_below_zero(self):
        rng = random.Random(36)
        offers = [
            TEN, PercentOff(D(5)), PercentOff(D(100)), FLAT, SHIRTS,
            FlatOff(D(5000), ZERO), UpTo(TEN, D("33.33")), on(FIRST),
        ]
        for _ in range(3000):
            price = D(rng.randint(1, 300000)) / 100
            a_cart = cart(price, rng.randint(1, 7), "shirt")
            picked = rng.sample(offers, rng.randint(1, 4))
            for group in (InOrder(picked), BestOf(picked)):
                r = Checkout(group).price(a_cart)
                self.assertEqual(r.off + r.total, r.subtotal)
                self.assertGreaterEqual(r.total, 0)
                self.assertGreaterEqual(r.off, 0)


class EarlierSteps(unittest.TestCase):
    def test_all_versions_agree(self):
        final = InOrder([SHIRTS, TEN, FLAT])
        for price, quantity in itertools.product(
            ("99.99", "333.33", "500", "1100"), range(1, 8)
        ):
            a_cart = cart(price, quantity, "shirt")
            with self.subTest(price=price, quantity=quantity):
                expected = total(final, a_cart)
                self.assertEqual(step4.total(a_cart), expected)
                for day in (FIRST, date(2026, 12, 16)):
                    offers = [on(day), UpTo(TEN, D(120)), FLAT]
                    self.assertEqual(
                        step5.total(a_cart, day), total(InOrder(offers), a_cart)
                    )
                    self.assertEqual(
                        step5.total(a_cart, day, best_only=True),
                        total(BestOf(offers), a_cart),
                    )

    def test_runs_shown_on_screen(self):
        self.assertEqual(step4.total(step6_main.bag), D(990))
        self.assertEqual(step4.total(step6_main.shirts), D(900))
        for day, paid in ((LAST, 1000), (date(2026, 12, 16), 1300)):
            offer = step6_main.best_offer(day)
            for module in (step6_checkout.Checkout, Checkout):
                got = module(offer).price(step6_main.shirts).total
                self.assertEqual(got, paid)

    def test_walkthrough_of_the_best_offer(self):
        price = step6_main.shirts.subtotal
        for day, slips in ((LAST, [500, 120, 200]),
                           (date(2026, 12, 16), [0, 120, 200])):
            best = step6_main.best_offer(day)
            got = [o.amount_off(step6_main.shirts, price) for o in best._offers]
            self.assertEqual(got, slips)
            self.assertEqual(best.amount_off(step6_main.shirts, price), max(slips))

    def test_free_items_belong_first(self):
        # A free shirt should not also earn 10% off its price.
        three = cart("500", 3, "shirt")
        self.assertEqual(total(InOrder([SHIRTS, TEN]), three), D(900))
        self.assertEqual(total(InOrder([TEN, SHIRTS]), three), D(850))


class Exercise(unittest.TestCase):
    def test_limit_wraps_the_whole_group(self):
        group = InOrder([SHIRTS, TEN, FLAT])
        three = cart("500", 3, "shirt")
        self.assertEqual(total(group, three), D(900))
        self.assertEqual(total(NeverMoreThan(group, D(40)), three), D(900))
        self.assertEqual(total(NeverMoreThan(group, D(30)), three), D(1050))

    def test_it_changes_the_price_when_offers_go_too_far(self):
        big = FlatOff(D(700), ZERO)
        self.assertEqual(total(big, cart("1000")), D(300))
        self.assertEqual(total(NeverMoreThan(big, D(40)), cart("1000")), D(600))


if __name__ == "__main__":
    unittest.main()
