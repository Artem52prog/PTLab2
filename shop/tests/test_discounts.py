"""Модульные тесты расчёта накопительных скидок."""

from django.test import SimpleTestCase

from shop.discounts import DISCOUNT_TIERS, apply_discount, discount_percent


class DiscountPercentTests(SimpleTestCase):
    """Проверка размера скидки в зависимости от суммы покупок."""

    def test_tiers_sorted_by_descending_threshold(self) -> None:
        thresholds = [threshold for threshold, _ in DISCOUNT_TIERS]
        self.assertEqual(thresholds, sorted(thresholds, reverse=True))

    def test_zero_discount_for_small_sum(self) -> None:
        for total in (0, 1, 1000, 4999):
            with self.subTest(total=total):
                self.assertEqual(discount_percent(total), 0)

    def test_five_percent_from_five_thousand(self) -> None:
        for total in (5000, 10000, 19999):
            with self.subTest(total=total):
                self.assertEqual(discount_percent(total), 5)

    def test_ten_percent_from_twenty_thousand(self) -> None:
        for total in (20000, 35000, 49999):
            with self.subTest(total=total):
                self.assertEqual(discount_percent(total), 10)

    def test_fifteen_percent_from_fifty_thousand(self) -> None:
        for total in (50000, 100000, 1_000_000):
            with self.subTest(total=total):
                self.assertEqual(discount_percent(total), 15)

    def test_negative_sum_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            discount_percent(-1)


class ApplyDiscountTests(SimpleTestCase):
    """Проверка вычисления стоимости с учётом скидки."""

    def test_price_without_discount_is_unchanged(self) -> None:
        self.assertEqual(apply_discount(1000, 0), 1000)

    def test_full_discount_makes_price_zero(self) -> None:
        self.assertEqual(apply_discount(1000, 100), 0)

    def test_five_percent_discount(self) -> None:
        self.assertEqual(apply_discount(1000, 5), 950)

    def test_fifteen_percent_discount(self) -> None:
        self.assertEqual(apply_discount(45000, 15), 38250)

    def test_rounding_is_half_up(self) -> None:
        self.assertEqual(apply_discount(199, 10), 179)
        self.assertEqual(apply_discount(195, 10), 176)

    def test_negative_price_raises_error(self) -> None:
        with self.assertRaises(ValueError):
            apply_discount(-1, 0)

    def test_invalid_percent_raises_error(self) -> None:
        for percent in (-1, 101):
            with self.subTest(percent=percent):
                with self.assertRaises(ValueError):
                    apply_discount(100, percent)
