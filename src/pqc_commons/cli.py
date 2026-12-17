import argparse
import json
from pathlib import Path
import yaml

from .adapters import DemoProtocolAdapter
from .engine import execute


def main():
    parser = argparse.ArgumentParser(description="Execute a PQC Commons workflow")
    parser.add_argument("workflow", help="Path to YAML workflow")
    parser.add_argument("--output", default="report.json")
    args = parser.parse_args()

    workflow = yaml.safe_load(Path(args.workflow).read_text())
    report = execute(workflow, DemoProtocolAdapter())
    Path(args.output).write_text(json.dumps(report, indent=2) + "\\n")
    print(f"Report written to {args.output}")
    print(f"Findings: {len(report['findings'])}; verification passed: "
          f"{report['verification']['passed']}")


if __name__ == "__main__":
    main()
