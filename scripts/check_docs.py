# SPDX-License-Identifier: LicenseRef-MITNC-1.0
# Copyright (c) 2026 Vice Audio
"""Check the public profile, policy references and support routes offline."""
from hashlib import sha256
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
base = "https://github.com/Vice-Audio/.github/"
profile = (root / "profile/README.md").read_text("utf-8")
if re.search(r"[가-힣ㄱ-ㅎㅏ-ㅣ]", profile):
    raise SystemExit("Use English for the organization profile.")
license_file = root / "LICENSE"
if (license_file.is_symlink() or not license_file.is_file()
        or sha256(license_file.read_bytes()).hexdigest() != "5037f2d5f8e9a80cc250380f1c68d357e540ef80fd38973fc5113e858fc73411"):
    raise SystemExit("Restore the complete approved MITNC-1.0 notice.")
if "[MITNC-1.0](LICENSE)" not in (root / "README.md").read_text("utf-8"):
    raise SystemExit("Link the repository license from the README.")
if base + "blob/main/LICENSE)" not in profile:
    raise SystemExit("Link the license from the organization profile.")
docs = ["SUPPORT.md", "SECURITY.md", "PUBLIC-POLICY.md", "CONTRIBUTING.md"]
for name in docs:
    body = (root / name).read_text("utf-8")
    if base + "blob/main/" + name not in profile:
        raise SystemExit(f"Missing profile link to {name}")
    sections = re.split(r"(?m)^## (?=[가-힣])", body, maxsplit=1)
    if (len(sections) != 2 or re.search(r"[가-힣]", sections[0])
            or not re.match(r"# [A-Za-z]", sections[0])
            or not re.search(r"(?m)^[A-Z][a-z]+ ", sections[0])
            or not re.search(r"\n\n[^\n]*[가-힣]", sections[1])):
        raise SystemExit(f"Place the full English section before the Korean translation in {name}")
    if name == "PUBLIC-POLICY.md":
        for section in [profile, *sections]:
            for term in ["MITNC-1.0", "v0.1.0-rc.2", "AGPL-3.0-only", "v0.1.0-rc.1"]:
                if term not in section:
                    raise SystemExit(f"Missing library license or release version: {term}")
    links = [sorted(re.findall(r"\]\(([^)]+)\)", section)) for section in sections]
    if links[0] != links[1]:
        raise SystemExit(f"Provide the same destinations in both languages in {name}")
    for dest in re.findall(re.escape(base) + r"blob/main/([^\s)]+)", body):
        if not (root / dest).is_file():
            raise SystemExit(f"Broken link in {name}: {dest}")
for name, route in [("SUPPORT.md", "issues/new"), ("SECURITY.md", "security/advisories/new")]:
    if base + route not in (root / name).read_text("utf-8"):
        raise SystemExit(f"Missing report route in {name}")
print("Community document checks passed.")
