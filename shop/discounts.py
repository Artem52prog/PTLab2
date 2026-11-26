"""Накопительная система скидок магазина бытовой техники.

Индивидуальное задание, вариант 7. Величина скидки зависит от общей
суммы покупок любых товаров. Точные пороги в задании не указаны, поэтому
выбраны значения, характерные для магазина бытовой техники:

    общая сумма покупок < 5 000 руб.            — скидка 0 %
    от 5 000 до 19 999 руб.                    — скидка 5 %
    от 20 000 до 49 999 руб.                   — скидка 10 %
    от 50 000 руб. и более                     — скидка 15 %
"""

from typing import Final

#: Пороги накопительной скидки: (сумма покупок, размер скидки в %).
DISCOUNT_TIERS: Final[tuple[tuple[int, int], ...]] = (
    (50_000, 15),
    (20_000, 10),
    (5_000, 5),
)

MIN_PERCENT: Final[int] = 0
MAX_PERCENT: Final[int] = 100


def discount_percent(total_spent: int) -> int:
    """Вернуть накопительную скидку (в процентах) для суммы покупок.

    :param total_spent: общая сумма покупок покупателя в рублях.
    :raises ValueError: если сумма покупок отрицательная.
    """
    if total_spent < 0:
        raise ValueError("Общая сумма покупок не может быть отрицательной")
    for threshold, percent in DISCOUNT_TIERS:
        if total_spent >= threshold:
            return percent
    return 0


def apply_discount(price: int, percent: int) -> int:
    """Вернуть стоимость с учётом скидки с округлением до рубля.

    Округление выполняется по правилу «половина вверх» (half-up), что
    привычно для денежных расчётов.

    :param price: исходная стоимость в рублях.
    :param percent: размер скидки в процентах (0..100).
    :raises ValueError: при отрицательной цене или скидке вне 0..100.
    """
    if price < 0:
        raise ValueError("Стоимость не может быть отрицательной")
    if not MIN_PERCENT <= percent <= MAX_PERCENT:
        raise ValueError("Скидка должна быть в диапазоне 0..100 %")
    return (price * (MAX_PERCENT - percent) + 50) // MAX_PERCENT
