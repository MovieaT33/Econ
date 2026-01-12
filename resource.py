"""
Econ  Copyright (C) 2026  MovieaT33
This program comes with ABSOLUTELY NO WARRANTY; for details type `show w'.
This is free software, and you are welcome to redistribute it
under certain conditions; type `show c' for details.
"""

class Resource:
    _ID_COUNTER: int = 0

    def __init__(self, name: str, count: float) -> None:
        self.id = Resource._ID_COUNTER
        self.name = name
        self.count = count

        Resource._ID_COUNTER += 1

    def __str__(self) -> str:
        return f"Resource(id={self.id}, name='\033[34m{self.name}\033[0m', \
count=\033[32m{self.count}\033[0m)"

    def __repr__(self) -> str:
        return self.__str__()
