"""
subfinder.py

Run Subfinder and collect subdomains.
"""

import subprocess
import shutil
from config import (
    SUBFINDER_BINARY,
    SUBFINDER_OUTPUT,
)


def run_subfinder(domain):
    """
    Run Subfinder against the target domain.

    Args:
        domain (str)

    Returns:
        list
    """
    if shutil.which(SUBFINDER_BINARY) is None:
        raise RuntimeError(
            "Subfinder is not installed or not found in PATH."
        )
    command = [
        SUBFINDER_BINARY,
        "-d",
        domain,
        "-silent",
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip())

    subdomains = [
        line.strip()
        for line in result.stdout.splitlines()
        if line.strip()
    ]

    with open(SUBFINDER_OUTPUT, "w") as file:
        file.write("\n".join(subdomains))

    return subdomains