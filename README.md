[![Fjell Validation · Python. Check keys and records at the boundary.](https://raw.githubusercontent.com/fjellgrunn/.github/852d51c72c2be6148576036a765d66b113c54f45/art/python-validation.jpg)](https://getfjell.com/validation.html?language=python)

[Field guide](https://getfjell.com/validation.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-validation) · [Connections](https://getfjell.com/architecture.html?language=python#part-validation) · [Playbook](https://github.com/fjellgrunn/python-validation/blob/f35f435b939695f5b3b4d2dd4ee6f919e76302f2/docs/playbooks.md) · [For agents](https://getfjell.com/agents.html)

# Fjell validation for Python

> Check a key at a boundary. Accept a numeric zero, then swap two parents and require the malformed path to fail.

**Source preview · Python 3.11+ · Apache-2.0**

Check key coordinates, response identity and completeness of portable snapshots.

At a route boundary, check the ordered kind path and compare the returned Item with
the requested key. At an import boundary, require every contained Item's parent, every
explicit reference and each aggregation target in the same batch. A single standalone
record may be valid even when the batch is incomplete. Historical event actors are
outside this closure. The checks grant no permission to read or write.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

```python
from pathlib import Path
from fjell_types import loads
from fjell_validation import validate_snapshot, validate_coordinate

items = loads(Path("fixtures/items.json").read_text())
validate_snapshot(items)
validate_coordinate(items[2].key, ("entry", "statement", "account"))
```

## Component boundary

- Python distribution `fjell-validation` exposes `fjell_validation`. See the [implementation](src/fjell_validation/__init__.py) and [contract tests](tests).
- Related Fjell dependencies in this language — [types](https://github.com/fjellgrunn/python-types)
- The [component guide](https://getfjell.com/validation.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-validation)
