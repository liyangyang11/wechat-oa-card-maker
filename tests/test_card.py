import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from wechat_oa_card_maker import Card, Item, render_html, render_svg  # noqa: E402
from wechat_oa_card_maker.cli import load_cards, main  # noqa: E402


def sample() -> Card:
    return Card(
        title="天冷吃这5道炖菜",
        items=[Item("白萝卜炖羊肉", ["羊肉500克，白萝卜1根", "小火慢炖40分钟"])],
        footer="转给老伴看看",
    )


def test_render_svg_is_3x4():
    svg = render_svg(sample())
    assert 'width="900" height="1200"' in svg
    assert "天冷吃这5道炖菜" in svg


def test_render_html_escapes():
    card = Card(title="测试", items=[Item("<b>x</b>", ["a & b"])])
    out = render_html(card)
    assert "<b>x</b>" not in out and "&lt;b&gt;" in out and "a &amp; b" in out


def test_title_limit_20():
    with pytest.raises(ValueError):
        render_svg(Card(title="字" * 21, items=[Item("a")]))


def test_empty_items_rejected():
    with pytest.raises(ValueError):
        render_html(Card(title="测试", items=[]))


def test_cli_roundtrip(tmp_path):
    src = tmp_path / "in.json"
    src.write_text(
        '[{"title":"冬至吃饺子","items":[{"heading":"白菜猪肉馅","lines":["盐少许"]}]}]',
        encoding="utf-8",
    )
    assert load_cards(src)[0].title == "冬至吃饺子"
    assert main([str(src), "--out", str(tmp_path / "out")]) == 0
    assert (tmp_path / "out" / "01.svg").exists()
