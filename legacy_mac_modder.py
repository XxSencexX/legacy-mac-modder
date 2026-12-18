#!/usr/bin/env python3
"""Legacy Mac Modder: compatibility-aware helpers for 2004-2011 Macs.

This tool does not patch Apple or Discord binaries. It detects the running OS,
recommends the newest known compatible versions, and opens official download
pages/URLs so the user remains in control of installation.
"""

from __future__ import annotations

import argparse
import json
import platform
import subprocess
import sys
import webbrowser
from dataclasses import dataclass
from pathlib import Path


CATALOG = [
    {"family": "Mac OS X", "min": (10, 4), "max": (10, 5), "safari": "Safari 4.1.3", "safari_url": "https://support.apple.com/en-us/106382", "discord": None, "discord_url": "https://discord.com/app", "note": "Use Discord Web only if your browser can load it; this OS is outside current desktop support."},
    {"family": "Mac OS X", "min": (10, 6), "max": (10, 6), "safari": "Safari 5.1.10", "safari_url": "https://support.apple.com/en-us/106382", "discord": None, "discord_url": "https://discord.com/app", "note": "Safari 5.1.10 is the Apple-documented endpoint for 10.6.8. Discord desktop is not supported; try Discord Web with a compatible legacy browser."},
    {"family": "OS X", "min": (10, 7), "max": (10, 8), "safari": "Safari 6.1.6", "safari_url": "https://support.apple.com/106382", "discord": None, "discord_url": "https://discord.com/app", "note": "No current Discord desktop build is supported on these systems; Discord Web may be limited."},
    {"family": "OS X", "min": (10, 9), "max": (10, 9), "safari": "Safari 9.1.3", "safari_url": "https://support.apple.com/en-tm/103420", "discord": None, "discord_url": "https://discord.com/app", "note": "Safari 9.1.3 is the documented Apple security release for Mavericks/Yosemite-era systems. Use Discord Web."},
    {"family": "OS X", "min": (10, 10), "max": (10, 11), "safari": "Safari 9.1.3", "safari_url": "https://support.apple.com/en-tm/103420", "discord": None, "discord_url": "https://discord.com/app", "note": "Discord's older help page listed 10.11 as a minimum in 2021, but current desktop support is no longer available. Use Discord Web."},
    {"family": "macOS", "min": (10, 12), "max": (10, 12), "safari": "Safari 10.1.2", "safari_url": "https://support.apple.com/HT204098", "discord": None, "discord_url": "https://discord.com/app", "note": "Discord desktop is no longer supported on this OS; use Discord Web if your browser works."},
    {"family": "macOS", "min": (10, 13), "max": (10, 14), "safari": "Safari 13.1.2", "safari_url": "https://support.apple.com/HT210722", "discord": "Discord 0.0.297", "discord_url": "https://dl.discordapp.net/apps/osx/0.0.297/Discord.dmg", "note": "Last known Discord build from Discord's download host for High Sierra/Mojave; no longer supported or updated."},
    {"family": "macOS", "min": (10, 15), "max": (10, 15), "safari": "Safari 15.6.1", "safari_url": "https://support.apple.com/HT213264", "discord": "Discord 0.0.336", "discord_url": "https://dl.discordapp.net/apps/osx/0.0.336/Discord.dmg", "note": "Last known Discord build for Catalina; no longer supported or updated."},
]


@dataclass(frozen=True)
class Recommendation:
    os_version: tuple[int, int]
    safari: str
    safari_url: str
    discord: str | None
    discord_url: str
    note: str


def parse_version(value: str) -> tuple[int, int]:
    parts = value.strip().split(".")
    try:
        return int(parts[0]), int(parts[1] if len(parts) > 1 else 0)
    except (ValueError, IndexError):
        raise ValueError(f"Invalid macOS version: {value}")


def get_macos_version() -> tuple[int, int]:
    if sys.platform != "darwin":
        raise RuntimeError("automatic detection only works on macOS; pass --macos-version")
    raw = subprocess.check_output(["sw_vers", "-productVersion"], text=True).strip()
    return parse_version(raw)


def recommend(version: tuple[int, int]) -> Recommendation:
    for row in CATALOG:
        if row["min"] <= version <= row["max"]:
            return Recommendation(version, row["safari"], row["safari_url"], row["discord"], row["discord_url"], row["note"])
    if version >= (11, 0):
        return Recommendation(version, "Safari included with macOS", "https://support.apple.com/macos", "Use current Discord for your macOS", "https://discord.com/download", "This Mac is newer than the 2004-2011 target range; use the vendor's current installers.")
    return Recommendation(version, "No catalog match", "https://support.apple.com/downloads", None, "https://discord.com/app", "This OS is older than the catalog. Verify every download manually before installing.")


def print_recommendation(rec: Recommendation) -> None:
    version = ".".join(map(str, rec.os_version))
    print(f"Legacy Mac Modder — macOS {version}")
    print("=" * 34)
    print(f"Safari : {rec.safari}")
    print(f"        {rec.safari_url}")
    if rec.discord:
        print(f"Discord: {rec.discord}")
        print(f"        {rec.discord_url}")
    else:
        print("Discord: Discord Web (no supported native desktop build in this catalog)")
        print(f"        {rec.discord_url}")
    print(f"Note   : {rec.note}")


def open_url(url: str) -> None:
    print(f"Opening: {url}")
    if not webbrowser.open(url):
        print("Could not open a browser automatically; copy the URL above.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Compatibility-aware modding helper for legacy Intel Macs")
    parser.add_argument("command", choices=("status", "json", "open-safari", "open-discord"), nargs="?", default="status")
    parser.add_argument("--macos-version", help="Override detection, e.g. 10.11.6")
    args = parser.parse_args()
    try:
        version = parse_version(args.macos_version) if args.macos_version else get_macos_version()
        rec = recommend(version)
    except (RuntimeError, ValueError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))
        return 2
    if args.command == "status":
        print_recommendation(rec)
    elif args.command == "json":
        print(json.dumps(rec.__dict__, indent=2))
    elif args.command == "open-safari":
        open_url(rec.safari_url)
    elif args.command == "open-discord":
        open_url(rec.discord_url)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

