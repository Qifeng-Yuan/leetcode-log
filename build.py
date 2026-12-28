#!/usr/bin/env python3
"""读取 problems/*.md，生成单文件网站 index.html。用法：python3 build.py"""
import json, pathlib, re

root = pathlib.Path(__file__).parent
problems = []
for f in sorted((root / "problems").glob("*.md")):
    _, head, body = f.read_text(encoding="utf-8").split("---\n", 2)
    p = dict(line.split(": ", 1) for line in head.strip().splitlines())
    code = re.search(r"```cpp\n(.*?)```", body, re.S)
    p["code"] = code.group(1) if code else ""
    for sec in re.split(r"^## ", body, flags=re.M)[1:]:
        name, text = sec.split("\n", 1)
        if name != "代码":
            p[name] = [l.removeprefix("- ") for l in text.strip().splitlines() if l]
    problems.append(p)

notes = []
for f in sorted((root / "knowledge").glob("*.html")):
    text = f.read_text(encoding="utf-8")
    notes.append({"title": re.search(r"<!-- title: (.*?) -->", text).group(1), "html": text})

data = json.dumps(problems, ensure_ascii=False).replace("<", "\\u003c")
page = (root / "template.html").read_text(encoding="utf-8").replace("__DATA__", data)
page = page.replace("__NOTES__", json.dumps(notes, ensure_ascii=False).replace("<", "\\u003c"))
(root / "index.html").write_text(page, encoding="utf-8")
print(f"已生成 index.html，共 {len(problems)} 题")
