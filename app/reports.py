"""Text reports.

PLANTED ISSUE: the two functions below are copy-pasted.
SonarQube reports this as "Duplicated lines".
"""


def category_report(products):
    key_field = "category"
    groups = {}
    for p in products:
        key = p[key_field] or "Unknown"
        if key not in groups:
            groups[key] = {"count": 0, "units": 0, "value": 0.0}
        groups[key]["count"] += 1
        groups[key]["units"] += p["quantity"]
        groups[key]["value"] += p["price"] * p["quantity"]
    lines = []
    grand_units = 0
    grand_value = 0.0
    for key in sorted(groups):
        g = groups[key]
        grand_units += g["units"]
        grand_value += g["value"]
        lines.append(
            key.ljust(20)
            + str(g["count"]).rjust(6)
            + str(g["units"]).rjust(8)
            + ("%.2f" % g["value"]).rjust(12)
        )
    lines.append("-" * 46)
    lines.append("TOTAL".ljust(26) + str(grand_units).rjust(8) + ("%.2f" % grand_value).rjust(12))
    return "\n".join(lines)


def supplier_report(products):
    key_field = "supplier"
    groups = {}
    for p in products:
        key = p[key_field] or "Unknown"
        if key not in groups:
            groups[key] = {"count": 0, "units": 0, "value": 0.0}
        groups[key]["count"] += 1
        groups[key]["units"] += p["quantity"]
        groups[key]["value"] += p["price"] * p["quantity"]
    lines = []
    grand_units = 0
    grand_value = 0.0
    for key in sorted(groups):
        g = groups[key]
        grand_units += g["units"]
        grand_value += g["value"]
        lines.append(
            key.ljust(20)
            + str(g["count"]).rjust(6)
            + str(g["units"]).rjust(8)
            + ("%.2f" % g["value"]).rjust(12)
        )
    lines.append("-" * 46)
    lines.append("TOTAL".ljust(26) + str(grand_units).rjust(8) + ("%.2f" % grand_value).rjust(12))
    return "\n".join(lines)
