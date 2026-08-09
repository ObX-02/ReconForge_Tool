"""
config.py

Global configuration for ReconForge.
"""

# ==========================================
# Application Information
# ==========================================

APP_NAME = "ReconForge"
VERSION = "2.0.0"

# ==========================================
# Directories
# ==========================================
# ==========================================
# Scope Settings
# ==========================================

SCOPE_FILE = "scope.txt"
OUTPUT_DIR = "output"
WORDLIST_DIR = "wordlists"

# ==========================================
# Output Files
# ==========================================

SUBFINDER_OUTPUT = f"{OUTPUT_DIR}/subfinder.txt"
ASSETFINDER_OUTPUT = f"{OUTPUT_DIR}/assetfinder.txt"
MERGED_OUTPUT = f"{OUTPUT_DIR}/merged-subdomains.txt"
IN_SCOPE_OUTPUT = f"{OUTPUT_DIR}/in-scope.txt"
OUT_OF_SCOPE_OUTPUT = f"{OUTPUT_DIR}/out-of-scope.txt"
LIVE_OUTPUT = f"{OUTPUT_DIR}/live-subdomains.txt"
REPORT_OUTPUT = f"{OUTPUT_DIR}/report.json"

# ==========================================
# Network Settings
# ==========================================

HTTP_TIMEOUT = 5

USER_AGENT = (
    "ReconForge/2.0 "
    "(Educational Project)"
)

# ==========================================
# External Tools
# ==========================================

SUBFINDER_BINARY = "subfinder"
ASSETFINDER_BINARY = "assetfinder"
