"""Google Sites의 일반 텍스트 상자에 서식을 유지해 복사할 웹 CV를 만든다."""

from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / ".rendercv" / "supplementary.html"


def label(value, url=None):
    text = f'<strong style="color:#000">{escape(value)}</strong>'
    if not url:
        return text
    parts = urlsplit(url)
    if parts.scheme not in {"http", "https"} or not parts.netloc:
        raise ValueError(f"잘못된 링크: {url}")
    return f'<a href="{escape(url)}" style="color:#000;text-decoration:none">{text}</a>'


def row(item):
    name = label(item["name"], item.get("url"))
    note = f'<br>{escape(item["detail"])}' if item.get("detail") else ""
    return f'<p>{escape(item["date"])}&nbsp;&nbsp;&nbsp; {name}{note}</p>'


def render(data):
    contact = data["contact"]
    email = escape(contact["email"])
    title = escape(data["title"])
    lines = [
        f'<p>{label(data["title"])}</p>',
        f'<p>{escape(contact["name"])}<br>{escape(contact["affiliation"])}<br>'
        f"{email}</p>",
    ]
    for group in data["sections"]:
        lines.append(f'<p><br>{label(group["title"])}</p>')
        lines.extend(row(item) for item in group["entries"])
    body = "\n".join(lines)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
body {{ max-width: 960px; margin: 2rem auto; padding: 0 1rem }}
p {{ color: #000; font: 12pt/1.5 Arial, "Malgun Gothic", sans-serif; margin: 0 0 0.7em; overflow-wrap: anywhere }}
</style>
</head>
<body>
{body}
</body></html>
"""


if __name__ == "__main__":
    data = YAML(typ="safe").load(ROOT / "supplementary.yaml")
    page = render(data)
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(page, encoding="utf-8")
    count = sum(len(group["entries"]) for group in data["sections"])
    print(f"{OUTPUT} ({len(data['sections'])}개 섹션, {count}개 항목)")
