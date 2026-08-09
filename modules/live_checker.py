"""
live_checker.py

Check whether authorized hosts are reachable over HTTP/HTTPS.
"""

import requests


def is_live(domain, timeout=5):
    """
    Check whether a domain responds over HTTP or HTTPS.

    Returns:
        bool: True if the host responds, otherwise False.
    """

    domain = domain.strip()

    if not domain:
        return False

    # Try HTTPS first
    for scheme in ("https://", "http://"):
        url = f"{scheme}{domain}"

        try:
            response = requests.get(
                url,
                timeout=timeout,
                allow_redirects=True,
                headers={
                    "User-Agent": "ReconForge/2.0 (Educational Project)"
                },
            )

            # Any HTTP response means the host is reachable.
            if response.status_code:
                return True

        except requests.RequestException:
            continue

    return False