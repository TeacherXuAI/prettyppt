# PrettyPPT brief 和自由布局

顶层 `title`、非空 `sections` 必填。`purpose`、`audience`、`subtitle` 建议填写。默认 `scenario_id: auto`、`style_id: auto`、`mode: moderate`、`cover: true`。Agent 负责从原始资料提炼成 brief，CLI 负责可复现的规划与渲染。

```json
{
  "title": "一页笔记产品介绍",
  "purpose": "向潜在客户介绍产品和使用方式",
  "audience": "客户团队负责人",
  "subtitle": "把工作资料整理成可共享的笔记",
  "sections": [
    {"title": "客户当前的问题", "role": "context", "body": "项目资料分散，交接时需要重复解释。", "bullets": ["文档分散在不同位置", "最新结论难以确认"], "sources": ["产品资料.docx 第 2 节"]},
    {"title": "资料整理流程", "role": "process", "cards": [{"title": "收集", "desc": "上传项目原始资料。"}, {"title": "整理", "desc": "按主题归类并保留原文链接。"}, {"title": "共享", "desc": "把同一份笔记提供给项目成员。"}], "sources": ["产品资料.docx 第 3 节"]}
  ]
}
```

顶层 `mode` 可选 `moderate`（按内容调整）、`conservative`（保守）和 `free`（自定义）。`design`、单节的 `layout` 与 `elements` 仅用于 `free`，其他模式遇到自定义元素会报错。

## 设计选样

普通稿默认使用 `moderate`。命令行的 `--direction` 优先于 brief 顶层的 `direction`。

| 目的 | 参数和行为 |
| --- | --- |
| 按材料挑选讲法 | 保留默认设置。工具从下表六个方向推荐，`generate` 选一个，`explore` 试排三个。 |
| 指定模板 | 单独用 `-t W2` 或写 `"style_id":"W2"`。也可用完整 ID，如 `goldman_institutional`。已有方向设置时用 `--direction classic` 明确切换到新版模板。省略编号则使用该场景的默认模板。 |
| 指定讲法和配色 | 用 `--direction editorial -t C8` 采用杂志构图和 C8 色彩。六种讲法可用顶层 `palette_from` 指定本地图片，按饱和度、面积与可读性选强调色。 |
| 用一份稿试多套模板 | `prettyppt explore -i brief.json --styles W1 C4 A6 -o choices`。用不同编号，可加 `--medium meeting`。`--styles` 和 `--directions` 互斥。 |
| 用多份独立稿选样 | 保守档和自由档用 `classic`，可与其他普通稿一起执行 `prettyppt compare -i A.json B.json -o choices`。 |

`explore` 接受 `moderate` 稿。打开 `choices/index.html` 对照同一份证据在不同方案中如何呈现，核对来源、字号和裁切。选定模板后可直接使用对应的文件，也可修改输入并用 `prettyppt generate -i brief.json -t C4 --medium meeting --review -o output/talk` 导出。

| direction | 适用的选材和转折 |
| --- | --- |
| cinema | 电影叙事。交替观察全景、停顿、特写和结果。 |
| editorial | 杂志专题。尝试用一个细节或一句引文切入主题，再给出处。 |
| dossier | 调查档案。从异常回查条件和凭据。小整数可按单位呈现人物或票据。 |
| atlas | 科学图鉴。把特征、局部引线和整体对照起来。 |
| spatial | 空间追踪。沿着路径或操作过程，放大关键环节。 |
| swiss | 瑞士数据。先给差距，再用同尺度比较、数据表和行动收束。 |

`medium` 可用 stage、video、reading 或 meeting。会按介质调整文字容量、字号或画面安全区。没有指定时按 purpose 推断，缺省为会议。原文不自动删减。

六种讲法的 `storylines` 使用从 1 开始的章节序号，封面不计入。同一方向须恰好使用每一节一次。未提供顺序的方向保留输入顺序。例如三章的内容可写成 `"storylines": {"cinema":[1,2,3],"dossier":[2,1,3]}`。可参考项目内 examples/recorder/brief.json。选样时不要在页眉中写死随顺序变化的页码。

