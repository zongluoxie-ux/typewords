"""Rebuild both the offline reader and the TypeWords catalogs from lessons.json."""
from pathlib import Path
import json
import re

project = Path(__file__).resolve().parents[1]
public = project / "public"
lessons = json.loads((project / "course/lessons.json").read_text(encoding="utf-8"))
if len(lessons) != 14:
    raise ValueError("Expected seven lessons in each of two volumes")
updates = {}
for kind, field, caption in (("word", "words", "词汇"), ("article", "articles", "课文")):
    catalogs = {}
    for prefix in ("", "recommend_"):
        path = public / "list" / f"{prefix}{kind}.json"
        catalogs[path] = json.loads(path.read_text(encoding="utf-8"))
    for number, lesson in enumerate(lessons, start=1):
        volume = 1 if number <= 7 else 2
        filename = f"a1{volume}-l{number:02}.json"
        records = lesson[field]
        if not records or not lesson["grammar"]:
            raise ValueError(f"Empty content in lesson {number}")
        for article in lesson["articles"]:
            if len(article["text"].splitlines()) != len(article["textTranslate"].splitlines()):
                raise ValueError(f"Unequal dialogue lines in lesson {number}")
        updates[public / "dicts/de" / kind / filename] = records
        for catalog in catalogs.values():
            for item in catalog:
                if item["url"] == filename:
                    item.update(name=f"A1.{volume} · {number} {lesson['title']} · {caption}",
                                tags=[lesson["title"]], length=len(records))
    updates.update(catalogs)
reader = public / "schritte/index.html"
payload = json.dumps(lessons, ensure_ascii=False).replace("<", r"\u003c")
page, count = re.subn(r'(<script id="data" type="application/json">).*?(</script>)',
                      lambda m: m[1] + payload + m[2], reader.read_text(encoding="utf-8"),
                      count=1, flags=re.DOTALL)
if count != 1:
    raise ValueError("Missing embedded course data")
reader.write_text(page, encoding="utf-8")
for path, records in updates.items():
    path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
