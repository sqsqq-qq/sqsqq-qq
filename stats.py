"""Refresh the public repository summary in the profile README."""
from collections import Counter
import json
from pathlib import Path
import subprocess

def api(endpoint):
    return json.loads(subprocess.check_output(["gh", "api", "--paginate", "--slurp", endpoint]))

languages = Counter()
projects = mods = 0
for page in api("users/sqsqq-qq/repos?type=owner&per_page=100"):
    for repo in page:
        if repo["fork"] or repo["name"] == "sqsqq-qq":
            continue
        data = api("repos/" + repo["full_name"] + "/languages")[0]
        if data:
            projects += 1
            mods += int("minecraft-mod" in repo["topics"])
            languages.update(data)

if not languages:
    raise RuntimeError("No language statistics returned")
top = " · ".join(f"{lang} {size / languages.total():.1%}" for lang, size in languages.most_common(3))
summary = f"""| Проекты | Моды Minecraft | Языки | Три основных языка |
|:--:|:--:|:--:|:--|
| **{projects}** | **{mods}** | **{len(languages)}** | {top} |"""
path = Path("README.md")
before, rest = path.read_text(encoding="utf-8").split("<!-- stats:start -->")
_, after = rest.split("<!-- stats:end -->")
path.write_text(before + "<!-- stats:start -->\n" + summary + "\n<!-- stats:end -->" + after, encoding="utf-8")
print(summary)

