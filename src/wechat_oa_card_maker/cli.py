"""CLI: build cards from a JSON file.

Usage:
    python -m wechat_oa_card_maker.cli examples/stew.json --out out/ --format svg
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .card import Card, Item, render_html, render_svg


def load_cards(path: Path) -> list[Card]:
    data = json.loads(path.read_text(encoding="utf-8"))
    cards = data if isinstance(data, list) else [data]
    return [
        Card(
            title=c["title"],
            items=[Item(heading=i["heading"], lines=i.get("lines", [])) for i in c["items"]],
            footer=c.get("footer", ""),
        )
        for c in cards
    ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="wechat-oa-card-maker")
    parser.add_argument("input", help="JSON file with one card object or a list of cards")
    parser.add_argument("--out", default="out", help="output directory (default: out)")
    parser.add_argument("--format", choices=["svg", "html"], default="svg")
    args = parser.parse_args(argv)

    cards = load_cards(Path(args.input))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    render = render_svg if args.format == "svg" else render_html
    for idx, card in enumerate(cards, 1):
        target = out / f"{idx:02d}.{args.format}"
        target.write_text(render(card), encoding="utf-8")
        print(f"wrote {target} ({card.title})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
