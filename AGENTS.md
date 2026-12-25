# Using fjell-validation 0.1.0a1 with an agent

A well-formed object can still name the wrong record. Validate the requested coordinate, returned identity and allowed shape at the boundary you own.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `validate_coordinate`, `validate_result`, `same_identity`, `validate_snapshot`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Validate the result against the requested key. Before a closed export, validate the whole snapshot as well. Test a missing owner and an independent reference cycle separately.

**Skip it when appropriate.** A service that never accepts external data and has equivalent checks at this exact boundary may reuse those checks.

**First test.** Reverse the two locations while retaining all values. Check that the reader call count stays zero for the rejected input.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.

---

## Working in the source repository

The following project notes apply to the source checkout. Some commands and links refer to tests or tools omitted from installed packages. Check the cited revision before comparing results.

# Fjell validation for Python

Work in `src/fjell_validation/__init__.py` and its tests. Keep changes within this component. Never reorder parent locations or silently fetch missing relationships.

Read [the playbooks](docs/playbooks.md) and the public API in [README.md](README.md).
Use Python 3.11+. Keep direct Fjell dependencies pinned to reviewed commits. Do not
introduce a dependency on the integration package or reach into a sibling working tree.
Exercise failure paths with synthetic data in a disposable environment. Keep credentials
and real customer data out of code, fixtures, logs and test output.

Add a failing regression for the smallest relevant input, implement the fix and run
the commands below. Report revisions, enabled features, backend versions, skipped
checks and residual risks. Publishing and deployments are separate tasks.

```sh
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_validation --cov-branch
python -m build
```
