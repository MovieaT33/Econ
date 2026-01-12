"""
Econ  Copyright (C) 2026  MovieaT33
This program comes with ABSOLUTELY NO WARRANTY; for details type `show w'.
This is free software, and you are welcome to redistribute it
under certain conditions; type `show c' for details.
"""

from resource import Resource

from creature import Creature


def find_creature_by_id(creatures: list[Creature], id: int) -> Creature | None:
    for creature in creatures:
        if creature.id == id:
            return creature
    return None


def find_creature_by_name(
    creatures: list[Creature], name: str
) -> Creature | None:
    for creature in creatures:
        if creature.name == name:
            return creature
    return None


def find_res_by_id(creature: Creature, id: int) -> Resource | None:
    for res in creature.resources:
        if res.id == id:
            return res
    return None


def find_res_by_name(creature: Creature, name: str) -> Resource | None:
    for res in creature.resources:
        if res.name == name:
            return res
    return None
