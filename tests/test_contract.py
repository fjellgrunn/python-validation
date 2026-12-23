from pathlib import Path

import pytest
from fjell_types import Invalid, Item, Key, loads

from fjell_validation import (
    same_identity,
    validate_coordinate,
    validate_page,
    validate_result,
    validate_snapshot,
)

ITEMS = loads((Path(__file__).parent.parent / "fixtures/items.json").read_text())
A, S, E, OTHER, M = ITEMS


def test_complete_and_cyclic():
    validate_snapshot(reversed(ITEMS))
    back = M.with_fields(refs={"back": {"key": E.key.to_dict()}})
    validate_snapshot([*ITEMS[:-1], back])


@pytest.mark.parametrize(
    "case",
    [
        ITEMS[1:],
        [A, E, M],
        ITEMS[:-1],
        [*ITEMS, A],
        [A.with_fields(aggs={"group": [{"key": S.key.to_dict()}]})],
    ],
)
def test_incomplete(case):
    with pytest.raises(Invalid):
        validate_snapshot(case)


def test_owner_and_coordinate():
    validate_coordinate(E.key, ("entry", "statement", "account"))
    validate_result(E.key, E)
    validate_result(E.key, None)
    same_identity(E, E.with_fields(amountMinor=0))
    with pytest.raises(Invalid):
        validate_coordinate(E.key, ("entry", "account", "statement"))
    foreign = Key("account", "acct-8").child("statement", "2026-11").child("entry", 0)
    wrong = Item({**E.to_dict(), "key": foreign.to_dict()})
    with pytest.raises(Invalid):
        validate_result(E.key, wrong)
    with pytest.raises(Invalid):
        same_identity(E, wrong)


def test_page_boundaries():
    validate_page("entry", 1000, 1000000)
    for limit, offset in [(0, 0), (True, 0), (1001, 0), (1, -1), (1, 1000001)]:
        with pytest.raises(Invalid):
            validate_page("entry", limit, offset)
