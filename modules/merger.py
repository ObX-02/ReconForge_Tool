"""
merger.py

Merge and deduplicate reconnaissance results.
"""


def merge_results(*lists):
    """
    Merge multiple result lists and remove duplicates.

    Args:
        *lists: Multiple lists containing subdomains.

    Returns:
        list: Unique sorted subdomains.
    """

    merged = set()

    for result_list in lists:
        merged.update(result_list)

    return sorted(merged)