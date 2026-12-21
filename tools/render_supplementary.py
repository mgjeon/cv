"""웹 CV의 PDF 아래에 넣을 독립 HTML을 만든다."""

from html import escape
from pathlib import Path
import re
from urllib.parse import urlsplit

from ruamel.yaml import YAML


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / ".rendercv" / "supplementary.html"

STYLE = """
* { box-sizing: border-box }
body { margin: 0; color: #202934; background: white; font: 16px/1.5 Arial, "Malgun Gothic", sans-serif }
main { max-width: 1000px; margin: auto; padding: 1.5rem clamp(.8rem, 4vw, 2.5rem) 3rem; overflow-wrap: anywhere }
h2, h3, p { margin: 0 }
h2 { font-size: clamp(1.6rem, 4vw, 2.1rem); line-height: 1.2; letter-spacing: -.03em }
header p { margin-top: .65rem; color: #445265 }
address { font-size: .94rem; font-style: normal; margin-top: .9rem }
a { color: #14558d; text-underline-offset: .2em; text-decoration-thickness: 1px }
a:hover, summary:hover { color: #093357 }
h3 { font-size: 1.23rem; color: #164e78; border-bottom: 1px solid #a8c0d4; padding: 0 0 .35rem; margin: 1.9rem 0 .25rem }
ul { list-style: none; padding: 0; margin: 0 }
li { display: grid; grid-template-columns: 10rem 1fr; gap: .2rem 1rem; padding: .7rem 0; break-inside: avoid }
li + li, details { border-top: 1px solid #e5eaf0 }
li > span { font-size: .92rem; color: #48596b; font-variant-numeric: tabular-nums }
li p { color: #505f70; font-size: .9rem; margin-top: .13rem; word-break: keep-all }
summary { cursor: pointer; font-weight: 600; color: #14558d; padding: .65rem 0 }
:focus-visible { outline: 2px solid #14558d; outline-offset: 3px }
@media (max-width: 620px) { li { grid-template-columns: 1fr } h3 { font-size: 1.1rem } }
"""


def row(item):
    title = escape(item["name"])
    if url := item.get("url"):
        parts = urlsplit(url)
        if parts.scheme not in {"http", "https"} or not parts.netloc:
            raise ValueError(f"잘못된 링크: {url}")
        title = f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{title}</a>'
    note = f'<p>{escape(item["detail"])}</p>' if item.get("detail") else ""
    return f'<li><span>{escape(item["date"])}</span><div><strong>{title}</strong>{note}</div></li>'


def section(group):
    items = group["entries"]
    lines = [f'<section><h3>{escape(group["title"])}</h3>']
    # 긴 활동 목록만 연도별로 묶고 최근 두 연도와 진행 중인 활동은 펼쳐 둔다.
    if group.get("group_by_year"):
        years = {}
        for item in items:
            date = item["date"]
            key = "Present" if date.endswith("–Present") else re.findall(r"\b\d{4}\b", date)[-1]
            years.setdefault(key, []).append(row(item))
        latest = max((int(y) for y in years if y != "Present"), default=0)
        for key in sorted(years, reverse=True):
            group_html = "<ul>" + "".join(years[key]) + "</ul>"
            if key != "Present" and int(key) < latest - 1:
                group_html = f"<details><summary>{key} ({len(years[key])})</summary>{group_html}</details>"
            lines.append(group_html)
    else:
        lines.extend(["<ul>", *(row(item) for item in items), "</ul>"])
    return "\n".join(lines + ["</section>"])


def render(data):
    contact = data["contact"]
    email = escape(contact["email"])
    title = escape(data["title"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(contact["name"])} · {title}</title>
<style>{STYLE}</style>
</head>
<body><main>
<header><h2>{title}</h2>
<p>{escape(data["intro"])}</p>
<address>{escape(contact["name"])} · {escape(contact["affiliation"])} · <a href="mailto:{email}">{email}</a></address>
</header>
{"\n".join(section(group) for group in data["sections"])}
</main></body></html>
"""


if __name__ == "__main__":
    data = YAML(typ="safe").load(ROOT / "supplementary.yaml")
    page = render(data)
    OUTPUT.parent.mkdir(exist_ok=True)
    OUTPUT.write_text(page, encoding="utf-8")
    print(f"{OUTPUT} ({len(data['sections'])}개 섹션, {page.count('<li>')}개 항목)")
