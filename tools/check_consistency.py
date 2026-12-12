#!/usr/bin/env python3
"""Fails when the published Workshop's versions disagree, or when the latest release's
ZIP is missing or carries a different version. Standard library only."""
import io, json, os, pathlib, re, sys, urllib.request, zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
P = ROOT / "plugins" / "storyengine-workshop"
S = P / "skills" / "storyengine-workshop"
REPO = os.environ.get("GITHUB_REPOSITORY", "scenariodna/analyzing-trends-skills")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ASSET = "storyengine-workshop-claude.zip"
fails = []

plugin = json.loads((P / ".claude-plugin" / "plugin.json").read_text())["version"]
release = json.loads((S / "release.json").read_text())["version"]
m = re.search(r'version:\s*"([^"]+)"', (S / "SKILL.md").read_text())
skill = m.group(1) if m else None
print(f"plugin.json {plugin} | release.json {release} | SKILL.md {skill}")
if len({plugin, release, skill}) != 1:
    fails.append("plugin.json, release.json and SKILL.md disagree")
if re.search(r"-(rc|beta)", plugin):
    fails.append(f"a test version ({plugin}) is published")

def get(url, accept="application/vnd.github+json"):
    req = urllib.request.Request(url, headers={"Accept": accept, **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {})})
    return urllib.request.urlopen(req, timeout=60).read()

latest = json.loads(get(f"https://api.github.com/repos/{REPO}/releases/latest"))
names = [a["name"] for a in latest.get("assets", [])]
print(f"latest release {latest.get('tag_name')} assets {names}")
asset = next((a for a in latest.get("assets", []) if a["name"] == ASSET), None)
if not asset:
    fails.append(f"latest release has no {ASSET}; the /atskills download button would break")
else:
    data = get(asset["url"], accept="application/octet-stream")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        bad = z.testzip()
        if bad:
            fails.append(f"{ASSET} is corrupt at {bad}")
        rel = json.loads(z.read("storyengine-workshop/release.json"))["version"]
    print(f"{ASSET} carries {rel}")
    if rel != plugin:
        fails.append(f"ZIP carries {rel} but the marketplace has {plugin}")

if fails:
    print("\nINCONSISTENT:\n- " + "\n- ".join(fails))
    sys.exit(1)
print("\nCONSISTENT")
