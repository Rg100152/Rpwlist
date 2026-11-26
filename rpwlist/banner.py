"""ASCII banner and boot animation for Rpwlist."""

from __future__ import annotations

import sys
import time

from colorama import Fore, Style, init

init(autoreset=True)

# Iconic Wifite/Recon-ng inspired multi-color banner with emblem + 3D block text.
BANNER_LINES = [
    (Fore.RED + Style.BRIGHT,    r"                 .---.         "),
    (Fore.RED + Style.BRIGHT,    r"                /_____\        ██████╗ ██████╗ ██╗    ██╗██╗     ██╗███████╗████████╗"),
    (Fore.YELLOW + Style.BRIGHT, r"                ( '.' )        ██╔══██╗██╔══██╗██║    ██║██║     ██║██╔════╝╚══██╔══╝"),
    (Fore.YELLOW + Style.BRIGHT, r"                 \_-_/_        ██████╔╝██████╔╝██║ █╗ ██║██║     ██║███████╗   ██║   "),
    (Fore.CYAN + Style.BRIGHT,   r"               .-'`'`'-.       ██╔══██╗██╔═══╝ ██║███╗██║██║     ██║╚════██║   ██║   "),
    (Fore.CYAN + Style.BRIGHT,   r"              /  /|\  \       ██║  ██║██║     ╚███╔███╔╝███████╗██║███████║   ██║   "),
    (Fore.GREEN + Style.BRIGHT,  r"             /__/_|_\__\      ╚═╝  ╚═╝╚═╝      ╚══╝╚══╝ ╚══════╝╚═╝╚══════╝   ╚═╝   "),
    (Fore.GREEN + Style.BRIGHT,  r"             \  \|/  /                [ Red-Team Wordlist & Password Engine ]"),
    (Fore.RED + Style.BRIGHT,    r"              `-.\|/.-'         _________"),
    (Fore.YELLOW + Style.BRIGHT, r"                `\|/'          /  _   _  \      .--[ CYBER-KEY SHIELD ]--."),
    (Fore.CYAN + Style.BRIGHT,   r"                  V           |  / \ / \  |     /  Recon-ng / Wifite Style "),
    (Fore.GREEN + Style.BRIGHT,  r"               [KEY]          |  \_/ \_/  |    /__________________________"),
    (Fore.RED + Style.BRIGHT,    r"                              \    (_)    /"),
    (Fore.YELLOW + Style.BRIGHT, r"                               '---------'"),
]

META_BOX = [
    (Fore.CYAN + Style.BRIGHT,   "╔══════════════════════════════════════════════════════════════════════╗"),
    (Fore.GREEN + Style.BRIGHT,  "║ [+] Tool    : Rpwlist v1.0 (Red-Team Wordlist & Password Engine)    ║"),
    (Fore.GREEN + Style.BRIGHT,  "║ [+] Author  : Raj Gautam                                             ║"),
    (Fore.GREEN + Style.BRIGHT,  "║ [+] GitHub  : https://github.com/Rg100152/Rpwlist                    ║"),
    (Fore.YELLOW + Style.BRIGHT, "║ [!] Warning : For Authorized Penetration Testing Only                ║"),
    (Fore.CYAN + Style.BRIGHT,   "╚══════════════════════════════════════════════════════════════════════╝"),
]

BOOT_CHECKS = [
    "[*] Loading CSPRNG Module...",
    "[*] Loading Leetspeak & Mutation Rules...",
]


def _write_line(text: str = "", color: str = "", stream=None) -> None:
    out = stream or sys.stderr
    out.write(color + text + Style.RESET_ALL + "\n")
    out.flush()


def _boot_check(message: str, animate: bool = True, stream=None) -> None:
    out = stream or sys.stderr
    prefix = Fore.CYAN + Style.BRIGHT
    ok = Fore.GREEN + Style.BRIGHT + "[OK]" + Style.RESET_ALL
    out.write(prefix + message + Style.RESET_ALL)
    out.flush()
    if animate:
        for _ in range(3):
            time.sleep(0.12)
            out.write(Fore.CYAN + "." + Style.RESET_ALL)
            out.flush()
        time.sleep(0.15)
    out.write(" " + ok + "\n")
    out.flush()


def show_banner(animate: bool = True) -> None:
    """Display the Rpwlist banner and Wifite-style boot animation."""
    reveal_delay = 0.035 if animate else 0

    _write_line()
    for color, line in BANNER_LINES:
        _write_line(line, color)
        if reveal_delay:
            time.sleep(reveal_delay)

    _write_line()
    for color, line in META_BOX:
        _write_line(line, color)
        if reveal_delay:
            time.sleep(reveal_delay)

    _write_line()
    for check in BOOT_CHECKS:
        _boot_check(check, animate=animate)

    if animate:
        time.sleep(0.15)
    _write_line(Fore.GREEN + Style.BRIGHT + "[+] Rpwlist Engine Ready." + Style.RESET_ALL)
    _write_line()