## 图片与示例

- 26 种命名模板支持顶层 `"cover_image":"images/cover.jpg"`。保留封面并指定模板，如 `"style_id":"W1"`。W1、W3、W4、W6、W7、C2、C5、C6、A1、A4、A8、A9 的封面预留图位，其余风格给图后也会安排展示。封面可能裁切，宜用主体清楚、四周有余量的图片。证据放在内页，保留原貌和出处。
- `cover_image` 和 `palette_from` 分属两种用法。前者用于命名模板的封面，后者只为六种讲法取色。内页用每节的 `image_url`。CLI 读取 JSON 时按 brief 文件所在目录解析相对路径。
- 内置 10 个场景的虚构稿用 `"is_demo":true` 显示示例标识。仅当 `is_demo` 为 `true` 时可用 `"sample_art":true` 加载随包插图。改做真实项目时删除 `sample_art`，逐项替换示例数字、图片、文案与来源，再将 `is_demo` 改为 `false`。

## 每节可用的字段

- `title` 必填，尽量短而准确。`role` 可为 `context / solution / evidence / comparison / process / business / closing`，表示叙事用途，不强制插入对应内容。
- `eyebrow` 可选的页眉短句，`footer` 可选的页脚说明。示例稿页脚保留虚构数据标识。
- `body` 字符串，`bullets` 字符串数组。长段落会分页，内容不会用省略号截掉。过长标题需由 Agent 改写。
- `cards` 的写法如 `[{"title":"名称","desc":"说明","tag":"可选标签","metric":"可选原文数值"}]`。用于并列内容或步骤。
- `metrics` 的写法如 `[{"value":"76%","label":"完成率","delta":"较上期增加 5 个百分点","subtext":"截至 6 月"}]`。value 保留单位，均来自原始资料。
- `table` 的写法如 `{"headers":["项目","当前值"],"rows":[["样本量",128],["完成率","76%"]]}`。每页自动拆分行数，支持 1–6 列。过宽或单元格过长须由 Agent 重新组织。
- `chart` 的写法如 `{"kind":"column","unit":"万元","categories":["一月","二月"],"series":[{"name":"收入","values":[20,25]}]}`。kind 为 bar/column/line，支持 1–3 组数值。自动按类别分页，保留所有数据。
- `image_url` 本地图片路径。支持 PNG/JPEG/GIF/WebP。短正文和图可放在一起，长正文及其他复杂内容可能单独分页。
- `image_role` 可选 scene 情境、product 产品、evidence 原始证据、compare 对比、diagram 图解、detail 局部、identity 视觉识别、none 不配图。情境图可能裁切。证据页应提供 `sources`。缺图时可写 `image_brief` 配合正文，选样器给补图提示。已经写明的文件路径必须有效。
- `focus` 为本地图中的标注点，例如 `[0.4,0.59]` 表示从原图左上角向右 40%、向下 59%。图鉴和空间方向按图片实际显示区域绘制引线。证据图不叠加引线。`alt` 用来描述图中内容。
- `intent` 记录让读者理解什么，`image_brief` 记录如何取景，出现在评审页。`series` 给需要保持构图的同类型页面相同的组名，适合相同口径、相同版式的连续对比。
- `sources` 字符串数组，`notes` 字符串，进入 PPTX 备注和源文件，不自动出现在观众正文。

## 自由档

单节可指定一个与内容匹配的已实现布局。

| 内容 | 可用布局 |
| --- | --- |
| 文字 | statement, report, split, editorial, brief, impact, analysis, annotation |
| 并列内容 | spotlight, ledger, feature_columns, editorial_columns, numbered_rows, contrast, matrix, quiet_columns |
| 步骤 | timeline, steps, roadmap |
| 数字 | hero_metric, metric_ledger, metric_columns, metric_editorial, metric_rows, metric_impact, metric_quiet |
| 证据 | table, chart, image |

全稿可提供 `design` 覆盖 `bg_color / text_color / accent_color / secondary_accent`，颜色为 `#RRGGBB`。整体字体由主模板选择，默认中文使用 PingFang SC，宋体风格用 Songti SC。其他设备需有可替代中文字体。

