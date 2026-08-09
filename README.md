# ReconForge

**ReconForge v1.0.0 — Passive Reconnaissance Framework**

ReconForge is a modular reconnaissance framework designed to automate the early stages of authorized security testing.

It combines multiple passive reconnaissance tools, removes duplicate results, filters discovered assets against an authorized scope, checks live in-scope hosts, and generates a JSON reconnaissance report.

> **For authorized security testing and educational use only.**

---

## Version

**Current Version:** `2.0.0`

### Roadmap

| Version | Purpose                |
| ------- | ---------------------- |
| **1.0** | ScopeGuard             |
| **2.0** | Passive Reconnaissance |
| **3.0** | Web Recon              |
| **4.0** | Asset Discovery        |
| **5.0** | Active Recon           |
| **6.0** | Framework              |

---

## Features

### Passive Subdomain Enumeration

ReconForge currently integrates:

* **Subfinder**
* **Assetfinder**

Results from both tools are collected automatically.

### Result Merging

Results from different reconnaissance sources are merged and deduplicated.

### Scope Filtering

Discovered assets are checked against the authorized scope defined in `scope.txt`.

Results are separated into:

* In-scope assets
* Out-of-scope assets

### Live Host Detection

Only **in-scope** assets are checked for HTTP/HTTPS availability.

Out-of-scope assets are not sent to the live checker.

### JSON Reporting

A final reconnaissance report is generated containing:

* Target domain
* Subfinder result count
* Assetfinder result count
* Unique subdomain count
* In-scope count
* Out-of-scope count
* Live in-scope host count

---

## Workflow

```text
                    Target Domain
                         |
              +----------+----------+
              |                     |
              v                     v
          Subfinder            Assetfinder
              |                     |
              +----------+----------+
                         |
                         v
                   Merge Results
                         |
                         v
                    ScopeGuard
                    /        \
                   /          \
                  v            v
             In-Scope      Out-of-Scope
                 |
                 v
             Live Checker
                 |
                 v
          Live In-Scope Hosts
                 |
                 v
           JSON Report
```

---

## Project Structure

```text
ReconForge/
│
├── cli.py
├── config.py
├── reconforge.py
├── ui.py
├── README.md
├── requirements.txt
│
├── modules/
│   ├── __init__.py
│   ├── assetfinder.py
│   ├── live_checker.py
│   ├── merger.py
│   ├── report.py
│   ├── scopeguard.py
│   ├── subfinder.py
│   └── tool_runner.py
│
├── output/
│
└── wordlists/
```

---

## Requirements

ReconForge requires:

* Python 3
* Go
* Subfinder
* Assetfinder
* Python `requests`
* Python `rich`

The external reconnaissance tools must be available in the system `PATH`.

Check the tools with:

```bash
subfinder -version
assetfinder -h
go version
```

---

## Installation

Clone the project:

```bash
git clone <repository-url>
cd ReconForge
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Make sure Subfinder and Assetfinder are installed and available through `PATH`.

---

## Scope Configuration

Create or edit:

```text
scope.txt
```

Example:

```text
example.com
```

The scope file should contain only domains that you are explicitly authorized to test.

ReconForge uses this file to determine which discovered assets are in scope.

---

## Usage

Run ReconForge against a target:

```bash
python reconforge.py -d example.com
```

The reconnaissance pipeline will:

1. Run Subfinder.
2. Run Assetfinder.
3. Merge and deduplicate results.
4. Filter results using `scope.txt`.
5. Save in-scope and out-of-scope assets.
6. Check live in-scope hosts.
7. Generate the final JSON report.

---

## Output Files

ReconForge stores generated results in the `output/` directory.

```text
output/
├── subfinder.txt
├── assetfinder.txt
├── merged-subdomains.txt
├── in-scope.txt
├── out-of-scope.txt
├── live-subdomains.txt
└── report.json
```

### `subfinder.txt`

Subdomains discovered by Subfinder.

### `assetfinder.txt`

Assets discovered by Assetfinder.

### `merged-subdomains.txt`

Unique results after combining the reconnaissance sources.

### `in-scope.txt`

Assets matching the authorized scope.

### `out-of-scope.txt`

Discovered assets that do not match the authorized scope.

### `live-subdomains.txt`

Live hosts found from the in-scope assets.

### `report.json`

Final reconnaissance summary.

Example:

```json
{
    "target": "example.com",
    "subfinder_results": 40139,
    "assetfinder_results": 22,
    "unique_subdomains": 40144,
    "in_scope": 1,
    "out_of_scope": 40143,
    "live_in_scope": 1
}
```

---

## Safety and Authorization

ReconForge is intended for:

* Authorized penetration testing
* Bug bounty programs where the target is explicitly in scope
* Security research in controlled environments
* Educational laboratories

Do not use ReconForge against systems or domains without authorization.

Always verify the target's scope and testing rules before running reconnaissance.

---

## Version 2.0 Status

The following Version 2 components are currently implemented:

* [x] CLI argument handling
* [x] Subfinder integration
* [x] Assetfinder integration
* [x] Result merging
* [x] Duplicate removal
* [x] ScopeGuard integration
* [x] In-scope output
* [x] Out-of-scope output
* [x] Live host detection
* [x] JSON report generation

---

## Future Development

### Version 3.0 — Web Recon

The next version will focus on reconnaissance of live, authorized web assets.

Planned capabilities include:

```text
Live Host
    |
    v
HTTP/HTTPS Probing
    |
    +--> Status Code
    +--> Page Title
    +--> Headers
    +--> Redirects
    +--> Content Type
    +--> Technology Indicators
    |
    v
Web Recon Report
```

Future versions will expand ReconForge into a more complete modular reconnaissance framework.

---

## License

This project is intended for educational and authorized security-testing purposes.
