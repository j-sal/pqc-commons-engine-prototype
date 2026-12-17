# pqc-commons-engine-prototype
A mock adapter proof of concept demonstration of an engine to execute protocol assessment and verification workflow

# PQC Commons: workflow-engine prototype

This is a deliberately small proof of a **protocol assessment and
verification workflow engine**. It demonstrates the engine lifecycle by using a mock protocol, without
implementing support for TLS, SSH, DNSSEC or others.

## What it demonstrates

1. Load a YAML workflow.
2. Ask a protocol adapter for an observation.
3. Evaluate that observation against explicit criteria.
4. Record a finding, gap and recommendation.
5. Run a second observation as a post-change verification.
6. Output a JSON evidence report.

The included `DemoProtocolAdapter` is deterministic mock data. It is not a
network scanner and does not prove real PQC negotiation.

## Run

```
cd pqc-commons-prototype
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
pip install pytest
pqc-commons workflows/demo-protocol.yaml --output report.json
pytest
```

## Architecture

- `workflow YAML`: declares the sequence and criteria.
- `engine.py`: generic workflow execution and evidence aggregation.
- `adapters.py`: protocol-specific observation boundary.
- `cli.py`: local command-line interface.
- `tests/`: end-to-end acceptance test.

## Next steps

Replace `DemoProtocolAdapter` with a real protocol extension implementing
`observe(target, scenario)`. The TLS extension would return the negotiated
TLS group and handshake/compatibility metadata; SSH would return the selected
KEX algorithm and connection result. DNSSEC would expose zone/record
observations and validation outcomes through its own adapter.
