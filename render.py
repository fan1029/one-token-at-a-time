from html import escape
from pathlib import Path
from sys import argv
import os

template_path, output_path = map(Path, argv[1:])
page = template_path.read_text(encoding="utf-8")
for placeholder, key in (
    ("[Student name]", "STUDENT_NAME"),
    ("[Student number]", "STUDENT_NUMBER"),
):
    value = os.environ.get(key, "").strip()
    if not value or page.count(placeholder) != 1:
        raise SystemExit(f"Missing {key} or its page placeholder.")
    page = page.replace(placeholder, escape(value))

output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(page, encoding="utf-8", newline="\n")
