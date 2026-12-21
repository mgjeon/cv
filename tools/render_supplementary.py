"""Google Sites의 일반 텍스트 상자에 서식을 유지해 복사할 웹 CV를 만든다."""

from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from ruamel.yaml import YAML

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / ".rendercv" / "supplementary.html"


CV_BLUE = "#004f90"


def label(value, url=None):
    text = escape(value)
    if not url:
        return f"<strong>{text}</strong>"
    parts = urlsplit(url)
    if parts.scheme not in {"http", "https"} or not parts.netloc:
        raise ValueError(f"잘못된 링크: {url}")
    return (
        f'<a href="{escape(url)}" style="color:{CV_BLUE};text-decoration:underline">'
        f'<strong>{text}</strong></a>'
    )


def row(item):
    name = label(item["name"], item.get("url"))
    note = ""
    if detail := item.get("detail"):
        note = f'<br><span style="font-size:11pt">{escape(detail)}</span>'
    return f'<p>{escape(item["date"])}&nbsp;&nbsp;&nbsp; {name}{note}</p>'


def render(data):
    lines = []
    for group in data["sections"]:
        gap = "<br>" if lines else ""
        lines.append(
            f'<p>{gap}<span style="color:{CV_BLUE};font-size:16pt">'
            f'{escape(group["title"])}</span></p>'
        )
        lines.extend(row(item) for item in group["entries"])
    body = "\n".join(lines)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mingyu Jeon CV</title>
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
