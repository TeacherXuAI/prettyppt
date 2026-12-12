# PrettyPPT

把资料和用途交给智能体，生成可编辑的 PowerPoint 和可离线放映的网页。也可以直接挑一套样例，下载后用 PowerPoint 或 WPS 修改。

[在线预览与单份下载](https://teacherxuai.github.io/prettyppt/) · [260 份可编辑 PPTX](https://github.com/TeacherXuAI/prettyppt/releases/download/v0.3.0/prettyppt-v0.3.0-templates.zip) · [26 份放映版 PPTX](https://github.com/TeacherXuAI/prettyppt/releases/download/v0.3.0/prettyppt-v0.3.0-visual.zip) · [离线画廊](https://github.com/TeacherXuAI/prettyppt/releases/download/v0.3.0/prettyppt-v0.3.0-gallery.html) · [安装包](https://github.com/TeacherXuAI/prettyppt/releases/tag/v0.3.0)

[![在 PrettyPPT 画廊里浏览封面、内页和场景](examples/template-layouts.png)](https://teacherxuai.github.io/prettyppt/)

画廊包含 26 种风格 × 10 个场景，共 260 份八页样例。可以搜索风格编号、筛选场景、展开全部内页，也可以从任一页开始放映。每个场景有一套虚构的演示内容，换风格时保留同一份内容，方便比较。实际制作时按你的资料分页。

## 给智能体一句话

将下面这段话连同资料发给能读取文件、运行 Python 的智能体。把用途换成你的实际需求。

> 请从 https://github.com/TeacherXuAI/prettyppt 安装 PrettyPPT，阅读项目根目录的 SKILL.md。根据附件做一份给潜在客户看的产品介绍，选择合适的风格，保留数据来源。检查每一页，交付可编辑的 PPTX、离线 HTML 和源文件。

也可以下载 [Skill 压缩包](https://github.com/TeacherXuAI/prettyppt/releases/download/v0.3.0/prettyppt-v0.3.0-skill.zip)，解压后将整个 `prettyppt` 文件夹放入智能体支持的技能目录，或直接让它读取 [SKILL.md](SKILL.md)。安装 Python 包只会提供命令行和 Python 接口，技能发现方式由各智能体决定。

PrettyPPT 在本地完成分页、渲染和导出，无需为它另配模型密钥。使用外部智能体时，资料的处理方式取决于所选智能体。

## 用命令行试一份

建议使用 Python 3.12 和虚拟环境。已安装 Git 时运行以下命令，也可以下载 Release 的 wheel 文件后用 pip 安装。

```bash
python -m pip install "git+https://github.com/TeacherXuAI/prettyppt.git@v0.3.0"
prettyppt generate --demo -t W1 -o output/headphones
prettyppt preview
```

第一份样例是耳机发布会。替换为自己的文件，指定用途即可自动匹配场景。也可以用 `-t C1` 指定风格。

```bash
prettyppt generate -i materials.md --purpose "给新同事做项目培训" -o output/training
prettyppt generate -i brief.json -s business_review -t C1 -o output/review
```

| 生成文件 | 用途 |
| --- | --- |
| `.pptx` | 原生文字、形状、图表和表格可编辑。为了方便修改，部分排版与网页有差异。 |
| `.html` | 单文件离线播放，保留网页特效与图片。支持键盘、触屏和打印 PDF。 |
| `.deck.json` | 保留分页、布局、内容和来源。重新渲染时仍需能访问引用的本地图片。 |
| `.visual.pptx` | 可选放映版，按 HTML 逐页渲染为 1920×1080 图片，可保留备注，不能逐字编辑。 |

如需放映版，安装 Playwright 和本地 Chrome 或 Chromium，再加 `--visual-pptx`。普通导出无需浏览器依赖。

```bash
python -m pip install playwright
# 已安装 Chrome 时可跳过下一行
python -m playwright install chromium
prettyppt generate --demo -t C8 --visual-pptx -o output/keynote
```

## 选风格与场景

| 场景 | 场景 ID | 可试的风格 | 画廊主题 |
| --- | --- | --- | --- |
| 产品发布 | product_launch | W1、W6、A4 | 空间音频耳机发布 |
| 年度汇报 | annual_review | W5、C2、C7、A3 | 消费零售年度复盘 |
| 行业研究 | research_report | W2、A5 | 企业生成式 AI 白皮书 |
| 融资路演 | pitch_deck | W3、A10 | 智能体工作流产品 |
| 品牌提案 | brand_proposal | W4、A8 | 山野浮光品牌焕新 |
| 战略规划 | strategy_deck | C3、C4、A2 | 三年全球化增长规划 |
| 培训课件 | training_deck | C5、A6 | 结构化复盘工作坊 |
| 业务评审 | business_review | C1、C6、A9 | 华南大区客户交付 |
| 大会演讲 | keynote_speech | W8、C8、A7 | AI 时代的个人创造力 |
| 作品集 | portfolio | W7、A1 | 品牌与产品设计作品集 |

所有风格均能跨场景使用。编号和完整 ID 可互换。风格名称描述设计参考，项目与所提及的机构无官方关联。

```bash
prettyppt list
prettyppt templates -s annual_review --all --json
prettyppt generate --demo -s annual_review -t A9 -o output/annual
prettyppt gallery -o gallery/index.html --pptx
```

为兼容早期版本，`templates` 和 `list_templates()` 默认返回 8 种核心风格对应的 80 个组合。命令行加 `--all`，Python 传入 `only_core=False` 即可查看全部 260 个组合。网页单文件可下载当前样例的 HTML 和输入 JSON。在线画廊和带 `templates/` 文件夹的离线包另有单份 PPTX 下载。

## 用自己的内容

- TXT、Markdown、CSV、DOCX、PPTX 和文本型 PDF 可直接提取文字。PDF 另装 `python -m pip install pypdf`。复杂图表和扫描件需要先读图或 OCR。CLI 不会自动总结文档、复原原稿版式或理解图片。
- 需要保留图表、图片、备注或数据来源时，按[输入规范](references/brief.md)整理 JSON。可参考[完整产品介绍](examples/product-brief.json)、[原始资料](examples/materials.md)和[自由布局](examples/free-layout.json)。
- 选择 `conservative` 保留版式家族，默认 `moderate` 按内容调整，`free` 可指定颜色与坐标。用 `--pages N` 严格检查页数。超出容量时会提示调整，单页默认省略封面。
- 画廊、自带的 `--demo` 和 `get_template()` 使用虚构示例。把内容换成真实资料后，工具会按实际字段重排。样例中的装饰性数字或图形不会自动填入用户内容。请注意字体替换带来的差异，并在目标演示软件中查看最终文件。

```bash
prettyppt prepare -i notes.docx data.csv --purpose "经营复盘" -o materials.json
# 由智能体阅读资料，按输入规范写出 brief.json
prettyppt generate -i brief.json --mode moderate -o output/review
prettyppt render -i output/review.deck.json -o output/revised.pptx
```

## Python 接口

```python
from pathlib import Path
from prettyppt import create_presentation, generate_html_deck, generate_pptx_deck

brief = {
    "title": "交接工作坊", "purpose": "新同事培训",
    "sections": [{"title": "交接前先做什么", "bullets": ["整理项目资料", "标记最新结论", "列出待确认事项"]}]
}
deck = create_presentation(brief, style_id="A6")
Path("training.html").write_text(generate_html_deck(deck), encoding="utf-8")
generate_pptx_deck(deck, "training.pptx")
```

## 开发与验证

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
python scripts/sync_agent_docs.py
python scripts/build_viewers.py
python scripts/verify_templates.py --output build/examples --pptx
```

已安装 Playwright 和浏览器时，设置环境变量 `PRETTYPPT_BROWSER_TESTS=1` 可运行额外的放映版测试。`scripts/verify_templates.py --output build/visual --recommended --visual` 可生成 26 份代表性放映稿。随包发布的四张装饰配图为本项目生成的示意素材。

[MIT License](LICENSE) · [反馈问题](https://github.com/TeacherXuAI/prettyppt/issues)
