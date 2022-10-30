# BlockRoute

A small solo project to explore how transaction-like steps in a workflow can be modeled as a graph and inspected from the command line.

The idea is to treat each task or step as a "block" and describe how data flows between them. BlockRoute then builds an in-memory graph and lets you:

- List blocks and their connections
- Trace simple routes between two blocks
- Export the graph to a JSON file for later inspection

This is intentionally small in scope and focused on learning and experimentation rather than performance.

## Quick idea

- Define a workflow in a YAML file
- Use a tiny CLI to load it
- Ask the CLI for routes and basic stats

The code lives in `blockroute/` and is written in Python.

