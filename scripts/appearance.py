#!/usr/bin/env python3
"""Deploy the macOS iTerm2 profile and Cursor editor appearance."""
import argparse
import json
from pathlib import Path
import plistlib
import re
import shutil
import subprocess
import sys
from tempfile import NamedTemporaryFile
from time import time_ns
from uuid import uuid4


DOMAIN = "com.googlecode.iterm2"
CONFIG = Path(__file__).resolve().parents[1] / "config" / "appearance"


def iterm_profiles(preferences, appearance):
    guid = preferences.get("Default Bookmark Guid")
    profiles = preferences.get("New Bookmarks", [])
    if not profiles:
        profile = {"Guid": guid or str(uuid4()), "Name": "Default", "Default Bookmark": "Yes"}
        return [{**profile, **appearance}]
    default = next((profile for profile in profiles if profile.get("Guid") == guid), profiles[0])
    return [{**profile, **appearance} if profile is default else profile for profile in profiles]


def deploy_iterm(appearance, dry_run):
    result = subprocess.run(["defaults", "export", DOMAIN, "-"], capture_output=True)
    if result.returncode and b"not found" not in result.stderr.lower() and b"does not exist" not in result.stderr.lower():
        result.check_returncode()
    preferences = plistlib.loads(result.stdout) if result.returncode == 0 else {}
    profiles = iterm_profiles(preferences, appearance)
    old_guid = preferences.get("Default Bookmark Guid")
    guid = next((profile["Guid"] for profile in profiles if profile["Guid"] == old_guid),
                profiles[0]["Guid"])
    profiles_changed = profiles != preferences.get("New Bookmarks")
    if dry_run or (not profiles_changed and guid == old_guid):
        return
    if preferences:
        backups = Path.home() / "Library/Application Support/iTerm2/AppearanceBackups"
        backups.mkdir(mode=0o700, exist_ok=True, parents=True)
        with NamedTemporaryFile(dir=backups, prefix="iterm2-", suffix=".plist", delete=False) as backup:
            plistlib.dump(preferences, backup, fmt=plistlib.FMT_BINARY)
    if profiles_changed:
        subprocess.run(["defaults", "write", DOMAIN, "New Bookmarks",
                        plistlib.dumps(profiles).decode()], check=True)
    if guid != old_guid:
        subprocess.run(["defaults", "write", DOMAIN, "Default Bookmark Guid",
                        "-string", guid], check=True)
    verified = plistlib.loads(subprocess.check_output(["defaults", "export", DOMAIN, "-"]))
    if verified.get("New Bookmarks") != profiles or verified.get("Default Bookmark Guid") != guid:
        raise RuntimeError("iTerm2 profiles could not be verified")


def read_settings(text):
    # Capture JSON strings whole so URLs and comment-like text inside them survive.
    tokens = re.compile(r'"(?:\\.|[^"\\])*"|//[^\r\n]*|/\*[\s\S]*?\*/')
    stripped = tokens.sub(lambda match: match[0] if match[0].startswith('"') else ' ', text)
    trailing = re.compile(r'"(?:\\.|[^"\\])*"|,(?=\s*[}\]])')
    return json.loads(trailing.sub(lambda match: match[0] if match[0].startswith('"') else '', stripped))


def cursor_settings(path, appearance, dry_run):
    before = read_settings(path.read_text(encoding="utf-8-sig")) if path.exists() else {}
    after = {**before, **appearance}
    colors = "workbench.colorCustomizations"
    if colors in appearance:
        after[colors] = {**before.get(colors, {}), **appearance[colors]}
    if dry_run or before == after:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        json.dump(after, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    try:
        if path.exists():
            shutil.copy2(path, path.with_name(f"{path.name}.bak.{time_ns()}"))
            shutil.copymode(path, temporary)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)
    if read_settings(path.read_text()) != after:
        raise RuntimeError("Cursor editor settings could not be verified")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if sys.platform != "darwin":
        print("  macOS appearance: skipped on this platform")
        return
    home = Path.home()
    support = home / "Library/Application Support"
    installed = [Path("/Applications"), home / "Applications"]
    if any((folder / "iTerm.app").is_dir() for folder in installed) or (support / "iTerm2").is_dir():
        print("  iTerm2: Menlo 14, dark default profile")
        deploy_iterm(plistlib.loads((CONFIG / "iterm2.plist").read_bytes()), args.dry_run)
    cursor = support / "Cursor"
    if cursor.is_dir() or any((folder / name).is_dir() for folder in installed
                              for name in ("Cursor.app", "Grok Build.app")):
        print("  Cursor / Grok Build: dark editor and matching terminal colors")
        cursor_settings(cursor / "User/settings.json",
                        json.loads((CONFIG / "cursor.json").read_text()), args.dry_run)


if __name__ == "__main__":
    main()
