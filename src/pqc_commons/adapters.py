class DemoProtocolAdapter:
    """Deterministic stand-in for a protocol-specific extension.

    A real TLS/SSH/DNSSEC extension would implement the same observe()
    contract using a real client, server, resolver or existing tool.
    """

    def observe(self, target: str, scenario: str) -> dict:
        group = "X25519" if scenario != "after_change" else "HYBRID-PQ"
        return {
            "protocol": "demo",
            "target": target,
            "scenario": scenario,
            "negotiated_group": group,
            "compatibility": "success",
            "source": "demo-adapter",
        }
