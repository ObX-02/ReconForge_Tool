"""
ReconForge

Passive Reconnaissance Framework.
"""
from config import (
    MERGED_OUTPUT,
    SCOPE_FILE,
    IN_SCOPE_OUTPUT,
    OUT_OF_SCOPE_OUTPUT,
    REPORT_OUTPUT,
    LIVE_OUTPUT,
)
from modules.live_checker import is_live
from modules.report import generate_report
from config import (
    MERGED_OUTPUT,
    SCOPE_FILE,
    IN_SCOPE_OUTPUT,
    OUT_OF_SCOPE_OUTPUT,
    REPORT_OUTPUT,
)
from modules.scopeguard import run_scopeguard
from cli import get_arguments
from config import MERGED_OUTPUT
from ui import (
    show_banner,
    show_info,
    show_success,
    show_error,
)

from modules.subfinder import run_subfinder
from modules.assetfinder import run_assetfinder
from modules.merger import merge_results


def main():

    args = get_arguments()

    show_banner()

    # -----------------------------
    # Subfinder
    # -----------------------------

    show_info(
        f"Running Subfinder against {args.domain}"
    )

    try:
        subfinder_results = run_subfinder(args.domain)

        show_success(
            f"Subfinder found "
            f"{len(subfinder_results)} subdomains"
        )

    except RuntimeError as error:
        show_error(f"Subfinder: {error}")
        subfinder_results = []

    # -----------------------------
    # Assetfinder
    # -----------------------------

    show_info(
        f"Running Assetfinder against {args.domain}"
    )

    try:
        assetfinder_results = run_assetfinder(args.domain)

        show_success(
            f"Assetfinder found "
            f"{len(assetfinder_results)} subdomains"
        )

    except RuntimeError as error:
        show_error(f"Assetfinder: {error}")
        assetfinder_results = []

    # -----------------------------
    # Merge Results
    # -----------------------------

    show_info("Merging reconnaissance results")

    merged_results = merge_results(
        subfinder_results,
        assetfinder_results,
    )

    show_success(
        f"Unique subdomains after merging: "
        f"{len(merged_results)}"
    )
    with open(MERGED_OUTPUT, "w") as file:
        file.write("\n".join(merged_results))
    # -----------------------------
    # ScopeGuard
    # -----------------------------

    show_info("Checking discovered subdomains against authorized scope")

    in_scope, out_of_scope = run_scopeguard(
        merged_results,
        SCOPE_FILE,
    )

    with open(IN_SCOPE_OUTPUT, "w") as file:
        file.write("\n".join(in_scope))
    with open(OUT_OF_SCOPE_OUTPUT, "w") as file:
        file.write("\n".join(out_of_scope))
    show_success(
        f"In-scope subdomains: {len(in_scope)}"
    )
    # -----------------------------
    # Generate Report
    # -----------------------------
    show_success(
        f"Out-of-scope subdomains: {len(out_of_scope)}"
    )
    # -----------------------------
    # Live Host Detection
    # -----------------------------

    show_info(
        "Checking live in-scope hosts"
    )

    live_subdomains = []

    for domain in in_scope:

        if is_live(domain):
            live_subdomains.append(domain)

    with open(LIVE_OUTPUT, "w") as file:
        file.write("\n".join(live_subdomains))

    show_success(
        f"Live in-scope hosts: {len(live_subdomains)}"
    )
    # -----------------------------
    # Generate Final Report
    # -----------------------------

    show_info(
        "Generating final reconnaissance report"
    )

    generate_report(
        REPORT_OUTPUT,
        args.domain,
        len(subfinder_results),
        len(assetfinder_results),
        len(merged_results),
        len(in_scope),
        len(out_of_scope),
        len(live_subdomains),
    )

    show_success(
        f"Report saved to {REPORT_OUTPUT}"
    )
if __name__ == "__main__":
    main()