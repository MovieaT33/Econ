from resource import Resource


def print_money(currency: str, count: int) -> Resource:
    return Resource(currency, count)
