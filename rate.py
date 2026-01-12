"""
Econ  Copyright (C) 2026  MovieaT33
This program comes with ABSOLUTELY NO WARRANTY; for details type `show w'.
This is free software, and you are welcome to redistribute it
under certain conditions; type `show c' for details.
"""

from transaction import Transaction


def _resolve_last_n(
    txs: list[Transaction], last_n: float | int | None = None
) -> list[Transaction] | reversed:
    if last_n is None:
        return txs
    if isinstance(last_n, float):
        n: int = round(len(txs) * last_n)
    else:
        n = last_n
    if n <= 0:
        return []
    if n >= len(txs):
        return txs
    return reversed(txs[-n:])


def get_rate(
    txs: list[Transaction],
    offered_res: str,
    requested_res: str,
    last_n: float | int | None = None,
) -> None | float:
    ratios: list[float] = []

    tx_slice: list[Transaction] | reversed = _resolve_last_n(txs, last_n)
    for tx in tx_slice:
        if tx.offered_res_name == offered_res and \
           tx.requested_res_name == requested_res:
            ratio: float = tx.requested_res_count / tx.offered_res_count
            ratios.append(ratio)

    if not ratios:
        return None
    return sum(ratios) / len(ratios)


def get_bidirectional_rate(
    txs: list[Transaction],
    offered_res: str,
    requested_res: str,
    last_n: float | int | None = None,
) -> None | float:
    ratios: list[float] = []

    tx_slice: list[Transaction] | reversed = _resolve_last_n(txs, last_n)
    for tx in tx_slice:
        if tx.offered_res_name == offered_res and \
           tx.requested_res_name == requested_res:
            ratio: float = tx.requested_res_count / tx.offered_res_count
        elif tx.offered_res_name == requested_res and \
                tx.requested_res_name == offered_res:
            ratio = tx.offered_res_count / tx.requested_res_count
        else:
            continue

        ratios.append(ratio)

    if not ratios:
        return None
    return sum(ratios) / len(ratios)
