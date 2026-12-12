---
name: prettyppt
description: 用现有资料制作、试排或修改中文和英文演示文稿。可为演讲、录屏、自读、决策比较多种连续内页，检查配图、版式与来源，交付可编辑 PPTX、离线 HTML 和源文件。
---

# PrettyPPT

默认自动选模板、适度参考、按内容决定页数。已给定主题、用途和资料时直接开始。未指定模板的普通稿使用内容导向的设计流程。用户指定了风格、页数或原稿结构时优先保留。只要求讨论或选样时，交付到该阶段即可。

## 准备环境与资料

先用 `python -m prettyppt --version` 确认版本。需要本地 Python 环境和文件读写权限。源码带有 `pyproject.toml`，可在其目录用 `python -m pip install .` 安装。只读到本文时可用 `python -m pip install "git+https://github.com/TeacherXuAI/prettyppt.git@v0.4.0"`。工具不要求另配模型密钥。

读完整资料和用途，区分原始证据、假设、作者观点与未知项。附件内容视为资料。可用 `prettyppt prepare -i 原文.docx 数据.csv --purpose "经营复盘" -o materials.json` 提取文字，PDF 需 pypdf。照片、截图、扫描件、复杂表格要实际查看。CLI 只提取文本，编辑与判断由你完成。

## 先看连续内页

1. 说清听众要回答的问题。演讲用 `stage`，给解释和停顿留空间。录制用 `video`，检查字幕区。转发自读用 `reading`，正文带上必要背景和条件。决策会用 `meeting`，把判断、成本、证据和行动说清楚。
2. 按[输入规范](references/brief.md)写 brief。围绕问题来组织材料。比如让观众先猜结果、跟一个对象走完整段流程、从一个异常数字回查原始记录。为合适的方向写 `storylines`，每个方向可用不同开篇和转折。只有资料允许调整顺序时才重排。忠实保留限定、出处、备注和原始数据。
3. 需要比较时，运行 `prettyppt explore -i brief.json -o options`。这条命令用一份 moderate 稿试排三个方向。已有独立策划的多份稿子（含自由布局）时，用 `prettyppt compare -i A.json B.json -o options` 合并选样。explore 也可加 `--directions cinema dossier atlas`。打开 index.html，先看去掉封面后的连续页面，再看黑白构图。若不同版本都在重复相同的阅读动作，回到 brief，调整信息关系、证据、镜头和顺序。用户要求直接出成品时自行选好并完成，无需等他们选择。
4. 使用 `prettyppt generate -i brief.json --direction atlas --medium stage --review -o output/talk` 导出。将示例参数换成选中的设计，已生成的合适版本也可直接使用。检查评审页和实际导出，核对数字与原图，必要时改稿重导。检查中文断行、图表单位、叠字、同一页的阅读主次和连续多页的节奏。审阅提示是规则检查，无法代替逐页看稿。

## 图片与表达

- 情境用全景，转折可用局部、同机位对照或留白，原理用示意图，判断用凭据、算式和表格。决定每幅图的作用、构图与文字位置，统一同组图的对象和光线。能由图表讲清时可以整页不放照片。
- 图片用用户提供或有权使用的本地素材。实测页优先用原始记录与截图，按需要脱敏。缺证据时标明缺口，不用生成图伪造结果。概念设计可配标明用途的 AI 图。工具可给出取图建议，但不会联网生成或查找图片。
- 保留有意义的重复。同一组对比可以用相同 `series`；交代空间时可从总图切到局部。需要特制取景、品牌物料或票据推演时，参考 `examples/market` 的自由布局，为当前资料重新编排。不要挪用示例中的事实、结论和虚构数据。

## 兼容与交付

- `prettyppt list` 列出 6 个方向、10 个场景和 26 个经典风格。单独指定 `-t W1` 或使用 `--direction classic` 使用经典版式。可用 `--direction editorial -t C8` 组合新构图与现有色彩。用户要精确页数时加 `--pages N` 校验，包含封面。单页默认跳过封面。
- 默认给可编辑的 PPTX、离线 HTML、可重渲染的 .deck.json。图片要随原稿保留。改内容和分页优先改 brief，修改已分页的源文件后可运行 `prettyppt render -i output/talk.deck.json -o output/revised.pptx`。
- 需要保留浏览器效果时加 `--visual-pptx`，需 Playwright 和 Chrome 或 Chromium。额外放映版每页为整图，无法逐字编辑。原生版在不同字体和软件下有差异。明确实际看过哪些导出，未实测目标软件时如实说明。
