# PrettyPPT

先看连续内页，再选怎么讲。把你的资料交给智能体或本地 Python 工具，比较几种讲法，交付原生可编辑 PowerPoint 和离线演示网页。

[选 26 套新版模板](https://teacherxuai.github.io/prettyppt/gallery.html) · [下载 260 份可编辑 PPTX](https://github.com/TeacherXuAI/prettyppt/releases/download/v0.5.0/prettyppt-v0.5.0-templates.zip) · [菜市场的五种讲法](https://teacherxuai.github.io/prettyppt/) · [同一份产品资料的六种排版](https://teacherxuai.github.io/prettyppt/directions.html) · [下载 11 套策划案例与素材](https://github.com/TeacherXuAI/prettyppt/releases/download/v0.5.0/prettyppt-v0.5.0-studio.zip) · [下载智能体技能](https://github.com/TeacherXuAI/prettyppt/releases/download/v0.5.0/prettyppt-v0.5.0-skill.zip) · [版本说明](https://github.com/TeacherXuAI/prettyppt/releases/tag/v0.5.0)

[![同一份耳机发布资料连续三页，分别用钛黑舞台、决策矩阵和几何构成呈现](examples/editions.jpg)](https://teacherxuai.github.io/prettyppt/gallery.html)

## 先选一个场景，再看同一页怎么讲

打开[新版画廊](https://teacherxuai.github.io/prettyppt/gallery.html)，可以先看第 2–5 页，选三套并排比较。切换到「指标」或「流程」看同类内页，打开黑白模式看层级。选中后点「用我的资料」，把提示词和自己的资料交给智能体。

原有 26 个编号全部保留。每套风格有独立封面、正文节奏和结尾，按材料选择图版、清单、表格、原生图表或时间线。10 个场景分别编排示例顺序。经营评审先看回款，培训从一次延期切入。用户自备材料按输入顺序处理。

```bash
prettyppt explore -i examples/product-brief.json --styles W1 C4 A6 -o output/choices --open
prettyppt generate -i examples/product-brief.json -t C4 --direction classic --medium meeting --review -o output/decision
```

普通文字稿也可以试排。想看到和画廊一样的步骤、指标和图表，请让智能体按[输入规范](references/brief.md)整理证据。指定风格时可用本地 `cover_image` 做主图，用 `image_url` 和 `image_role` 补充内页。[如何选择配图](examples/scene-art.md)

## 两个可以拆开看的例子

[![同一晚，五种讲法。查看连续内页、逐页建议与黑白构图](examples/studio.png)](https://teacherxuai.github.io/prettyppt/)

**菜场收摊以后，时间花在哪儿？** 给场地方看，顺着一只编号桶从摊位走到装车点。给居民看，回到同一条走道，比较开灯和清运车离场的时刻。给摊主看，重新分组的 12 张小票解释了为什么有人白等。五套 [自由布局稿](examples/market) 各四页，按不同听众专门策划。网页里的「源文件」包含可修改的输入 JSON 和所需图像。

**口袋里的录音键要不要抬高？** 让 [同一份输入](examples/recorder/brief.json) 分别用电影叙事、杂志专题、调查档案、科学图鉴、空间追踪和瑞士数据来讲。六套各七页，由同一排版引擎生成。图鉴版用引线定位按钮边缘，调查版把人数转为可数的人形标记，空间版沿着手指的动作展开。试试黑白构图、切换方向和放映。

示例产品、情境和数据均为虚构。摄影感画面和番茄插画由 AI 生成。按键标注点、配图、段落和各方向的章节顺序由作者在输入稿中给出。工具根据这些信息排版，没有配置顺序时保留原文顺序。智能体负责理解资料与编辑内容。工具不会自行找图、生成图片或判断事实真伪。

## 给智能体一句话

将下面这段话连同资料发给能读取文件、运行 Python 的智能体。把用途换成你的实际需求。

> 请从 https://github.com/TeacherXuAI/prettyppt 安装 PrettyPPT，阅读项目根目录的 SKILL.md。根据附件做一份给潜在客户看的产品介绍，根据听众给出三种不同的内页讲法，保留数据来源。自行选一版，说明配图思路并检查每一页，交付可编辑的 PPTX、离线 HTML 和源文件。

也可以下载 [Skill 压缩包](https://github.com/TeacherXuAI/prettyppt/releases/download/v0.5.0/prettyppt-v0.5.0-skill.zip)，解压后将整个 `prettyppt` 文件夹放入智能体支持的技能目录，或直接让它读取 [SKILL.md](SKILL.md)。安装 Python 包只会提供命令行和 Python 接口，技能发现方式由各智能体决定。

PrettyPPT 在本地完成分页、渲染和导出，无需为它另配模型密钥。使用外部智能体时，资料的处理方式取决于所选智能体。

## 用命令行试一份

建议使用 Python 3.12 和虚拟环境。已安装 Git 时运行以下命令，也可以下载 Release 的 wheel 文件后用 pip 安装。

```bash
python -m pip install "git+https://github.com/TeacherXuAI/prettyppt.git@v0.5.0"
prettyppt list
prettyppt preview
```

先运行 `prettyppt preview` 看新版画廊，或用 `prettyppt preview --studio` 打开菜场和录音机案例。拿自己的资料试排时，`explore` 默认推荐三种方向。用 `generate` 直接生成一稿。不指定经典风格的普通稿默认自动匹配方向。

```bash
prettyppt explore -i materials.md --purpose "给新同事做项目培训" -o output/options --open
prettyppt generate -i materials.md --direction spatial --medium stage --review -o output/training
prettyppt generate -i brief.json -s business_review -t C1 -o output/review
```

| 生成文件 | 用途 |
| --- | --- |
| `.review.html` | 加 `--review` 生成单稿检查页。多稿比较用 `explore` 或 `compare` 打开的 index.html。 |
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

## 做自己的选样

下载源码或解压技能包后，在项目目录试下面几种用法。

```bash
prettyppt explore -i examples/recorder/brief.json --directions cinema dossier atlas -o output/options
prettyppt compare -i examples/market/A.json examples/market/B.json examples/market/E.json -o output/market
prettyppt generate -i examples/recorder/brief.json --direction editorial --medium video --review -o output/film
```

- 一份普通输入用 `explore`。已有独立策划的多份稿子，用 `compare` 生成一面选样墙。每种方案都有对应的 HTML、可编辑 PPTX 与分页源文件。
- 新方向支持 `cinema / editorial / dossier / atlas / spatial / swiss`。可按演讲、录屏、自读和会议使用 `--medium stage / video / reading / meeting`，调整文字容量与构图。与 `-t` 同用时，经典风格提供配色。只有 `-t` 或显式使用 `--direction classic` 时使用新版命名模板。
- 通过 [输入规范](references/brief.md) 指定图片角色、同机位组、标注坐标与图像取色。评审页会提示连续相近的构图、缺图、缺来源和高文字密度。它只作规则检查，仍需检查实际导出。
- 下载自己的稿件时留意备注、来源和路径。HTML 与 PPTX 已嵌入图片；复制自己生成的 .deck.json 到另一台电脑时，需一并移动图片并更新路径。

## 26 套风格与 10 个场景

[在线选模板](https://teacherxuai.github.io/prettyppt/gallery.html) · [260 份可编辑 PPTX](https://github.com/TeacherXuAI/prettyppt/releases/download/v0.5.0/prettyppt-v0.5.0-templates.zip) · [26 份放映版](https://github.com/TeacherXuAI/prettyppt/releases/download/v0.5.0/prettyppt-v0.5.0-visual.zip)

260 份示例每份 8 页，内容和数据均为虚构。每种风格选 1 套推荐场景另附整图放映稿。旧版保留在 [0.3.0 发布页](https://github.com/TeacherXuAI/prettyppt/releases/tag/v0.3.0)。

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

所有风格均能跨场景使用。`generate -t` 支持编号和完整 ID，`explore --styles` 使用编号。风格名称描述设计参考，项目与所提及的机构无官方关联。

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

## 怎样判断结果可用

- **技术验收**按整套统计。检查浏览器中每页的文字边界和碰撞、图像加载，再重新打开 PPTX 核对页数、原文字段、表格与备注。请在实际播放设备上复核字体、裁图和阅读距离。
- **选型偏好**由画廊里的「会直接用」「小改后用」「需重做」记录。评价仅留在当前浏览器，可以手动导出，工具不会自动上传。
- **交付满意度**需要使用者在拿到自己材料做成的成稿后独立评价。建议按任务记录能否直接用、是否需小改或重做，另问是否满意。报告时一并给出有效答卷数、未回复数和实际评分。90% 是目标，技术通过率和样例投票都不能替代满意度。

真实稿件的评审页底部有「评价这份成稿」。使用者可自愿下载并提供仅含版本、风格和两项选择的 JSON。按每人每任务一份去重后，把这些文件单独放在 feedback 文件夹。例如邀请了 20 位使用者，可运行以下命令。

```bash
python scripts/summarize_feedback.py --invited 20 feedback/*.json
```

## 开发与验证

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
python scripts/sync_agent_docs.py
python scripts/build_viewers.py
python scripts/build_studio.py build/studio --downloads
prettyppt gallery -o build/studio/gallery.html --pptx
python scripts/verify_templates.py --output build/examples --pptx
# 以下浏览器检查需要先安装 Playwright 和本地 Chrome 或 Chromium
python scripts/audit_editions.py --pptx-dir build/studio/templates --report build/audit.json
```

已安装 Playwright 和浏览器时，设置环境变量 `PRETTYPPT_BROWSER_TESTS=1` 可运行额外的放映版测试。`scripts/verify_templates.py --output build/visual --recommended --visual` 可生成 26 份代表性放映稿。新版示例的 7 张 AI 概念图与 3 张程序绘图见[配图说明](examples/scene-art.md)。

[MIT License](LICENSE) · [反馈问题](https://github.com/TeacherXuAI/prettyppt/issues)
