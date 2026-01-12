"""
Econ  Copyright (C) 2026  MovieaT33
This program comes with ABSOLUTELY NO WARRANTY; for details type `show w'.
This is free software, and you are welcome to redistribute it
under certain conditions; type `show c' for details.
"""

from resource import Resource


def print_money(currency: str, count: int) -> Resource:
    return Resource(currency, count)
