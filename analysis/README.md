# Reproduction commands

## Core instrument and records

```sh
python init.py
python build.py --check
python build.py --test
python graph.py validate
python graph.py summary
python tools/check_integrations.py
```

The core uses only the Python standard library. The test suite checks software and known instrument fixtures. No astrophysical run, parameter fit, common-root discovery or completed R01 pilot is claimed.

## Optional independent JSON Schema check

```sh
uv sync --locked --group dev
uv run --locked --group dev python analysis/check_schema.py
```

This compares the public schema with an independent schema implementation. Graph-specific reference/policy checks remain in the core validator. It is not a proof of physical correctness.

## Scientific calculations

No confirmatory scientific runner is registered yet. Each future script must be connected to an experiment plan, versioned inputs, environment/solver settings and retained results. See [R01](../experiments/R01/PLAN.md), [formats](../docs/FORMATS.md), and [stack](../docs/STACK.md).
