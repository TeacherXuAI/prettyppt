# 画廊用图

画廊只有在示例输入同时开启 `is_demo` 和 `sample_art` 时，才会按场景使用内置概念图。示例中的图片、组织和数据请勿用作商业背书、实拍凭证或调查结果。

## 为自己的稿件配图

| 页面 | 建议准备的材料 | 画面安排 |
|---|---|---|
| 开场 | 一项核心产品或一个能交代时间与地点的场景 | 用本地 `cover_image`，主体居中，四周留裁切余量。没有图片可保留文字和矢量构图。 |
| 问题 | 能看出具体困难的操作瞬间或场景远景 | 让观众先看清人、物和环境的关系。 |
| 方案 | 单个部件的近景、关键步骤或分解图 | 一页讲清一个变化，可用 `focus` 指向观察位置。 |
| 证据 | 原始截图、运行记录、测试条件、样本与来源 | 用 `image_role: evidence`，保留全图。数据用可编辑表格和图表呈现。 |
| 比较 | 同一位置、比例和视角的前后图 | 用相同 `series` 保持构图，对齐尺度和日期。 |
| 结尾 | 明确下一步、责任人和时间 | 可以只留正文。 |

## 程序绘图

融资、研究和经营评审分别使用工作流、点群、交付路线概念图。原始绘图函数见 [scene-plates.js](scene-plates.js)。点位、形状及路线均为示意。可在支持 Canvas 的空白网页中执行该函数，传入场景 ID，得到 JPEG 的 Base64 内容。

## 七张 AI 概念图的创作提示词

以下提示词用于制作静态示例素材。普通导出流程不会请求图像服务。

### product_launch

A masterful medium-format studio photograph of a single fictional pair of sculptural titanium over-ear active-noise-cancelling headphones. Widescreen, landscape 16:9, symmetrical centered, hero object floats on a deep midnight charcoal navy seamless studio sweep. The ear cups are broad brushed titanium circular discs with a fine radial texture, dark supple cushions, a slender arched padded headband and precision milled metal yokes, a discreet tiny orange faceted button. Crisp side view tilted three quarters reveals the inside of one ear and smooth circular exterior of the other. Exquisite softbox highlights tracing a crisp silver contour, cinematic, premium audio industrial design, tactile, confident, editorial. Object complete, contained in center 49 percent of frame width and centered 74 percent of height. Generous dark negative space. No branding, no text or lettering, no hands, no logos, no diagrams.

### brand_proposal

Exquisite still life photograph art directed for a premium contemporary Chinese mountain tea atelier. In the middle of a widescreen 16:9 frame, a soft pale-celadon unbranded cylindrical paper tea cup with a dark pine green round lid, wrapped with a delicately embossed ivory sleeve that has a two-ink abstract woodblock landscape of green mountains and one tiny vermilion sun, absolutely no lettering. A clear low glass of honey amber tea next to it. The pair sit on split slate stone with one sprig of tea leaves, surrounded by soft moss. Muted olive backdrop and crisp leaf shadows, filtered afternoon sunlight from top left, analog film, editorial brand photography, expensive art direction and particularly tactile paper. Objects in center 46 percent of width, center 70 percent of frame height, free space at edges for flexible crop. No logos, absolutely no text, no watermark or writing.

### keynote_speech

Exceptional cinematic widescreen 16:9 photorealistic editorial still. Looking over the shoulder of one young adult East Asian architect in a dark indigo cotton overshirt, seen only from behind, seated in a warm compact design studio at blue hour. They are building a wonderfully detailed three-dimensional cut-paper model of an old Chinese alley, tiny roof tiles, staircases and little glowing amber shop windows. At center, their right hand delicately holding fine silver tweezers adding one tiny window. A laptop glows softly behind showing a blurred 3D architectural model, roll of tracing paper in the foreground, distant cool city lights. Focus on intricate tabletop alley at center with human and old town connected. Muted ink blue and amber balance, natural dust in the light, atmospheric but absolutely realistic. Photographed by an architectural magazine, medium format film grain. Central 45 percent holds key elements for tight crop. No legible text, no logo, no watermark.

### annual_review

A real-world medium-format architectural photograph of a compact, beautifully designed, modern neighborhood grocery store at dusk in a contemporary East Chinese city. Seen straight on across the street, symmetrical rows of fruit, wooden fixtures and fluorescent lights glowing warm through tall glass windows, strong cobalt blue tiled frontage with a bold orange fabric awning, one blurred cyclist riding in front. Keep the grocery storefront in the center of the frame with its surroundings trailing off to either side. Shot by an urban editorial photographer on medium-format film, a gentle combination of teal and burnt orange. Understated, credible, realistic reportage, square-on perspective. Wide 16:9 landscape. No words, no signs or letters or brands, no watermark.

### training_deck

A tactile editorial photo of an ongoing retrospective workshop at an adult design school. Top-down flat lay on pale blond plywood. Two adult human hands from opposite edges of the picture are working on the desk, one with a fine black marker, one rearranging small square sticky notes organized as a trail, color-coded warm apricot, muted matcha green, ivory and yellow. Exactly in the center a folded, large blank ivory sheet has just three big hand drawn incomplete circles with a rough arrow linking them, no words, no characters. A few plain adhesive colored dots, green washi tape, leafy natural sun shadow, soft morning window light, crisp tactile pencil texture. Carefully curated calm Kinfolk style. Wide 16:9; focus action in the middle 50% of the composition. No text, no typography, no watermarks, no screens.

### portfolio

High-end design studio editorial still life of an original bold contemporary Swiss graphic design identity collection. A stack of square electric cobalt blue thick books with a huge white abstract five-petal geometric asterisk mark blind debossed and printed on the cover, a small matte orange risograph zine with the same blue asterisk, premium cream textured paper box, a few overlapping print proofs of colored circles and stripes. Photographed top-down at a slight angle on warm pale grey studio background, in sharp raking sunlight with distinct diagonal shadows. Flawless minimal art direction like a professional design portfolio case study. No typography, no text, no words, no alphabet, no watermark, no logos from existing brands. All items grouped centrally, ample negative space. Landscape 16:9.

### strategy_deck

Directly overhead real documentary aerial view of an enormous oceangoing container ship, entering a deep midnight teal ocean from the lower left diagonally toward the upper right. The sharp bow in the exact center of the frame is flanked by two fans of pure white rippling waves. Perfectly repeated tiny stacked red ochre, rust, teal, ivory and mustard cargo containers. Dramatic aerial editorial photography for a global supply chain strategy report, clear strong composition, dynamic yet minimalistic, realistic sense of texture and scale. Wide cinematic 16:9 frame, important subject in central 60%, no type, no letters, no watermarks.
