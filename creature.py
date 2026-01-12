"""
Econ  Copyright (C) 2026  MovieaT33
This program comes with ABSOLUTELY NO WARRANTY; for details type `show w'.
This is free software, and you are welcome to redistribute it
under certain conditions; type `show c' for details.
"""

from resource import Resource


class Creature:
    _ID_COUNTER: int = 0

    def __init__(self, name: str, resources: list[Resource]) -> None:
        self.id = Creature._ID_COUNTER
        self.name = name
        self.resources = resources

        Creature._ID_COUNTER += 1

    def __str__(self) -> str:
        return f"\033[31mCreature\033[0m(id={self.id}, name='\033[33m\
{self.name}\033[0m', resources={self.resources})"

    def __repr__(self) -> str:
        return self.__str__()
