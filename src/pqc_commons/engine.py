from datetime import datetime, timezone


def execute(workflow: dict, adapter) -> dict:
    evidence = []
    findings = []
    recommendations = []
    observations = {}

    for step in workflow["steps"]:
        operation = step["operation"]

        if operation == "observe":
            scenario = step.get("scenario", "baseline")
            observation = adapter.observe(workflow["target"], scenario)
            observations[step["id"]] = observation
            evidence.append({
                "step": step["id"],
                "operation": operation,
                "observation": observation,
            })

        elif operation == "evaluate":
            # Use the most recent observation. A production engine should
            # make observation references explicit in the workflow schema.
            if not observations:
                raise ValueError("evaluate step requires a preceding observation")
            observation = list(observations.values())[-1]
            field = step["field"]
            actual = observation.get(field)
            passed = actual in step.get("accepted", [])

            result = {
                "step": step["id"],
                "operation": operation,
                "field": field,
                "observed": actual,
                "accepted": step.get("accepted", []),
                "passed": passed,
            }
            evidence.append(result)

            if not passed and step.get("on_failure"):
                failure = step["on_failure"]
                findings.append(failure["finding"])
                recommendations.append(failure["recommendation"])
                result["gap"] = failure["gap"]

        else:
            raise ValueError(f"Unsupported operation: {operation}")

    return {
        "report_version": "0.1",
        "workflow": {"id": workflow["id"], "version": workflow["version"]},
        "target": workflow["target"],
        "started_at": datetime.now(timezone.utc).isoformat(),
        "findings": findings,
        "recommendations": recommendations,
        "verification": {
            "passed": any(
                item.get("step") == "verify-criterion" and item.get("passed")
                for item in evidence
            )
        },
        "evidence": evidence,
        "limitations": [
            "Demonstration adapter only; no real network protocol was tested.",
            "The workflow criteria are illustrative, not a security policy.",
        ],
    }