新构图使用 `elements`。画布 1440×810，常用安全区 x=88..1352、y=80..714，页码位于底部。每个元素包含 `kind, x, y, w, h`。文本另有 `text, size`（像素）、`color, bold, align`，kind 可为 text/line/rect/ellipse/image/table/chart。image 使用本地 `path`，table/chart 使用 `data`，与上方格式相同。布局器检查边界和文字容量，文字保持可编辑。

```json
{"title":"本期观察","elements":[
  {"kind":"text","x":90,"y":110,"w":1200,"h":100,"size":56,"bold":true,"text":"客户更需要清楚的交接"},
  {"kind":"text","x":90,"y":330,"w":520,"h":260,"size":35,"text":"让接手的人找到资料，也理解做出选择的原因。"},
  {"kind":"text","x":800,"y":420,"w":500,"h":180,"size":27,"text":"来自用户访谈的观察，需要进一步用试用结果验证。"}
]}
```

可给每节设置 `background` 为 #RRGGBB。文本的 size 范围 12–320，line_height 为不小于字号的像素值。font 可用 PingFang SC、Songti SC、Arial、Georgia 或 Helvetica Neue。文字、图片和图形可指定中心顺时针旋转角度 rotation（-180 到 180），图片可用 crop 布尔值控制居中满裁。旋转后需额外检查边缘。放映与可编辑稿依赖本机字体。

自由布局不会自动执行代码、访问远程 URL 或将用户资料发送给模型服务。自定义元素必须带实际内容，不能只提供“做漂亮一些”的布局描述。

## 指定页数与检查

`generate --review` 增加逐页评审页，可结合配图建议、构图重复和来源提示修改稿件。默认由实际资料量决定页数。`--pages N` 是严格的页数断言，包含封面。N=1 默认不加封面。若实际需要更多页，CLI 给出所需页数并退出。Agent 应编辑 brief 的段落与结构后重试。不要删除用户要求保留的证据。

最终 `.deck.json` 是已分页的可编辑结构，可替换同一结构中的文字与数值，用 `prettyppt render` 重导出。要增删章节或把图表与正文、表格等混合到同一节，请修改 brief 后重新执行 `generate`，由排版器分配页面。生成 HTML 后实际打开逐页看，PPTX 用可用的演示文稿渲染器检查。跨平台字体与渲染器可能造成轻微差异。

## 画廊选型与评价

运行 `prettyppt preview` 打开新版画廊。旧命令 `prettyppt preview --classic` 效果相同，`prettyppt preview --studio` 打开菜市场案例。

先选场景，比较连续内页，可选至多三套对照，切换到指标页或对比页，再用黑白模式看阅读顺序。点开一套，使用「用我的资料」复制提示词或命令。可下载示例 JSON 和 HTML。需要逐套下载可编辑稿时，用 `prettyppt gallery -o gallery/index.html --pptx` 生成带附件的画廊，保留旁边的 `templates/`。

评价由试用者自愿选择「会直接用」「小改后用」或「需重做」。同一模板保留当前选择，再点一次可撤销。记录留在本机，存储不可用时只在本页保留。手动点「导出评价」生成 JSON，含版本、画廊类型、模板 ID 和选项，不自动上传。

导出记录按模板计数，无法据此识别独立人数。报告时给出试用任务、有效评价数和三档各自数量。若合并前两档，明确写作“可直接使用或小改后使用的占比”。画廊偏好、真实交付满意度和自动化测试通过率分别统计，不能用其中一项推算另外两项。


## 真实交付的评价

用 `generate --review` 打开非示例稿的评审页，向实际使用者提供该页。对方可选择「评价这份成稿」，分别回答可用性和是否满意。下载的 JSON 包含版本、风格编号和两项选择，需由对方主动提供。不要把整份评审页作为问卷回传，它包含演示内容。每位使用者每项任务只保留一份最终评价。将收回的 JSON 单独放入目录，按实际邀请人数运行 `python scripts/summarize_feedback.py --invited 20 feedback/*.json`。不要把技术测试或画廊样例投票算成交付评价。
