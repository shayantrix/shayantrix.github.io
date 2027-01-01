#!/usr/bin/env python3
"""Usage: python3 new_post.py "My post title" """
import datetime
import pathlib
import re
import sys

if len(sys.argv) != 2:
    sys.exit(__doc__)

title = sys.argv[1]
slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
if not slug:
    sys.exit("The title needs at least one Latin letter or digit.")

root = pathlib.Path(__file__).parent
today = datetime.date.today().isoformat()
post = root / "_posts" / f"{today}-{slug}.md"
if post.exists():
    sys.exit(f"{post} already exists")

text = (root / "post-template.md").read_text(encoding="utf-8")
safe_title = title.replace("\\", "\\\\").replace('"', '\\"')
text = text.replace('"Post title"', f'"{safe_title}"')
text = text.replace("2027-01-01", today).replace("my-post", slug)
# Figures stay commented out until you add the image files.
text = re.sub(r"^figures:.*\n(  - .*\n)", f"# figures:\n#   - /assets/img/{slug}/figure1.png\n", text, flags=re.M)
text = re.sub(r"^!\[.*$", "<!-- add figures here -->", text, flags=re.M)

post.parent.mkdir(exist_ok=True)
(root / "assets" / "img" / slug).mkdir(parents=True, exist_ok=True)
post.write_text(text, encoding="utf-8")
print(f"Created {post}\nPut images in assets/img/{slug}/")
