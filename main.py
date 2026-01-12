"""
Econ  Copyright (C) 2026  MovieaT33
This program comes with ABSOLUTELY NO WARRANTY; for details type `show w'.
This is free software, and you are welcome to redistribute it
under certain conditions; type `show c' for details.
"""

from resource import Resource

from transaction import (Transaction, easy_transfer,
                         redistribute_creature_resources)

from creature import Creature
from rate import get_bidirectional_rate
from state_shop import StateShop
from utils import find_creature_by_name


def main() -> None:
    # Initialization.
    shop: StateShop = StateShop([Resource("Bread (1kg)", 500),
                                 Resource("Pizza", 500)])
    creatures: list[Creature | StateShop] = \
        [Creature(str(i), []) for i in range(2)]
    creatures[0].resources = [Resource("Bread (1kg)", 10),
                              Resource("EURO", 100)]
    creatures[1].resources = [Resource("Pizza", 3)]
    creatures.append(shop)
    txs: list[Transaction] = []

    # Economy.
    redistribute_creature_resources(
        find_creature_by_name(creatures, "0"),  # type: ignore
        [
            ("Bread (1kg)", 6),
            ("Bread (1kg)", 4),
        ]
    )

    easy_transfer(
        "0", "1", "Bread (1kg)", "Pizza", creatures, txs
    )
    easy_transfer(
        "1", "0", "Bread (1kg)", "Pizza", creatures, txs
    )

    redistribute_creature_resources(
        find_creature_by_name(creatures, "0"),  # type: ignore
        [
            ("EURO", 20),
        ]
    )
    easy_transfer(
        "0", "1", "EURO", "Pizza", creatures, txs  # 20 EUROs = 3 Pizzas 1 Pizza = 6.(6) EUROs
    )
    redistribute_creature_resources(               # 15 EUROs = 3 Pizzas 1 Pizza = 5 EUROs
        find_creature_by_name(creatures, "1"),  # type: ignore
        [("EURO", 15)]
    )
    # 1 Pizza = 5.8(3) EUROs
    easy_transfer(
        "1", "0", "EURO", "Pizza", creatures, txs,
    )
    # print(creatures)
    # print(txs)
    # print(get_bidirectional_rate(txs, "Pizza", "Bread (1kg)", 0.1))
    redistribute_creature_resources(
        find_creature_by_name(creatures, "0"),  # type: ignore
        [("EURO", 40)]
    )
    # print(
    creatures[-1].buy_from_shop(  # type: ignore[union-attr]
        "0", "Pizza", 6, "EURO", 35, txs, creatures
    )
    # )
    # print(creatures)
    print(get_bidirectional_rate(txs, "Pizza", "EURO"))


if __name__ == "__main__":
    main()
