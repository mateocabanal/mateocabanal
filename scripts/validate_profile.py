#!/usr/bin/env python3
"""Validate profile output and ensure the approved header assets stay locked."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET


def header_hashes(root: Path) -> dict:
    headers = sorted((root / "assets").rglob("header*.svg"))
    if len(headers) != 4:
        raise ValueError(f"Expected four locked header SVGs, found {len(headers)}")
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in headers}


class AssetReferences(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "img" and attrs.get("src"):
            self.paths.append(attrs["src"])
            if not attrs.get("alt", "").strip():
                raise ValueError("README image lacks meaningful alt text")
        if tag == "source" and attrs.get("srcset"):
            self.paths.extend(entry.strip().split()[0] for entry in attrs["srcset"].split(","))


def validate(root: Path) -> None:
    snapshot = json.loads((root / "data/activity.json").read_text())
    if snapshot.get("schema_version") != 1 or type(snapshot.get("public_originals")) is not int:
        raise ValueError("Unexpected activity snapshot schema")
    if snapshot["public_originals"] < 0 or not isinstance(snapshot.get("recent_pushes"), list):
        raise ValueError("Invalid activity count or recent-push list")
    if len(snapshot["recent_pushes"]) > 3:
        raise ValueError("Activity snapshot should contain at most three recent pushes")
    for path in sorted((root / "assets").rglob("*.svg")):
        source = path.read_text()
        tree = ET.fromstring(source)
        ids = [node.get("id") for node in tree.iter() if node.get("id")]
        if len(ids) != len(set(ids)):
            raise ValueError(f"Duplicate SVG IDs in {path}")
        refs = re.findall(r"url\(\s*['\"]?([^)'\"]+)['\"]?\s*\)", source)
        for node in tree.iter():
            if node.tag.split("}")[-1] == "script":
                raise ValueError(f"Script found inside SVG {path}")
            refs.extend(value for key, value in node.attrib.items() if key.split("}")[-1] == "href")
        for ref in refs:
            if not ref.startswith("#") or ref[1:] not in ids:
                raise ValueError(f"External or unresolved SVG reference in {path}: {ref}")
    parser = AssetReferences()
    parser.feed((root / "README.md").read_text())
    if not parser.paths:
        raise ValueError("No profile images found in README")
    for source in parser.paths:
        url = urlsplit(source)
        if url.scheme or url.netloc:
            raise ValueError(f"Profile image should be a local asset: {source}")
        target = (root / unquote(url.path)).resolve()
        if not target.is_relative_to(root) or not target.is_file():
            raise ValueError(f"Missing or out-of-repository README asset: {source}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--save-header-hashes", type=Path)
    modes.add_argument("--check-header-hashes", type=Path)
    args = parser.parse_args()
    root = Path.cwd().resolve()
    actual = header_hashes(root)
    if args.save_header_hashes:
        args.save_header_hashes.write_text(json.dumps(actual, indent=2) + "\n")
        print("Saved hashes for four locked headers.")
        return
    if args.check_header_hashes:
        expected = json.loads(args.check_header_hashes.read_text())
        if actual != expected:
            raise ValueError("Locked header assets changed during profile generation")
    validate(root)
    suffix = "; locked headers are unchanged" if args.check_header_hashes else ""
    print(f"Profile SVGs, README assets, and activity snapshot are valid{suffix}.")


if __name__ == "__main__":
    main()
