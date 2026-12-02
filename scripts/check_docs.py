"""Check the public profile, policy references and support routes offline."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
base = "https://github.com/Vice-Audio/.github/"
profile = (root / "profile/README.md").read_text("utf-8")
if re.search(r"[가-힣ㄱ-ㅎㅏ-ㅣ]", profile):
    raise SystemExit("Use English for the organization profile.")
docs = ["SUPPORT.md", "SECURITY.md", "PUBLIC-POLICY.md", "CONTRIBUTING.md"]
for name in docs:
    body = (root / name).read_text("utf-8")
    if base + "blob/main/" + name not in profile:
        raise SystemExit(f"Missing profile link to {name}")
    if not re.search(r"[가-힣]", body) or not re.search(r"(?m)^[A-Z][a-z]+ ", body):
        raise SystemExit(f"Include Korean and English paragraphs in {name}")
    for dest in re.findall(re.escape(base) + r"blob/main/([^\s)]+)", body):
        if not (root / dest).is_file():
            raise SystemExit(f"Broken link in {name}: {dest}")
for name, route in [("SUPPORT.md", "issues/new"), ("SECURITY.md", "security/advisories/new")]:
    if base + route not in (root / name).read_text("utf-8"):
        raise SystemExit(f"Missing report route in {name}")
print("Community document checks passed.")
