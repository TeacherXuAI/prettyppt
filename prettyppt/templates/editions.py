"""Reading paths for stable gallery codes, shared by HTML and editable slides."""
from typing import NamedTuple


class Edition(NamedTuple):
    name: str
    principle: str
    photo: str
    story: str
    next_page: str
    close: str
    table: str
    image_direction: str


# Independent choices for an illustrated opener, argument, follow-up and decision.
EDITIONS = {
    "W1": Edition("钛黑舞台", "用大字给出判断，向下展开依据，最后留一句行动。", "bleed", "stage", "ledger", "echo", "right", "cinema"),
    "W2": Edition("机构备忘录", "把论点放在卷首，左栏定调，沿细线逐条核查。", "inset", "ledger", "margin", "register", "top", "dossier"),
    "W3": Edition("产品手册", "用产品大图建立尺度，让功能、使用路径与下一步各占一页。", "left", "route", "index", "stage", "left", "atlas"),
    "W4": Edition("杂志跨页", "用裁切大图、偏心标题和窄栏图注形成杂志跨页。", "spread", "margin", "essay", "fold", "foot", "editorial"),
    "W5": Edition("报刊头版", "把核心结论做成通栏头条，下方分栏展开事实。", "lead", "index", "ledger", "banner", "rule", "swiss"),
    "W6": Edition("工业规格", "以粗线切出规格区，用编号对齐对象与参数。", "spec", "register", "banner", "route", "rule", "spatial"),
    "W7": Edition("荧光对页", "用整面反白强调立场，另一面保留展开论据的空间。", "bleed", "fold", "stage", "banner", "left", "swiss"),
    "W8": Edition("深海信号", "从暗底的单点信号进入，沿路径读完关键节点。", "signal", "route", "echo", "margin", "right", "spatial"),
    "C1": Edition("团队执行册", "把工作拆成清单，用侧栏和行号标出责任与交付。", "inset", "register", "route", "ledger", "left", "dossier"),
    "C2": Edition("橙色战报", "用大面积色块强调结果，逐条说明差距和动作。", "flash", "banner", "fold", "register", "rule", "swiss"),
    "C3": Edition("公文正章", "居中标题配平直的正文栏，按议题、依据和安排展开。", "window", "echo", "register", "index", "center", "dossier"),
    "C4": Edition("决策矩阵", "先读判断，再沿同一基线比较条件、证据和取舍。", "lead", "ledger", "index", "route", "top", "swiss"),
    "C5": Edition("抹茶讲义", "小幅图版和明晰的步骤交替，给课堂讲解留出停顿。", "inset", "essay", "route", "echo", "foot", "atlas"),
    "C6": Edition("轻松对话", "用面对面的两栏组织问题和回答，结尾回到一句邀请。", "left", "fold", "route", "echo", "center", "atlas"),
    "C7": Edition("黑金账页", "金色细线划分摘要和分项，数字沿账页基线对齐。", "spread", "ledger", "register", "essay", "right", "dossier"),
    "C8": Edition("东方留白", "从右侧题签读向左侧注释，以疏密和留白分出主次。", "album", "margin", "echo", "essay", "right", "editorial"),
    "A1": Edition("胶片手记", "留出相纸白边，把正文和观察笔记放在取景框外。", "film", "essay", "margin", "stage", "foot", "cinema"),
    "A2": Edition("陶土沙龙", "以小图和偏心题字开场，用安静的长栏收束观点。", "inset", "margin", "fold", "echo", "center", "editorial"),
    "A3": Edition("酒红画刊", "酒红题头和浅色纸面交替，分栏展开提案。", "spread", "banner", "essay", "index", "foot", "editorial"),
    "A4": Edition("森林标本", "在深绿底上陈列细部，用旁批和索引建立对应。", "left", "essay", "index", "margin", "left", "atlas"),
    "A5": Edition("海上日落", "让横向图景与醒目断句交替，留足远距离阅读空间。", "window", "stage", "essay", "fold", "center", "cinema"),
    "A6": Edition("几何构成", "用原色和垂直分割组织信息，模块大小服从主次。", "bauhaus", "fold", "index", "register", "rule", "swiss"),
    "A7": Edition("午夜荧光", "黑底高亮关键词，短句和编号沿不同轴线推进。", "bleed", "stage", "route", "banner", "left", "spatial"),
    "A8": Edition("玫红海报", "用饱满的海报标题抓住视线，留出明亮的说明区。", "poster", "echo", "banner", "fold", "center", "cinema"),
    "A9": Edition("翠绿画报", "大图与题签左右呼应，再用反白横幅总结。", "inset", "index", "margin", "banner", "foot", "editorial"),
    "A10": Edition("电蓝跑道", "平行线引导视线，从起点沿编号读到行动。", "track", "route", "banner", "stage", "rule", "spatial"),
}
