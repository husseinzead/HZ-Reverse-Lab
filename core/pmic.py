"""Dependency-based diagnostic hypotheses, not chip-specific sequencing."""
def analyze_rails(reference, readings):
    results = []
    for name, spec in reference.items():
        value = readings.get(name)
        if value is None:
            status = "unknown"
        elif spec["low"] <= value <= spec["high"]:
            status = "normal"
        else:
            status = "low" if value < spec["low"] else "high"
        results.append({"rail": name, "status": status, "voltage": value})
    states = {r["rail"]: r["status"] for r in results}
    for row in results:
        deps = reference[row["rail"]].get("requires", [])
        row["abnormal_dependencies"] = [d for d in deps if states.get(d) in ("low", "high")]
        row["unverified_dependencies"] = [d for d in deps if states.get(d, "unknown") == "unknown"]
        row["hypothesis"] = ("verify upstream conditions" if row["abnormal_dependencies"] or row["unverified_dependencies"] else "inspect enable, load and regulator") if row["status"] in ("low", "high") else "no conclusion"
    return results
