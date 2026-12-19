# wechat-oa-card-maker

公众号贴图卡生成工具：输入标题 + 条目（JSON），生成 3:4 卡片图（SVG）或自包含 HTML。零依赖，纯 Python 标准库。

Generate 3:4 image cards for WeChat Official Account image posts (贴图) from a title plus items, as SVG or self-contained HTML. Zero dependencies, Python standard library only.

## 为什么 / Why

微信公众号贴图建议 3:4、标题不超过 20 字、正文不超过 1000 字。手工排卡慢且容易超限；这个工具把限制写进校验，批量出卡。

WeChat image posts work best at 3:4 with titles up to 20 characters and body text up to 1000 characters. This tool enforces those limits and batch-renders cards.

## 快速开始 / Quick start

```bash
PYTHONPATH=src python3 -m wechat_oa_card_maker.cli examples/stew.json --out out --format svg
PYTHONPATH=src python3 -m wechat_oa_card_maker.cli examples/stew.json --out out --format html
```

输入格式见 `examples/stew.json`：一个卡片对象或卡片数组，每张含 `title`、`items`（`heading` + `lines`）、可选 `footer`。

Input format: see `examples/stew.json` — one card object or a list, each with `title`, `items` (`heading` + `lines`) and an optional `footer`.

## 作为库使用 / As a library

```python
from wechat_oa_card_maker import Card, Item, render_svg

card = Card(title="天冷吃这5道炖菜",
            items=[Item("白萝卜炖羊肉", ["羊肉500克，白萝卜1根", "小火慢炖40分钟"])],
            footer="转给老伴看看")
open("card.svg", "w", encoding="utf-8").write(render_svg(card))
```

## 测试 / Tests

```bash
python3 -m pytest -q
```

## 路线图 / Roadmap

- PNG 导出（可选依赖）
- 多套配色与字号模板
- 长行自动换行

## License

MIT
