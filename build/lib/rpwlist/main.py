"""Command-line interface for Rpwlist."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from colorama import Fore, Style, init

from . import __version__
from .banner import show_banner
from .engine import generate_random_passwords, generate_wordlist

init(autoreset=True)


def _parse_csv_args(values: list[str] | None) -> list[str]:
    """Parse arguments that may be space-separated or comma-separated."""
    if not values:
        return []
    items: list[str] = []
    for value in values:
        items.extend(part.strip() for part in value.split(",") if part.strip())
    return items


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rpwlist",
        description="Rpwlist - Red-Team & Pen-Testing Password List Generator by Raj Gautam.",
        epilog=(
            "Examples:\n"
            "  rpwlist -m random -l 16 -c 10\n"
            "  rpwlist -m wordlist -k admin raj -y 2024 2025 -o wordlist.txt\n"
            "  rpwlist -m random -l 20 -c 5 --no-banner"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-m",
        "--mode",
        choices=["random", "wordlist"],
        required=True,
        help="Generation mode: 'random' for secure passwords, 'wordlist' for targeted wordlists.",
    )
    parser.add_argument("-l", "--length", type=int, default=12, help="Password length for random mode (default: 12).")
    parser.add_argument("-c", "--count", type=int, default=10, help="Number of passwords/lines to generate in random mode (default: 10).")
    parser.add_argument(
        "-k",
        "--keywords",
        nargs="+",
        help="Keywords for wordlist mode (space- or comma-separated).",
    )
    parser.add_argument(
        "-y",
        "--years",
        nargs="+",
        help="Target years for wordlist mode (space- or comma-separated).",
    )
    parser.add_argument("--no-leet", action="store_true", help="Disable leetspeak mutations in wordlist mode.")
    parser.add_argument("--no-special", action="store_true", help="Exclude special characters in random mode.")
    parser.add_argument("--no-banner", action="store_true", help="Skip banner and startup animation (useful when piping output).")
    parser.add_argument("-o", "--output", help="Output file path. If omitted, results are printed to stdout.")
    parser.add_argument("-v", "--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def _write_output(lines: list[str], output_path: str | None) -> None:
    """Write generated lines to a file or stdout."""
    if output_path:
        path = Path(output_path).expanduser().resolve()
        if path.parent and not path.parent.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        sys.stderr.write(Fore.GREEN + Style.BRIGHT + f"[+] Saved {len(lines)} entries to: {path}" + Style.RESET_ALL + "\n")
        return

    try:
        for line in lines:
            sys.stdout.write(line + "\n")
        sys.stdout.flush()
    except BrokenPipeError:
        # Allow clean piping: rpwlist ... --no-banner | head
        try:
            sys.stdout.close()
        finally:
            pass


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.no_banner:
        show_banner(animate=True)

    try:
        if args.mode == "random":
            sys.stderr.write(Fore.CYAN + Style.BRIGHT + "[*] Generating secure random passwords..." + Style.RESET_ALL + "\n")
            lines = generate_random_passwords(
                length=args.length,
                count=args.count,
                include_special=not args.no_special,
            )
        else:
            keywords = _parse_csv_args(args.keywords)
            years = _parse_csv_args(args.years)
            if not keywords:
                parser.error("wordlist mode requires at least one keyword via -k/--keywords.")
            sys.stderr.write(Fore.CYAN + Style.BRIGHT + "[*] Building targeted wordlist..." + Style.RESET_ALL + "\n")
            lines = generate_wordlist(keywords=keywords, years=years, include_leet=not args.no_leet)

        _write_output(lines, args.output)
        if not args.output:
            sys.stderr.write(Fore.GREEN + Style.BRIGHT + f"[+] Generated {len(lines)} entries." + Style.RESET_ALL + "\n")
        return 0
    except BrokenPipeError:
        try:
            sys.stdout.close()
        finally:
            return 0
    except ValueError as exc:
        sys.stderr.write(Fore.RED + Style.BRIGHT + f"[!] Error: {exc}" + Style.RESET_ALL + "\n")
        return 1
    except KeyboardInterrupt:
        sys.stderr.write(Fore.YELLOW + Style.BRIGHT + "\n[!] Interrupted by user." + Style.RESET_ALL + "\n")
        return 130
    except OSError as exc:
        sys.stderr.write(Fore.RED + Style.BRIGHT + f"[!] File error: {exc}" + Style.RESET_ALL + "\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
