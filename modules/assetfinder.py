from config import ASSETFINDER_BINARY, ASSETFINDER_OUTPUT
from modules.tool_runner import run_tool


def run_assetfinder(domain):
    """
    Run Assetfinder against the target domain.
    """

    command = [
        ASSETFINDER_BINARY,
        "--subs-only",
        domain,
    ]

    output = run_tool(command)

    subdomains = [
        line.strip()
        for line in output.splitlines()
        if line.strip()
    ]

    with open(ASSETFINDER_OUTPUT, "w") as file:
        file.write("\n".join(subdomains))

    return subdomains