"""Core card model and renderers (stdlib only, no dependencies)."""
from __future__ import annotations

import html
from dataclasses import dataclass, field

WIDTH, HEIGHT = 900, 1200  # 3:4, the recommended tie-tu ratio
MAX_TITLE = 20  # WeChat tie-tu title limit
MAX_BODY = 1000


@dataclass
class Item:
    heading: str
    lines: list[str] = field(default_factory=list)

    def validate(self) -> None:
        if not self.heading.strip():
            raise ValueError("item heading must not be empty")


@dataclass
class Card:
    title: str
    items: list[Item]
    footer: str = ""
    accent: str = "#b23a26"
    background: str = "#fff8f0"

    def validate(self) -> None:
        validate_card(self)


def validate_card(card: Card) -> None:
    if not card.title.strip():
        raise ValueError("title must not be empty")
    if len(card.title) > MAX_TITLE:
        raise ValueError(f"title exceeds {MAX_TITLE} characters: {len(card.title)}")
    if not card.items:
        raise ValueError("card needs at least one item")
    body_len = sum(len(i.heading) + sum(len(x) for x in i.lines) for i in card.items)
    if body_len > MAX_BODY:
        raise ValueError(f"body exceeds {MAX_BODY} characters: {body_len}")
    for item in card.items:
        item.validate()


def render_html(card: Card) -> str:
    """Render a self-contained HTML card (900x1200, 3:4)."""
    card.validate()
    items = "\n".join(
        f'<section class="item"><h2>{html.escape(i.heading)}</h2>'
        + "".join(f"<p>{html.escape(x)}</p>" for x in i.lines)
        + "</section>"
        for i in card.items
    )
    footer = f'<footer>{html.escape(card.footer)}</footer>' if card.footer else ""
    return f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>{html.escape(card.title)}</title>
<style>
body{{margin:0;font-family:"Noto Sans CJK SC","PingFang SC",sans-serif}}
.card{{width:{WIDTH}px;height:{HEIGHT}px;background:{card.background};
padding:64px;box-sizing:border-box;color:#333}}
h1{{color:{card.accent};font-size:64px;line-height:1.25;margin:0 0 40px}}
.item{{margin-bottom:36px}}
h2{{color:{card.accent};font-size:42px;margin:0 0 12px}}
p{{font-size:34px;line-height:1.6;margin:0}}
footer{{font-size:30px;color:#888;margin-top:24px}}
</style></head><body><div class="card">
<h1>{html.escape(card.title)}</h1>
{items}
{footer}
</div></body></html>
"""


def render_svg(card: Card) -> str:
    """Render an SVG card image (900x1200, 3:4), text as SVG text nodes."""
    card.validate()
    y = 140
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}">',
        f'<rect width="{WIDTH}" height="{HEIGHT}" fill="{card.background}"/>',
        f'<text x="64" y="{y}" font-size="64" font-weight="bold" '
        f'fill="{card.accent}">{html.escape(card.title)}</text>',
    ]
    y += 90
    for item in card.items:
        parts.append(
            f'<text x="64" y="{y}" font-size="42" font-weight="bold" '
            f'fill="{card.accent}">{html.escape(item.heading)}</text>'
        )
        y += 56
        for line in item.lines:
            parts.append(
                f'<text x="64" y="{y}" font-size="34" fill="#333333">'
                f"{html.escape(line)}</text>"
            )
            y += 52
        y += 28
    if card.footer:
        parts.append(
            f'<text x="64" y="{HEIGHT - 64}" font-size="30" fill="#888888">'
            f"{html.escape(card.footer)}</text>"
        )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
