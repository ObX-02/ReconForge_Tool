"""
tool_runner.py

Common helper for running external tools.
"""

import shutil
import subprocess


def run_tool(command):
    """
    Run an external command safely.

    Args:
        command (list): Command and arguments.

    Returns:
        str: Standard output.

    Raises:
        RuntimeError: If the tool is missing or command fails.
    """

    tool = command[0]

    if shutil.which(tool) is None:
        raise RuntimeError(
            f"{tool} is not installed or not found in PATH."
        )

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=300,
        )
    except subprocess.TimeoutExpired:
        raise RuntimeError(
            f"{tool} timed out after 300 seconds."
        )

    if result.returncode != 0:
        error = result.stderr.strip()

        if not error:
            error = f"{tool} exited with code {result.returncode}."

        raise RuntimeError(error)

    return result.stdout