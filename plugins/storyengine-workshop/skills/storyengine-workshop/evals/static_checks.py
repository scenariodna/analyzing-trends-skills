#!/usr/bin/env python3
"""Static instruction checks for the package. Run from the package root or anywhere:

    python3 evals/static_checks.py

These read the instruction files; they do not run Claude. They catch contract drift
(menu wording, course question, geometry, registry), contradictions this release
resolved, broken reference paths, version mismatches and stale manifest hashes.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

MENU = [
    "**A. Workshop Primer**",
    "**B. Structured Foresight**",
    "**C. Language & Meaning**",
    "**D. Narrative Systems**",
    "**E. Speculative Futures**",
    "**F. Help me develop my project idea**",
]
OPENING = "**Welcome to StoryEngine Workshop.** Choose where to start, or tell me what you are working on. You can also paste a StoryEngine response and I will pick it up from there."
RUN_PASTE = [
    "Reply **run** and I will open StoryEngine in your browser, run this prompt once, and bring the response back here.",
    "Reply **paste** to run it yourself.",
]
RETIRED = ["Expand the evidence with recent news and social signals", "Receive Instructor guidance on the evidence",
           "Where are you in the course?", "Help me focus and develop my project idea", "menu gate", "(Module 1)"]
REGISTRY = ["Primer (Cultural Intelligence Primer)", "Structured Foresight Workshop",
            "Language & Meaning Workshop", "Narrative Systems Workshop", "Speculative Futures Workshop"]
GEOMETRY = [
    "TL Residual, TR Dominant, BL Disruptive, BR Emergent",
    "left Analytic, right Expressive; top Static, bottom Progressive",
    "Disruptive Rebel, Sage, Magician; Emergent Explorer, Creator, Jester; Dominant Hero, Lover, Innocent; Residual Caregiver, Ruler, Everyman",
    "Everyman-Rebel, Ruler-Sage, Caregiver-Magician, Hero-Jester, Lover-Creator, Innocent-Explorer",
    "TL Open / Arena, TR Blindspot, BL Hidden / Facade, BR Unknown",
    "TL S1, TR S2, BL not-S2, BR not-S1",
]
# phrases that must not appear as live instructions anywhere in the package
BANNED = {
    "Never frame it as the reading being wrong": "challenge discipline revised in 2.5.3",
    "Signal gap: no material evidence found": "old renderer default",
    "Before showing a map with an empty cell": "2.5.1 search-every-cell rule",
    "An empty quadrant is a finding": "old geometry-standard line",
    "Generate a 16:9 visual narrative infographic": "2.5.3 menu E; E is now the research notebook",
    "One package serves Claude and ChatGPT": "this is the Claude branch; ChatGPT 2.2.3 is separate",
    "every E reply a reading guide": "2.5.3 E contract",
}


def text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def main() -> None:
    fails: list[str] = []
    skill = text("SKILL.md")
    paths = text("references/paths.md")

    n = len(skill.splitlines())
    if n >= 500:
        fails.append(f"SKILL.md has {n} lines; the core should stay under 500")

    for line in MENU:
        if skill.count(line) != 1:
            fails.append(f"menu line not exactly once in SKILL.md: {line[:40]}")
    pos = [skill.index(line) for line in MENU if line in skill]
    if pos != sorted(pos):
        fails.append("menu lines out of order")
    if OPENING not in skill:
        fails.append("opening screen sentence changed")
    for line in RUN_PASTE:
        if line not in skill:
            fails.append(f"run-or-paste sentence missing from SKILL.md: {line[:40]}")
    if "**Your turn**" not in skill or "nothing follows it" not in skill:
        fails.append("SKILL.md does not define the Your turn block")
    for p in [ROOT / "SKILL.md"] + sorted((ROOT / "references").rglob("*.md")):
        if p.name in {"release-notes.md", "provenance.md"}:
            continue
        body = p.read_text(encoding="utf-8")
        for r in RETIRED:
            if r in body:
                fails.append(f"{p.relative_to(ROOT)} still contains retired navigation: {r}")
    for a in REGISTRY:
        if a not in skill:
            fails.append(f"registry assistant missing: {a}")
    for g in GEOMETRY:
        if g not in skill:
            fails.append(f"geometry string missing from SKILL.md: {g}")

    # sibling coach named by its installed identity, never the retired names
    for p in [ROOT / "SKILL.md"] + sorted((ROOT / "references").rglob("*.md")):
        if p.name in {"release-notes.md", "provenance.md"}:
            continue
        body = p.read_text(encoding="utf-8")
        if re.search(r"develop-final-futures-project(?!-visual)", body):
            fails.append(f"{p.relative_to(ROOT)} names the coach without -visual")
    # E is the notebook; plates stay available on request; page 7 stays visual
    for must in ("references/research-notebook.md", "does not require a lesson first",
                 "Plates on request", "page 7) stays a visual page"):
        if must not in skill:
            fails.append(f"SKILL.md is missing: {must}")
    nb = text("references/research-notebook.md")
    for must in ("Google Docs", "does not count", "Never invent a Google Docs link",
                 "change only the sections they name", "A student name is optional"):
        if must not in nb:
            fails.append(f"research-notebook.md is missing: {must}")

    # menu F: project coaching merged from the coach, with its own references
    project = ROOT / "references" / "project"
    for name in ("coach.md", "stages.md", "course-brief-and-template.md", "presentation.md",
                 "analysis-discipline.md", "methods-and-assessment.md", "storyengine-in-the-project.md",
                 "project-notebook.md", "source-documents/final-project-template-spring-2026.pdf",
                 "source-documents/final-project-briefs-analyzing-trends-fall-2026.pdf"):
        if not (project / name).exists():
            fails.append(f"references/project/{name} is missing")
    for pf in sorted(project.glob("*.md")):
        body = pf.read_text(encoding="utf-8")
        if re.search(r"\bA-G\b|menu G\b|\bPath [A-G]\b", body):
            fails.append(f"{pf.relative_to(ROOT)} still uses the coach's A-G letters")
        for ref in sorted(set(re.findall(r"`((?:\.\./)?[a-z0-9-]+(?:/[a-z0-9-]+)*\.md)`", body))):
            if not (pf.parent / ref).resolve().exists():
                fails.append(f"{pf.relative_to(ROOT)} points to missing {ref}")
    coach = text("references/project/coach.md")
    for must in ("Recommended run in **B. Structured Foresight**", "Your turn", "Stages 3 to 6 are never run inside F", "goes straight to F"):
        if must not in coach:
            fails.append(f"project/coach.md is missing: {must}")
    reg = text("references/workshop-registry.md")
    for must in ("**Your StoryEngine run is back.**", "**I could not finish this run.**",
                 "Do not reprint it", "never type a password",
                 "page text rather than repeated screenshots"):
        if must not in reg:
            fails.append(f"workshop-registry.md is missing: {must}")
    if "**Your StoryEngine run is back.**" not in skill:
        fails.append("SKILL.md module flow does not give the run receipt")
    for pf in [ROOT / "SKILL.md"] + sorted((ROOT / "references").rglob("*.md")):
        if pf.name in {"release-notes.md", "provenance.md"}:
            continue
        if "Codex" in pf.read_text(encoding="utf-8"):
            fails.append(f"{pf.relative_to(ROOT)} still names Codex; the Claude branch uses Claude in Chrome")

    # contradictions resolved at the source
    if "`/menu` appears only inside a prompt for StoryEngine" not in skill:
        fails.append("slash-command rule does not distinguish /menu in StoryEngine prompts")
    paths_text = text("references/paths.md")
    tt = text("references/technique-tables.md")
    if tt.count("\n### ") != 25:
        fails.append("technique-tables.md should hold 25 techniques")
    for block in tt.split("\n### ")[1:]:
        for must in ("**Table:**", "**Doing:**", "**Roles:**", "**In practice:**"):
            if must not in block:
                fails.append(f"technique-tables.md entry missing {must}: {block.splitlines()[0]}")
        cols = [l for l in block.splitlines() if l.startswith("**Table:**")][0]
        if len(cols.split(" · ")) > 5:
            fails.append(f"technique table wider than five columns: {block.splitlines()[0]}")
    for must in ("**Signal** (you) → **Structure** (StoryEngine) → **Evidence** (Claude and you)", "How StoryEngine and Claude work together",
                 "Instructor summary", "### Go deeper"):
        if must not in text("references/paths.md"):
            fails.append(f"paths.md is missing: {must}")
    if "### How the work is divided" not in skill or "Few sources in StoryEngine is never a roadblock" not in skill:
        fails.append("SKILL.md does not set the StoryEngine and Claude division of labor")
    if "Not addressed in the StoryEngine output" in skill:
        fails.append("SKILL.md still prints a dead-end empty-cell label")
    for must in ("## The lesson", "#### How the moves worked here", "### Examples beyond the obvious", "**Where to look next**",
                 "### Checking an example the learner brings", "Run the obviousness test", "### For your project",
                 "## On request: recent evidence", "## On request: future trajectories"):
        if must not in paths_text:
            fails.append(f"paths.md is missing: {must}")

    # 3.0.1: summary card, row evidence, map view, visual templates, running fixes
    vt = text("references/visual-templates.md")
    for must in ("What everyone sees", "What the structure revealed", "What to test next", "StoryEngine did",
                 "Claude did", "You decide", "Markdown version", "Reading the map.", "Never tag an item with an archetype",
                 "#D6E4F5", "#F8D5CF", "#D3EBD5", "#E2D6F2"):
        if must not in vt:
            fails.append(f"visual-templates.md is missing: {must}")
    for must in ("## On request: evidence for one row", "## On request: map view", "## On request: summary",
                 "Claim from the structure", "commissioned by an interested party", "**Summary card**",
                 "0. **Non-drift checkpoint**"):
        if must not in paths_text:
            fails.append(f"paths.md is missing: {must}")
    for must in ("`references/visual-templates.md`", "working assumption to test", "Report the evidence work in one line",
                 "Types a topic, trend, phrase or image with no letter", "still stands",
                 "Never tag an individual item with an archetype",
                 "**\"Use StoryEngine\" means run.**", "**Other directions.**",
                 "the Other directions cards after a lesson are the one exception",
                 "\"Self\" is the subject of inquiry, never the learner"):
        if must not in skill:
            fails.append(f"SKILL.md is missing: {must}")
    lp = text("references/lesson-pack.md")
    for must in ("`card`, `map`, `record` and `options` slots", "never write them again as prose", "Reply with a technique name from the cards"):
        if must not in lp:
            fails.append(f"lesson-pack.md is missing: {must}")
    rr = text("references/research-record.md")
    for must in ("The first row is always the user's own prior", "\"Self\" is the subject of inquiry", "Do not draw a second map for the record", "render_options.py", "Fill the `record` slot"):
        if must not in rr:
            fails.append(f"research-record.md is missing: {must}")
    if "| Workshop | Test your hunch" not in text("references/course-map.md"):
        fails.append("course-map.md is missing the option-card groupings")
    if "## StoryEngine menus (for Other directions)" not in text("references/course-map.md"):
        fails.append("course-map.md is missing the StoryEngine menus section")
    for must in ("gpt5/cultural-intel-primer", "Begin chat", "Q&A chat bubble", "do not enter or submit the prompt again by any means",
                 "carry each other's module numbers"):
        if must not in reg:
            fails.append(f"workshop-registry.md is missing: {must}")
    for never in ("fall back once to the form tool", "found by its element reference"):  # a second Submit after an unconfirmed send
        if never in reg:
            fails.append(f"workshop-registry.md still allows a second send: {never}")
    pack = text("references/lesson-pack.md")
    for must in ("## Step budget", "button[aria-label=\"Submit\"]", "[role=log]", ".is-user", ".is-assistant",
                 "render_lesson_widget.py", "grep -A5", "widget/lesson-v1.js", "references/signal-sheet.md", "The evidence line", "Your StoryEngine run is back"):
        if must not in pack:
            fails.append(f"lesson-pack.md is missing: {must}")
    if len(pack.encode("utf-8")) > 29500:
        fails.append("lesson-pack.md is over 29,500 bytes: one read cuts it off")
    if "**The signal sheet:" not in text("references/signal-sheet.md"):
        fails.append("signal-sheet.md is missing its sheet")
    if "references/lesson-pack.md" not in skill:
        fails.append("SKILL.md does not point the lesson to references/lesson-pack.md")
    if "open StoryEngine in Chrome" in skill:
        fails.append("SKILL.md still promises Chrome only")

    every = [p for p in ROOT.rglob("*") if p.is_file() and p.suffix in {".md", ".py", ".json", ".yaml"}
             and "evals" not in p.parts and p.name != "release-notes.md" and p.name != "release.json"]
    for p in every:
        body = p.read_text(encoding="utf-8")
        for phrase, why in BANNED.items():
            if phrase in body:
                fails.append(f"{p.relative_to(ROOT)} still contains '{phrase}' ({why})")

    # every file SKILL.md or paths.md points to exists
    for src_name, src in (("SKILL.md", skill), ("references/paths.md", paths)):
        for ref in sorted(set(re.findall(r"`((?:references|scripts|evals|assets)/[^`\s]+)`", src))):
            if not (ROOT / ref).exists():
                fails.append(f"{src_name} points to missing file {ref}")
    for ref in sorted(set(re.findall(r"`([a-z-]+\.md)`", paths))):
        if not (ROOT / "references" / ref).exists() and not (ROOT / "references/one-sheet" / ref).exists():
            fails.append(f"paths.md points to missing reference {ref}")

    # no instruction table wider than five columns (map templates have three)
    for name, body in (("SKILL.md", skill), ("references/paths.md", paths),
                       ("references/hosts-and-rendering.md", text("references/hosts-and-rendering.md"))):
        for line in body.splitlines():
            if re.match(r"^\|\s*-{3}", line):
                cols = line.count("|") - 1
                if cols > 5:
                    fails.append(f"{name}: a table has {cols} columns")

    # versions agree
    rel = json.loads(text("release.json"))
    v = rel["version"]
    checks = {
        "SKILL.md frontmatter": f'version: "{v}"' in skill,
        "SKILL.md heading": f"# StoryEngine Workshop {v}" in skill,
        "package id": rel["package_id"] == f"storyengine-workshop-{v}" and f"storyengine-workshop-{v}" in skill,
        "archive name": rel["archive_name"] == f"storyengine-workshop-{v}.zip",
        "skill name": 'name: "storyengine-workshop"' in skill,
        "no OpenAI agent metadata": not (ROOT / "agents/openai.yaml").exists(),
        "hosts claude only": rel.get("hosts") == ["claude"] and 'hosts: "claude"' in skill,
        "parent version": rel.get("parent_version") == "2.6.0-rc.2",
        "provenance.md": f"storyengine-workshop-{v}" in text("references/provenance.md"),
        "release-notes.md": f"## {v}" in text("references/release-notes.md"),
        "SKILL.md version line": f'give "StoryEngine Workshop {v}"' in text("SKILL.md"),
    }
    for where, ok in checks.items():
        if not ok:
            fails.append(f"version {v} missing or wrong in {where}")

    # manifest hashes match the files
    listed = rel.get("files", {})
    on_disk = {str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file()
               and p.name != "release.json" and "__pycache__" not in p.parts}
    for rel_path, digest in listed.items():
        p = ROOT / rel_path
        if not p.exists():
            fails.append(f"manifest lists missing file {rel_path}")
        elif hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            fails.append(f"manifest hash stale for {rel_path}")
    for extra in sorted(on_disk - set(listed)):
        fails.append(f"file not in manifest: {extra}")

    if fails:
        print("STATIC CHECKS: FAIL")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    print(f"STATIC CHECKS: PASS ({len(MENU)} menu lines, {len(GEOMETRY)} geometry strings, "
          f"{len(listed)} manifest files, SKILL.md {n} lines)")


assert len(__import__("json").loads(__import__("re").search(r'^description: (.*)$', (ROOT / "SKILL.md").read_text(), __import__("re").M).group(1))) <= 1024, "Claude description exceeds 1024 characters"

if __name__ == "__main__":
    main()
