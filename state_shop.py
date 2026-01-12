"""
Econ  Copyright (C) 2026  MovieaT33
This program comes with ABSOLUTELY NO WARRANTY; for details type `show w'.
This is free software, and you are welcome to redistribute it
under certain conditions; type `show c' for details.
"""

import random
from resource import Resource

from transaction import (Transaction, calculate_available_resources,
                         easy_transfer, redistribute_creature_resources)

from creature import Creature
from rate import get_bidirectional_rate
from utils import find_res_by_name


class StateShop(Creature):
    def __init__(self, resources) -> None:
        super().__init__("State Shop", resources)

    def bring_resources(self) -> None:
        for i, _ in enumerate(self.resources):
            self.resources[i].count += random.randint(1, 20)

    def buy_from_shop(
        self,
        buyer_name: str,
        res_name: str,
        res_count: int,
        currency: str,
        paid_amount: int,
        txs: list[Transaction],
        creatures: list[Creature],
    ) -> int:
        res: Resource | None = find_res_by_name(self, res_name)
        if res is None:
            return -1

        if res.count < res_count:
            return -2

        currency_rate: float | None = \
            get_bidirectional_rate(txs, res_name, currency)
        if currency_rate is None:
            return -3
        noise: float = random.randint(-300, 450) / 1_000
        currency_rate += noise

        additional_paid: int = 2
        paid_amount += additional_paid  # Work of the seller.
        if paid_amount < (currency_rate * res_count):
            return -4

        available: dict[str, float] = \
            calculate_available_resources(self.resources)
        shop_res_count: float = available[res_name]
        if shop_res_count < res_count:
            return -5

        redistribute_creature_resources(self, [
            (res_name, res_count),
            (res_name, shop_res_count - res_count),
        ])
        res = find_res_by_name(self, res_name)
        requested_res, _ = easy_transfer(
            self.name,
            buyer_name,
            res.id,  # type: ignore
            currency,  # It is possible to cheat.
            creatures,
            txs,
        )
        if requested_res.name != currency or \
           requested_res.count < (currency_rate * res_count - 1.5):
            print("I call police!")
            return -6

        if requested_res.count > (currency_rate * res_count + additional_paid):
            print("Thank you!")

        return 0
