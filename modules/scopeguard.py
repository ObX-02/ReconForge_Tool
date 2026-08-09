"""
scopeguard.py

Filter discovered subdomains against the authorized scope.
"""

from fnmatch import fnmatch


def read_scope(scope_file):
    """
    Read scope patterns from the scope file.

    Returns:
        list: Valid scope patterns.
    """

    with open(scope_file, "r") as file:
        patterns = [
            line.strip().lower()
            for line in file
            if line.strip()
        ]

    return patterns


def is_in_scope(domain, scope_patterns):
    """
    Check whether a domain matches an authorized scope pattern.
    """

    domain = domain.strip().lower()

    for pattern in scope_patterns:

        pattern = pattern.strip().lower()

        if fnmatch(domain, pattern):
            return True

        if domain == pattern:
            return True

    return False


def run_scopeguard(subdomains, scope_file):
    """
    Filter subdomains against the authorized scope.

    Args:
        subdomains (list): Discovered subdomains.
        scope_file (str): Path to scope file.

    Returns:
        tuple: (in_scope, out_of_scope)
    """

    scope_patterns = read_scope(scope_file)

    in_scope = []
    out_of_scope = []

    for domain in subdomains:

        domain = domain.strip()

        if not domain:
            continue

        if is_in_scope(domain, scope_patterns):
            in_scope.append(domain)
        else:
            out_of_scope.append(domain)

    return in_scope, out_of_scope