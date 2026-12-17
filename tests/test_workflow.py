from pathlib import Path
import yaml

from pqc_commons.adapters import DemoProtocolAdapter
from pqc_commons.engine import execute


def test_end_to_end_workflow():
    workflow = yaml.safe_load(
        Path("workflows/demo-protocol.yaml").read_text()
    )
    report = execute(workflow, DemoProtocolAdapter())

    assert report["findings"] == ["Classical key exchange observed"]
    assert report["recommendations"]
    assert report["verification"]["passed"] is True
    assert len(report["evidence"]) == 4
