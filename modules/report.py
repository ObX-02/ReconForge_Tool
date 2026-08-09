"""
report.py

Generate a JSON reconnaissance report.
"""

import json


def generate_report(
    output_file,
    domain,
    subfinder_count,
    assetfinder_count,
    unique_count,
    in_scope_count,
    out_of_scope_count,
    live_count,
):
    """
    Generate a reconnaissance report in JSON format.
    """

    report = {
        "target": domain,
        "subfinder_results": subfinder_count,
        "assetfinder_results": assetfinder_count,
        "unique_subdomains": unique_count,
        "in_scope": in_scope_count,
        "out_of_scope": out_of_scope_count,
        "live_in_scope": live_count,
    }

    with open(output_file, "w") as file:
        json.dump(report, file, indent=4)