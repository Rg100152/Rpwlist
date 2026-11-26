# Rpwlist

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-brightgreen)](https://github.com/Rg100152/Rpwlist)
[![License: MIT](https://img.shields.io/badge/License-MIT-red.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-1.0.0-cyan)](https://github.com/Rg100152/Rpwlist)

**Rpwlist** is a production-ready, cross-platform, open-source CLI tool for **Red-Team & Pen-Testing password and wordlist generation**. Inspired by classic Kali Linux tooling like Wifite and Recon-ng, it combines a hacker-style terminal experience with a practical CSPRNG password engine and targeted wordlist mutation engine.

> Developed by **Raj Gautam**  
> GitHub: [https://github.com/Rg100152/Rpwlist](https://github.com/Rg100152/Rpwlist)

## Banner

![Rpwlist Banner](assets/banner.png)

## ASCII Banner Preview

```text
                 .---.         
                /_____\        ██████╗ ██████╗ ██╗    ██╗██╗     ██╗███████╗████████╗
                ( '.' )        ██╔══██╗██╔══██╗██║    ██║██║     ██║██╔════╝╚══██╔══╝
                 \_-_/_        ██████╔╝██████╔╝██║ █╗ ██║██║     ██║███████╗   ██║   
               .-'`'`'-.       ██╔══██╗██╔═══╝ ██║███╗██║██║     ██║╚════██║   ██║   
              /  /|\  \       ██║  ██║██║     ╚███╔███╔╝███████╗██║███████║   ██║   
             /__/_|_\__\      ╚═╝  ╚═╝╚═╝      ╚══╝╚══╝ ╚══════╝╚═╝╚══════╝   ╚═╝   
             \  \|/  /                [ Red-Team Wordlist & Password Engine ]
              `-.\|/.-'         _________
                `\|/'          /  _   _  \      .--[ CYBER-KEY SHIELD ]--.
                  V           |  / \ / \  |     /  Recon-ng / Wifite Style 
               [KEY]          |  \_/ \_/  |    /__________________________
                              \    (_)    /
                               '---------'

╔══════════════════════════════════════════════════════════════════════╗
║ [+] Tool    : Rpwlist v1.0 (Red-Team Wordlist & Password Engine)    ║
║ [+] Author  : Raj Gautam                                             ║
║ [+] GitHub  : https://github.com/Rg100152/Rpwlist                    ║
║ [!] Warning : For Authorized Penetration Testing Only                ║
╚══════════════════════════════════════════════════════════════════════╝

[*] Loading CSPRNG Module... [OK]
[*] Loading Leetspeak & Mutation Rules... [OK]
[+] Rpwlist Engine Ready.
```

## Features

- **Classic Kali-style banner**: Multi-color Wifite/Recon-ng inspired ASCII banner with cyber-key/shield emblem and boot status checks.
- **Cross-platform**: Runs cleanly on **Windows, macOS, and Linux** (Colorama-powered ANSI rendering, UTF-8 file handling).
- **Mode 1 - Random (CSPRNG)**: Generates cryptographically secure passwords using Python's `secrets` module.
- **Mode 2 - Wordlist**: Builds targeted pen-testing wordlists from keywords, years, common affixes, case variations, and leetspeak mutations.
- **Leetspeak mutations**: `a->@`, `e->3`, `i->1`, `o->0`, `s->$`, `t->7` (disable with `--no-leet`).
- **Pipe-friendly**: `--no-banner` disables animation for clean piping into tools like Hashcat, Hydra, John, etc.
- **Wifite-style status tags**: Clear `[+]`, `[*]`, `[!]` console messages.

## Project Structure

```text
Rpwlist/
├── rpwlist/
│   ├── __init__.py
│   ├── banner.py
│   ├── engine.py
│   └── main.py
├── setup.py
├── pyproject.toml
├── requirements.txt
├── README.md
└── LICENSE
```

## Installation

### Prerequisites

- Python **3.8+**
- `pip` (or `pipx`)

### Linux / macOS

```bash
# Option 1: Install directly from GitHub (pip)
python3 -m pip install --upgrade pip
python3 -m pip install git+https://github.com/Rg100152/Rpwlist.git

# Option 2: Install with pipx (recommended for CLI tools)
python3 -m pip install --user pipx
python3 -m pipx ensurepath
pipx install git+https://github.com/Rg100152/Rpwlist.git
```

### Windows (PowerShell / CMD)

```powershell
# Option 1: Install directly from GitHub (pip)
py -m pip install --upgrade pip
py -m pip install git+https://github.com/Rg100152/Rpwlist.git

# Option 2: Install with pipx
py -m pip install --user pipx
py -m pipx ensurepath
pipx install git+https://github.com/Rg100152/Rpwlist.git
```

> After installation, restart your terminal if the `rpwlist` command is not immediately found.

### Install from Source (All Platforms)

```bash
git clone https://github.com/Rg100152/Rpwlist.git
cd Rpwlist
python -m pip install --upgrade pip
python -m pip install .
```

## Usage

### Command-Line Options

| Flag | Description |
|------|-------------|
| `-m, --mode` | Generation mode: `random` or `wordlist` (**required**) |
| `-l, --length` | Password length for random mode (default: `12`) |
| `-c, --count` | Number of passwords in random mode (default: `10`) |
| `-k, --keywords` | Keywords for wordlist mode (space- or comma-separated) |
| `-y, --years` | Target years for wordlist mode (space- or comma-separated) |
| `--no-leet` | Disable leetspeak mutations in wordlist mode |
| `--no-special` | Exclude special characters in random mode |
| `--no-banner` | Skip banner and startup animation (recommended for piping) |
| `-o, --output` | Write output to a UTF-8 file |
| `-v, --version` | Show version and exit |
| `-h, --help` | Show help message and exit |

## Usage Preview

![Rpwlist Usage](assets/usage.png)

## Examples

### Generate Secure Random Passwords

```bash
rpwlist -m random -l 16 -c 10
```

### Generate Random Passwords Without Special Characters

```bash
rpwlist -m random -l 14 -c 8 --no-special
```

### Generate a Targeted Wordlist

```bash
rpwlist -m wordlist -k admin raj -y 2024 2025
```

### Save Wordlist to File

```bash
rpwlist -m wordlist -k company admin -y 2025 2026 -o wordlist.txt
```

### Disable Leetspeak Mutations

```bash
rpwlist -m wordlist -k target -y 2026 --no-leet -o clean_wordlist.txt
```

### Pipe into Hashcat (No Banner)

```bash
rpwlist -m wordlist -k admin corp -y 2025 2026 --no-banner | hashcat -m 0 hashes.txt -a 0
```

### Pipe into Hydra (No Banner)

```bash
rpwlist -m wordlist -k admin -y 2026 --no-banner > /tmp/targets.txt
hydra -l admin -P /tmp/targets.txt ssh://192.168.1.10
```

## Wordlist Generation Logic

In `wordlist` mode, Rpwlist combines:

- **Keywords** from `-k/--keywords`
- **Target years** from `-y/--years`
- **Common pen-test affixes/prefixes**: `!`, `@`, `#`, `$`, `123`, `1234`, `12345`, `01`, `_admin`, `admin`, and year-based variants
- **Case variations**: lowercase, uppercase, capitalize, title, toggle-case
- **Leetspeak mutations**: `a->@`, `e->3`, `i->1`, `o->0`, `s->$`, `t->7`
- **Keyword combinations**: pairwise keyword combinations with common separators

## Ethical / Authorized Pen-Testing Legal Disclaimer

**Rpwlist is intended strictly for authorized security testing, educational use, red-team exercises, password auditing, and research on systems you own or have explicit written permission to test.**

By using this tool, you agree that:

- You will **not** use Rpwlist for unauthorized access, malicious activity, or any illegal purpose.
- You are solely responsible for complying with all applicable local, state, national, and international laws and regulations.
- The author, **Raj Gautam**, and contributors assume **no liability** for misuse, damage, data loss, or legal consequences resulting from the use of this tool.

**Always obtain proper authorization before performing any penetration test.**

## License

This project is licensed under the [MIT License](LICENSE).

## Author

**Raj Gautam**  
GitHub: [https://github.com/Rg100152/Rpwlist](https://github.com/Rg100152/Rpwlist)
