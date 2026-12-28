#!/usr/bin/env python3
"""The stored lesson template must draw exactly what render_lesson_widget.py draws.

Run: python3 test_lesson_template.py   (needs node; skipped without it)
"""
import json, pathlib, re, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import render_lesson_widget as w  # noqa: E402


def main() -> None:
    if not shutil.which("node"):
        print("lesson_template: skipped, node is not installed")
        return
    pack = (HERE.parent / "references" / "lesson-pack.md").read_text(encoding="utf-8")
    ex = json.loads(re.search(r"\*\*The filled content\.\*\*.*?```json\n(.*?)```", pack, re.S).group(1))
    joh = json.loads("{" + re.search(r"\*\*A Johari map\*\*.*?```json\n(.*?)```", pack, re.S).group(1) + "}")
    johari = {**ex, **joh, "record": {**ex["record"], "show": ["hypotheses"]}}
    slip = json.loads(json.dumps(ex)); slip["record"]["hypotheses"][1]["text"] = "2. <b>'x' & \"y\"</b> (H2)"
    slip["map"]["cells"]["dominant"] = "one string"
    cases = [ex, johari, slip, {"card": ex["card"]}]
    broken = json.loads(json.dumps(ex)); del broken["card"]["see"]; broken["record"]["hypotheses"][0]["marks"] = ["●"]
    with tempfile.TemporaryDirectory() as d:
        js = pathlib.Path(d) / "t.js"
        subprocess.run([sys.executable, str(HERE / "build_lesson_template.py"), str(js)], check=True)
        run = ("const t=require(process.argv[1]),c=JSON.parse(require('fs').readFileSync(0,'utf8'));let n=0;"
               "try{t.render(c.broken)}catch(e){n=e.list.length}console.log(JSON.stringify([c.cases.map(t.render),n]))")
        out = subprocess.run(["node", "-e", run, str(js)], input=json.dumps({"cases": cases, "broken": broken}),
                             capture_output=True, text=True, check=True).stdout
        published = HERE.parents[4] / "widget" / "lesson-v1.js" if len(HERE.parents) > 4 else None
        if published and published.exists():
            assert published.read_bytes() == js.read_bytes(), "the design changed: publish widget/lesson-v2.js, never edit v1"
    drawn, faults = json.loads(out)
    for i, case in enumerate(cases):
        assert drawn[i] == w.render(case), f"case {i + 1} differs from render_lesson_widget.py"
    assert faults == 2, "every problem is listed at once"
    print("lesson_template: all checks passed")


if __name__ == "__main__":
    main()
