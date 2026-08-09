"""
cli.py

Command-line argument parser for ReconForge.
"""

import argparse

from config import APP_NAME, VERSION


def get_arguments():
    """
    Parse command-line arguments.
    """

    parser = argparse.ArgumentParser(
        prog=APP_NAME,
        description="Passive Reconnaissance Framework",
    )

    parser.add_argument(
        "-d",
        "--domain",
        required=True,
        help="Target domain (example.com)",
    )

    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version=f"{APP_NAME} v{VERSION}",
    )

    return parser.parse_args()