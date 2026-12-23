"""Pure boundary checks on validated Fjell Items."""

from collections.abc import Iterable

from fjell_types import Item, Key, check, kind


def validate_coordinate(key: Key, coordinate: tuple[str, ...]) -> None:
    """Require the leaf kind and all parent kinds in nearest-first order."""
    check((key.kt, *(x.kt for x in key.loc)) == coordinate, "unexpected coordinate")


def validate_result(key: Key, item: Item | None) -> None:
    check(item is None or item.key == key, "unexpected identity")


def same_identity(expected: Item, replacement: Item) -> None:
    check(expected.key == replacement.key, "replacement cannot move an item")


def validate_page(kt: str, limit: int, offset: int) -> None:
    kind(kt)
    check(type(limit) is int and 1 <= limit <= 1000, "invalid limit")
    check(type(offset) is int and 0 <= offset <= 1000000, "invalid offset")


def validate_snapshot(items: Iterable[Item]) -> None:
    """Require a complete export. Existing reference cycles are allowed."""
    batch = list(items)
    keys = {i.key for i in batch}
    check(len(keys) == len(batch), "duplicate key in snapshot")
    for item in batch:
        parent = item.key.parent()
        check(parent is None or parent in keys, "missing parent")
        doc = item.to_dict()
        for ref in doc.get("refs", {}).values():
            check(Key.from_dict(ref["key"]) in keys, "missing reference")
        for group in doc.get("aggs", {}).values():
            for target in group:
                check(Key.from_dict(target["key"]) in keys, "missing aggregation target")
