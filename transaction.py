"""
Econ  Copyright (C) 2026  MovieaT33
This program comes with ABSOLUTELY NO WARRANTY; for details type `show w'.
This is free software, and you are welcome to redistribute it
under certain conditions; type `show c' for details.
"""

from dataclasses import dataclass
from resource import Resource
from typing import NoReturn

from creature import Creature
from utils import (find_creature_by_id, find_creature_by_name, find_res_by_id,
                   find_res_by_name)


@dataclass
class Transaction:
    seller_id: int
    seller_name: str
    buyer_id: int
    buyer_name: str
    offered_res_id: int
    offered_res_name: str
    offered_res_count: float
    requested_res_id: int
    requested_res_name: str
    requested_res_count: float


def calculate_available_resources(
    resources: list[Resource]
) -> dict[str, float]:
    available: dict[str, float] = {}
    for res in resources:
        available[res.name] = available.get(res.name, 0) + res.count
    return available


def redistribute_resources(
    resources: list[Resource],
    new_counts: list[tuple[str, float]],
) -> NoReturn | list[Resource]:
    # 1. Calculate total available resources by name.
    available: dict[str, float] = calculate_available_resources(resources)

    # 2. Apply redistribution plan.
    result: list[Resource] = []
    for name, count in new_counts:
        if name not in available or available[name] < count:
            raise ValueError(
                f"Not enough of resource '{name}'. Needed {count}, but only "
                f"{available.get(name, 0)} available."
            )

        result.append(Resource(name, count))
        available[name] -= count

    # 3. Add unchanged resources (remaining amounts).
    for name, count in available.items():
        if count > 0:
            result.append(Resource(name, count))

    return result


def redistribute_creature_resources(
    creature: Creature, new_counts: list[tuple[str, float]]
) -> None:
    creature.resources = redistribute_resources(creature.resources, new_counts)


def transfer(
    seller_id: int,
    buyer_id: int,
    offered_res_id: int,
    requested_res_id: int,
    creatures: list[Creature],
    txs: list[Transaction],
) -> NoReturn | tuple[Resource, Resource]:
    seller: Creature | None = find_creature_by_id(creatures, seller_id)
    if seller is None:
        raise ValueError(f"Seller with ID={seller_id} not found.")

    buyer: Creature | None = find_creature_by_id(creatures, buyer_id)
    if buyer is None:
        raise ValueError(f"Buyer with ID={buyer_id} not found.")

    offered_res: Resource | None = find_res_by_id(seller, offered_res_id)
    if offered_res is None:
        raise ValueError(f"Offered resource with ID={offered_res_id} not"
                         " found.")

    requested_res: Resource | None = find_res_by_id(buyer, requested_res_id)
    if requested_res is None:
        raise ValueError(f"Requested resource with ID={requested_res_id} not"
                         " found.")

    # Swap resources.
    seller.resources.remove(offered_res)
    buyer.resources.remove(requested_res)

    seller.resources.append(requested_res)
    buyer.resources.append(offered_res)

    # Add transaction to history.
    txs.append(Transaction(
        seller_id,
        seller.name,
        buyer_id,
        buyer.name,
        offered_res_id,
        offered_res.name,
        offered_res.count,
        requested_res_id,
        requested_res.name,
        requested_res.count,
    ))

    return requested_res, offered_res


def easy_transfer(
    seller: int | str,
    buyer: int | str,
    offered_res: int | str,
    requested_res: int | str,
    creatures: list[Creature],
    txs: list[Transaction],
) -> NoReturn | tuple[Resource, Resource]:
    if isinstance(seller, int):
        seller_obj: Creature | None = find_creature_by_id(creatures, seller)
        if seller_obj is None:
            raise ValueError(f"Seller with ID={seller} not found.")
    else:
        seller_obj = find_creature_by_name(creatures, seller)
        if seller_obj is None:
            raise ValueError(f"Seller with name='{seller}' not found.")

    if isinstance(buyer, int):
        buyer_obj: Creature | None = find_creature_by_id(creatures, buyer)
        if buyer_obj is None:
            raise ValueError(f"Buyer with ID={buyer} not found.")
    else:
        buyer_obj = find_creature_by_name(creatures, buyer)
        if buyer_obj is None:
            raise ValueError(f"Buyer with name='{buyer}' not found.")

    if isinstance(offered_res, int):
        offered_res_obj: Resource | None = \
            find_res_by_id(seller_obj, offered_res)
        if offered_res_obj is None:
            raise ValueError(
                f"Offered resource with ID={offered_res} not found for seller "
                f"'{seller_obj.name}'."
            )
    else:
        offered_res_obj = find_res_by_name(seller_obj, offered_res)
        if offered_res_obj is None:
            raise ValueError(
                f"Offered resource with name='{offered_res}' not found for "
                f"seller '{seller_obj.name}'."
            )

    if isinstance(requested_res, int):
        requested_res_obj: Resource | None = \
            find_res_by_id(buyer_obj, requested_res)
        if requested_res_obj is None:
            raise ValueError(
                f"Requested resource with ID={requested_res} not found for "
                f"buyer '{buyer_obj.name}'."
            )
    else:
        requested_res_obj = find_res_by_name(buyer_obj, requested_res)
        if requested_res_obj is None:
            raise ValueError(
                f"Requested resource with name='{requested_res}' not found "
                f"for buyer '{buyer_obj.name}'."
            )

    return transfer(
        seller_obj.id,
        buyer_obj.id,
        offered_res_obj.id,
        requested_res_obj.id,
        creatures,
        txs,
    )
