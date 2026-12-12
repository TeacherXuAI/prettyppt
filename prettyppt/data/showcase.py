"""Rich, explicitly fictional showcase briefs across ALL 10 business scenarios.

These briefs exist so that every visual style can be judged with authentic,
domain-matched copy, KPIs, comparison tables, and roadmaps across all 8 slides
(cover + 7 continuation pages). They are never merged into a user's real deck;
rendered outputs always carry the "演示示例" notice.
"""
from copy import deepcopy

SRC = ["虚构演示资料：仅用于展示场景与版式"]

PITCH = dict(
    title="FlowAI 融资路演",
    subtitle="新一代企业级 AI 智能体工作流操作系统 · A 轮融资 3,000 万美元",
    audience="SERIES A · $30,000,000 · 2026",
    purpose="向投资人介绍公司并争取 A 轮投资",
    scenario_id="pitch_deck",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · PROBLEM & INDUSTRY BOTTLENECK",
            title="企业核心流程正被碎片化工具拖慢",
            body="一家 500 人规模的企业平均使用 37 个 SaaS 工具，跨系统的审批、对账与交接仍高度依赖人工复制粘贴，数字化工具未能转化为端到端生产力。",
            bullets=[
                "高频重复损耗：员工每周约 9.3 小时消耗在跨系统数据搬运上",
                "传统 RPA 脆弱：脚本实施周期长达 8 周，界面微调即需重写",
                "通用 AI 缺执行：仅停留在对话问答，缺乏权限治理与可靠执行",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · PRODUCT ARCHITECTURE & SOLUTION",
            title="一句话构建可编排可审计的工作流",
            cards=[
                dict(tag="LAYER 01 · 语义编排", title="自然语言建流程", desc="用业务语言描述需求，自动生成可视化流程图与权限设置。", metric="5 分钟"),
                dict(tag="LAYER 02 · 生态连接", title="连接 400+ 系统", desc="预置 ERP、CRM、财务与协同连接器，内网网关秒级接入。", metric="400+"),
                dict(tag="LAYER 03 · 安全治理", title="可审计自动执行", desc="每一步均保留完整快照、沙箱隔离与人工确认，满足合规。", metric="99.98%"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · TRACTION & NORTH-STAR METRICS",
            title="18 个月从 0 到 2,400 家企业客户",
            metrics=[
                dict(value="$1.2M", label="月经常性收入 MRR", delta="环比 +18.4%", subtext="年化 ARR 突破 $1,440 万"),
                dict(value="2,400+", label="企业级付费客户", delta="同比 +210%", subtext="头部大客户占比达 38%"),
                dict(value="142%", label="净收入留存 NRR", delta="行业前 5% 分位", subtext="随业务量自动扩购席位"),
                dict(value="3.2%", label="年化客户流失率", delta="同比下降 2.1pct", subtext="深度嵌入核心业务具备高壁垒"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · COMPETITIVE LANDSCAPE & MOAT",
            title="代际架构优势：兼顾理解与确定性",
            table={
                "headers": ["评估维度", "传统 RPA", "通用 AI 助手", "FlowAI 工作流"],
                "rows": [
                    ["上线周期", "6–12 周专职实施", "无法直接上线", "1–3 天自助上线"],
                    ["流程变更", "需工程师重写脚本", "依赖人工干预", "自然语言实时修改"],
                    ["执行可靠", "规则内高但易崩溃", "结果不稳定", "99.98% 可靠可回滚"],
                    ["审计合规", "仅基础执行日志", "黑盒无内网隔离", "零信任全链路日志"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · BUSINESS MODEL & UNIT ECONOMICS",
            title="基础席位订阅与执行量阶梯计费",
            body="基础订阅覆盖平台与连接器，执行量超出部分按阶梯计费，客户规模扩大时收入自然增长（LTV/CAC 达 6.8x）。",
            bullets=[
                "企业年度订阅（占比 62%）：平均客单价 $4.8 万/年，毛利率 82%",
                "执行量扩展包（占比 28%）：跨部门扩展带动次年 142% 净留存",
                "行业生态分成（占比 10%）：渠道伙伴带来 31% 新增客户商机",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · PRODUCT ROADMAP & MILESTONES",
            title="未来 18 个月研发与商业化路线图",
            cards=[
                dict(tag="2026 Q4 · 引擎升级", title="多智能体调度引擎 2.0", desc="分布式并发调度内核与全栈私有化部署容器包正式上线。", metric="提速 3.5x"),
                dict(tag="2027 Q1 · 行业深耕", title="三大行业套件规模交付", desc="推出高端制造、财务共享、零售运营三大行业标准模板库。", metric="120+ 模板"),
                dict(tag="2027 Q2 · 全球生态", title="出海拓展与应用商店", desc="进入亚太与北美市场，开放第三方开发者工作流插件商店。", metric="海外 >25%"),
                dict(tag="2027 Q4 · 全面盈利", title="ARR 突破 5,000 万美元", desc="付费企业突破 6,000 家，全面实现自由现金流转正与经营盈利。", metric="$50M ARR"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · INVESTMENT ASK & USE OF PROCEEDS",
            title="本轮融资 3,000 万美元共筑生产力",
            body="本轮融资 3,000 万美元（投后估值 1.5 亿美元），资金 45% 投入核心研发、35% 用于商业化拓展、20% 用于全球生态建设。",
            bullets=[
                "45% 核心引擎研发（$1,350 万）：多智能体规划与低延迟私有化内核",
                "35% 商业化与交付（$1,050 万）：头部 500 强企业覆盖率提升 3 倍",
                "20% 全球生态合规（$600 万）：完成全球安全认证并扶持 500+ 伙伴",
            ],
        ),
    ],
)

ANNUAL_REVIEW = dict(
    title="2026 年度经营复盘报告",
    subtitle="华东消费零售事业群全年业绩总结 · 效率跃升与 2027 增长蓝图",
    audience="ANNUAL REVIEW · FY 2026 · BOARD REPORT",
    purpose="向董事会与核心管理层汇报年度经营结果与下年计划",
    scenario_id="annual_review",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · ANNUAL HEADWINDS & DIAGNOSIS",
            title="存量竞争加剧下的三大经营拷问",
            body="2026 年线下客流增速放缓、流量采买成本同比抬升 28%，事业群通过重构会员复购与供应链周转，成功守住利润底盘并实现逆势增长。",
            bullets=[
                "获客成本攀升：公域拉新单客成本同比上升 28%，倒逼私域深耕",
                "区域表现分化：核心一二线门店坪效领先，下沉新店爬坡期偏长",
                "库存周转承压：爆品断货与长尾滞销并存，亟需动态补货机制",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · THREE STRATEGIC WINS IN 2026",
            title="三大关键战役夯实全年经营基本盘",
            cards=[
                dict(tag="WIN 01 · 商品力重塑", title="核心大单品矩阵升级", desc="淘汰 32% 低动销 SKU，聚焦 18 款高毛利明星单品，毛利率提升 4.6pct。", metric="+4.6pct"),
                dict(tag="WIN 02 · 全域会员", title="黑金会员体系重构", desc="打通门店企微与小程序权益，高净值会员年复购频次提升至 6.4 次。", metric="6.4 次/年"),
                dict(tag="WIN 03 · 柔性履约", title="区域中心仓当日达", desc="上线智能销量预测与自动补货，全国库存周转天数由 49 天降至 31 天。", metric="31 天"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · FY2026 SCORECARD & KEY METRICS",
            title="超额达成全年目标，净利创历史新高",
            metrics=[
                dict(value="¥18.6亿", label="全年总营收", delta="同比 +34.2%", subtext="超额完成年初 ¥15.8 亿目标"),
                dict(value="118%", label="KPI 目标达成率", delta="连续 4 季达标", subtext="三大业务线全部跑赢预算"),
                dict(value="21.4%", label="经营净利润率", delta="同比 +3.8pct", subtext="供应链降本贡献 60% 增量"),
                dict(value="94.2%", label="核心会员满意度", delta="NPS 提升 14 分", subtext="私域复购收入占比达 52%"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · BUDGET VS ACTUAL PERFORMANCE",
            title="各业务板块预算达成与同比对照",
            table={
                "headers": ["业务板块", "2025 实际", "2026 预算", "2026 实际达成"],
                "rows": [
                    ["直营旗舰门店", "¥6.8 亿", "¥7.5 亿", "¥8.9 亿 (+31%)"],
                    ["全域电商与私域", "¥4.9 亿", "¥5.8 亿", "¥6.8 亿 (+39%)"],
                    ["企业集采大客户", "¥2.1 亿", "¥2.5 亿", "¥2.9 亿 (+38%)"],
                    ["库存周转天数", "49 天", "38 天", "31 天 (优于目标)"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · LESSONS LEARNED & COST STRUCTURE",
            title="直面短板：2026 未达预期的三项反思",
            body="坚持实事求是复盘原则，除核心业绩增长外，新开下沉门店爬坡周期与跨区人才梯队建设仍滞后于年初预期，列为 2027 头号改进项。",
            bullets=[
                "下沉新店选址模型偏乐观：6 家新店前两季度未达盈亏平衡线",
                "大促节奏与仓配联动不足：双十一高峰局部区域履约延迟 18 小时",
                "店长梯队培养速度滞后：储备店长缺口 24 人，制约华南扩张",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · FY2027 QUARTERLY EXECUTION PLAN",
            title="2027 年度目标 ¥24 亿与四季度节奏",
            cards=[
                dict(tag="2027 Q1 · 选址校准", title="单店模型 2.0 升级", desc="上线热力图选址与精益装修标准，新店回本周期压缩至 11 个月。", metric="11 个月"),
                dict(tag="2027 Q2 · 旺季攻坚", title="夏季新品与联名破圈", desc="联合头部设计师推出 4 款限定系列，拉动新客转化率提升 25%。", metric="+25% 拉新"),
                dict(tag="2027 Q3 · 区域复制", title="华南与西南双极扩张", desc="新增 45 家高质量门店，同步启用成都与广州区域前置仓。", metric="+45 门店"),
                dict(tag="2027 Q4 · 冲刺收官", title="年度营收跨越 ¥24 亿", desc="会员总量突破 600 万，全域数字化运营降本 1.2 亿元。", metric="¥24 亿"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · 2027 COMMITMENT & RESOURCE ASK",
            title="稳底盘、提人效、赢战 2027 新征程",
            body="恳请董事会批准 2027 年度 1.6 亿元战略资本开支预算，重点投入华南华西建店、智能供应链升级与店长学院培养计划。",
            bullets=[
                "预算审批：批准 ¥1.6 亿年度资本开支与前置仓租赁授权",
                "组织保障：启动百名储备店长加速营，打通一线晋升通道",
                "治理机制：建立月度经营红绿灯看板，确保 Q1 开门红",
            ],
        ),
    ],
)

PRODUCT_LAUNCH = dict(
    title="Aura X1 空间音频耳机发布",
    subtitle="声学边界，从此无界 · 航天钛金腔体与自研双核空间降噪芯片",
    audience="PRODUCT KEYNOTE · AURA X1 · AUTUMN 2026",
    purpose="面向媒体、渠道商与消费者发布年度旗舰硬件新品",
    scenario_id="product_launch",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · THE ACOUSTIC CHALLENGE",
            title="为什么传统旗舰降噪耳机总在妥协？",
            body="过去十年，头戴式耳机始终困在「强降噪必闷耳、高解析必沉重、长续航必妥协音质」的不可能三角中。用户值得一次彻底的声学重构。",
            bullets=[
                "耳压闷胀感：传统密闭腔体在 -40dB 降噪下易引发耳膜疲劳",
                "佩戴负重感：金属机身动辄 320g 以上，长途飞行两小时即压头",
                "空间声场假：纯软件算法模拟空间音频，头部转动延迟高达 65ms",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · THREE BREAKTHROUGH INNOVATIONS",
            title="三大自研黑科技，重塑旗舰听觉标准",
            cards=[
                dict(tag="ACOUSTIC 01 · 声学引擎", title="A3 双核空间降噪芯片", desc="每秒 96,000 次环境声采样，实现 -52dB 深海级宽频降噪且零耳压。", metric="-52dB"),
                dict(tag="CRAFT 02 · 轻盈材质", title="198g 航空级钛金头梁", desc="CNC 一体精雕钛金属骨架搭配记忆云感蛋白皮，全天佩戴如若无物。", metric="198g"),
                dict(tag="AUDIO 03 · 无损传输", title="超宽带无损空间声场", desc="6 轴陀螺仪 0.02s 实时头部追踪，把录音棚母带声场装进双耳。", metric="0.02s"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · LAB BENCHMARK & PERFORMANCE",
            title="实验室与盲听评测四项核心指标登顶",
            metrics=[
                dict(value="-52dB", label="最大主动降噪深度", delta="较上代 +12dB", subtext="4kHz 人声频段消除率 91%"),
                dict(value="48h", label="开启降噪综合续航", delta="快充 5 分听 4h", subtext="跨洋长途往返全程免充电"),
                dict(value="198g", label="整机轻量化重量", delta="行业最轻旗舰", subtext="较同级产品减重 38%"),
                dict(value="0.02s", label="空间头部追踪延迟", delta="无感零眩晕", subtext="支持 24bit/192kHz 母带无损"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · FLAGSHIP SPEC COMPARISON",
            title="硬核规格直面对比：跨代领先体验",
            table={
                "headers": ["核心体验指标", "主流竞品 S", "主流竞品 M", "Aura X1 旗舰版"],
                "rows": [
                    ["主动降噪深度", "-42dB", "-45dB", "-52dB 零耳压"],
                    ["整机重量", "254g (塑料)", "384g (铝合金)", "198g (航空钛金)"],
                    ["降噪开启续航", "30 小时", "20 小时", "48 小时超长续航"],
                    ["无损空间传输", "蓝牙有损压缩", "封闭单生态", "全平台超宽带无损"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · SCENARIOS & PRICING LINEUP",
            title="覆盖通勤、创作与差旅，全系 ¥2,499 起",
            body="提供钛原色、午夜曜石、森雾青三款配色，无缝支持手机、电脑与车载双设备秒切，并开放 14 天无忧深度试听服务。",
            bullets=[
                "Aura X1 标准版 ¥2,499：全系标配 A3 芯片与 48h 续航，10 月 15 日开售",
                "Aura X1 Studio 专业版 ¥2,999：附赠低延迟监听发射器，专攻音频创作者",
                "首销专属礼遇：前 5,000 名预定赠航空铝便携盒 + 2 年意外碎损保",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · LAUNCH & CHANNEL ROLLOUT",
            title="全球发售节奏与线下声学体验计划",
            cards=[
                dict(tag="10 月 15 日 · 首发预售", title="官网与主流电商开启预定", desc="全平台开放 1 元锁单权益，优先锁定首批钛原色限量现货。", metric="首批 3 万台"),
                dict(tag="10 月 22 日 · 线下体验", title="全国 120 家声学快闪店", desc="在一二线核心商圈打造静音舱实测区，邀请乐迷现场盲听对比。", metric="120 城门店"),
                dict(tag="11 月 01 日 · 生态联动", title="固件 OTA 空间音频 2.0", desc="推送个性化耳道声学扫描与多人影院共享模式，持续常用常新。", metric="免费 OTA"),
                dict(tag="12 月 · 全球出海", title="登陆东京、伦敦与旧金山", desc="进入海外高端百货与专业音频买手店，冲击全球高端份额前五。", metric="18 个国家"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · EXPERIENCE AURA X1 TODAY",
            title="此刻，戴上 Aura X1 听见未曾听见的世界",
            body="Aura X1 将于今晚 20:00 正式开启全渠道预售，欢迎媒体与嘉宾前往展厅静音体验区，亲耳验证 -52dB 的静谧奇迹。",
            bullets=[
                "今晚 20:00 官网与授权门店同步开启预售（¥2,499 起）",
                "现场展区开放 40 组实机静音舱，支持个人耳道声学定制",
                "媒体评测机已备妥，扫码即可预约 1 对 1 声学工程师专访",
            ],
        ),
    ],
)

RESEARCH_REPORT = dict(
    title="2026 企业生成式 AI 白皮书",
    subtitle="覆盖 12 大行业、1,200 家中大型企业的真实渗透率、ROI 与治理洞察",
    audience="INDUSTRY RESEARCH · 1,200 ENTERPRISES · 2026",
    purpose="向行业决策者、客户与研究团队发布权威行业研究报告",
    scenario_id="research_report",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · RESEARCH SCOPE & METHODOLOGY",
            title="跨越概念验证：AI 步入规模化价值检验期",
            body="本报告联合三家行业研究机构，耗时 6 个月追踪 1,200 家营收超 1 亿元的企业，严格区分「试点演示」与「核心生产环境稳定运行」两类口径。",
            bullets=[
                "样本覆盖均衡：制造 26%、金融 22%、零售消费 20%、医疗与能源 32%",
                "交叉验证机制：结合 CIO 问卷、真实系统调用日志与财务成本审计",
                "核心结论前置：68.4% 企业已进入生产阶段，但仅 21% 实现正向净收益",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · THREE STRUCTURAL FINDINGS",
            title="深度调研揭示的三大行业分化规律",
            cards=[
                dict(tag="FINDING 01 · 场景收敛", title="高频刚需场景率先跑通", desc="智能客服、代码辅助、财务单据核验与营销内容生成贡献了 74% 的真实 ROI。", metric="74% 占比"),
                dict(tag="FINDING 02 · 数据壁垒", title="私域知识治理决定上限", desc="投入超 30% 预算做数据清洗与知识图谱的企业，模型准确率高出均值 2.8 倍。", metric="2.8x 精度"),
                dict(tag="FINDING 03 · 架构演进", title="大小模型协同成为主流", desc="单一超大模型成本过高，81% 领先企业转向「路由网关 + 垂类小模型」混合架构。", metric="降本 62%"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · QUANTITATIVE SURVEY BENCHMARKS",
            title="1,200 家企业核心调研基准数据一览",
            metrics=[
                dict(value="1,200家", label="有效企业调研样本", delta="覆盖 12 大行业", subtext="其中 500 强及上市公司占 34%"),
                dict(value="68.4%", label="生产环境渗透率", delta="同比 +29.5pct", subtext="较 2024 年概念阶段翻倍"),
                dict(value="3.4x", label="头部企业平均 ROI", delta="前 20% 领先组", subtext="聚焦端到端业务闭环改造"),
                dict(value="14周", label="标杆场景平均回本", delta="缩短 45%", subtext="得益于开源模型与轻量化工具"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · CROSS-INDUSTRY MATURITY MATRIX",
            title="四大核心行业 AI 落地成熟度横向对比",
            table={
                "headers": ["行业领域", "生产渗透率", "首选高回报场景", "主要落地瓶颈"],
                "rows": [
                    ["金融与保险", "82%", "投研摘要 / 合规风控审查", "强监管与数据不出域"],
                    ["零售与电商", "76%", "商品内容生成 / 智能导购", "跨渠道归因口径割裂"],
                    ["高端制造业", "58%", "工艺排产优化 / 质检视觉", "OT 设备数据孤岛严重"],
                    ["医疗与医药", "44%", "病历结构化 / 靶点文献检索", "幻觉容忍度极低与伦理"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · LIMITATIONS & RISK BOUNDARIES",
            title="研究局限说明与企业落地三大风险警示",
            body="客观揭示调研边界：受访样本偏向数字化基础较好的中大型企业，小微企业渗透率预计低 25–30 个百分点；同时数据安全成为最大否决项。",
            bullets=[
                "隐性运维成本被低估：43% 企业低估了提示词漂移与持续评测的人力开销",
                "权限越界与合规风险：未建立零信任审计网关的项目，内部叫停率高达 52%",
                "组织惯性阻力大于技术：缺乏一线业务骨干参与的纯 IT 项目，留存率不足 18%",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · ENTERPRISE ADOPTION PLAYBOOK",
            title="给企业 CIO 的四阶段稳健落地建议",
            cards=[
                dict(tag="STAGE 01 · 0-30天", title="盘点高价值小切口", desc="挑选重复度高、容错边界清晰的 2–3 个核心流程，明确财务量化基线。", metric="基线对齐"),
                dict(tag="STAGE 02 · 30-90天", title="搭建私域数据与网关", desc="完成敏感字段脱敏、统一模型路由与日志留痕，筑牢安全合规底座。", metric="安全就绪"),
                dict(tag="STAGE 03 · 3-6个月", title="业务嵌入式试点闭环", desc="将 AI 能力直接嵌入 ERP/CRM 原生界面，消除员工切换工具摩擦。", metric="采纳率 >75%"),
                dict(tag="STAGE 04 · 6-12个月", title="规模化复制与 ROI 审计", desc="建立季度模型成本与业务收益双核算机制，淘汰低效试点并全域推广。", metric="ROI >3x"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · KEY TAKEAWAYS & FULL DATASET",
            title="AI 竞争下半场：胜负不在模型，而在流程重构",
            body="完整 120 页行业分册数据与脱敏问卷附表已同步上线研究门户，欢迎订阅后续季度追踪简报并预约分析师专题解读。",
            bullets=[
                "获取 12 大行业细分基准数据表与 ROI 测算模型",
                "预约研究团队面向管理层的 60 分钟定制闭门解读",
                "加入 2027 年度企业 AI 标杆案例征集计划",
            ],
        ),
    ],
)

STRATEGY_DECK = dict(
    title="2027–2029 三年全球化增长战略",
    subtitle="从本土单一品类冠军，迈向跨区域多引擎协同的全球科技消费集团",
    audience="THREE-YEAR STRATEGY · 2027–2029 · EXEC COMMITTEE",
    purpose="向战略委员会汇报未来三年核心战略选择、取舍与资源配置",
    scenario_id="strategy_deck",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · STRATEGIC INFLECTION POINT",
            title="本土见顶与海外窗口期并存的三年拐点",
            body="公司已在国内细分赛道占据 24% 市占率，增速由 45% 回落至 16%；而东南亚与欧洲同类产品渗透率不足 9%，未来 36 个月是出海卡位的黄金窗口。",
            bullets=[
                "国内红海内卷：价格带下探压缩毛利，单纯靠国内扩量难撑千亿市值",
                "海外结构红利：欧洲与东南亚中产升级，对高质价比智能产品需求旺盛",
                "能力溢出契机：自研供应链与数字化中台已成熟，具备跨区复用基础",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · THREE STRATEGIC PILLARS (2027–2029)",
            title="「深耕本土 + 重点出海 + 生态订阅」三轮驱动",
            cards=[
                dict(tag="PILLAR 01 · 利润压舱石", title="国内高端化与精益运营", desc="聚焦高毛利旗舰产品线与老客复购，稳住 22%+ 现金流利润率。", metric="利润率 >22%"),
                dict(tag="PILLAR 02 · 增长主引擎", title="聚焦欧洲与东南亚 12 国", desc="拒绝撒胡椒面，集中 70% 海外资源打透德英法与新马泰核心渠道。", metric="12 国深耕"),
                dict(tag="PILLAR 03 · 估值放大器", title="硬件 + 增值服务订阅", desc="推出云端数据与耗材周期购服务，将一次性交易转化为持续复利收入。", metric="复购 +40%"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · 2029 NORTH-STAR STRATEGIC TARGETS",
            title="三年量化战略北极星：营收跨越 ¥50 亿",
            metrics=[
                dict(value="¥50亿", label="2029 目标总营收", delta="3年 CAGR +35%", subtext="由 2026 年 ¥20 亿跃升 2.5 倍"),
                dict(value="40%", label="海外收入占比目标", delta="由 8% 提至 40%", subtext="海外单区贡献 ¥20 亿增量"),
                dict(value="12国", label="重点深耕海外市场", delta="本土化团队落地", subtext="每国进入细分品类 Top 3"),
                dict(value="25%", label="服务与订阅毛利占比", delta="穿越硬件周期", subtext="打造高黏性用户终身价值"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · STRATEGIC TRADE-OFFS & OPTIONS",
            title="战略路径取舍：为何选择「聚焦深耕」而非全面铺开",
            table={
                "headers": ["评估维度", "方案 A：守成国内", "方案 B：全球 50 国铺货", "推荐：12 国聚焦深耕"],
                "rows": [
                    ["三年增速天花板", "年均 12%（偏低）", "短期冲量但易失速", "年均 35% 稳健高增"],
                    ["资金与组织风险", "低风险但估值承压", "资金分散、售后失控", "可控投入、复制成熟打法"],
                    ["品牌溢价能力", "国内价格战侵蚀", "沦为低价白牌铺货", "本地团队塑造高端心智"],
                    ["核心能力沉淀", "存量微调", "外包代理难留资产", "自建渠道与全球数据资产"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · RESOURCE ALLOCATION & GUARDRAILS",
            title="严守三条战略纪律与资源投放红线",
            body="战略的本质是放弃。未来三年坚决不做非核心跨界并购、不参与无底线低价补贴战，并将 80% 增量资本锁定在产品研发与海外本地化两大战场。",
            bullets=[
                "资本纪律：海外单国试点设置 ¥3,000 万止损线，12 个月未达 ROI 即复盘止损",
                "组织先行：2027 Q1 设立海外独立 BU，赋予本地定价、营销与招聘决策权",
                "合规前置：提前完成欧盟 GDPR、CE 与本地环保认证，规避政策黑天鹅",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · 36-MONTH EXECUTION ROADMAP",
            title="三年三步走：试点验证 → 区域复制 → 生态领跑",
            cards=[
                dict(tag="YEAR 1 · 2027 破冰", title="德新双样本市场打穿", desc="在德国与新加坡建成直营标杆与本地客服中心，跑通单国盈利模型。", metric="海外 ¥4.5亿"),
                dict(tag="YEAR 2 · 2028 放量", title="复制至欧亚 10 核心国", desc="依托区域总仓与 KA 商超渠道快速铺开，同步上线会员订阅服务。", metric="海外 ¥11亿"),
                dict(tag="YEAR 3 · 2029 领跑", title="多引擎协同突破 ¥50 亿", desc="海外 12 国全面盈利，订阅服务用户超 150 万，确立全球品牌地位。", metric="总营收 ¥50亿"),
                dict(tag="GOVERNANCE · 闭环", title="季度战略校准委员会", desc="每季度复盘 6 项先行指标，动态调整国别资源配比与研发优先级。", metric="季度校准"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · EXECUTIVE DECISIONS REQUIRED TODAY",
            title="今天需要战略委员会拍板的三项决策",
            body="战略蓝图已具备详尽财务模型支撑，今日会议重点确认海外 BU 架构授权、2027 首年启动预算及首批派驻高管名单。",
            bullets=[
                "决策 1：批准 2027–2029「12 国聚焦深耕」总体战略与三年财务目标",
                "决策 2：批准设立海外独立事业部及 2027 首年 ¥1.2 亿专项启动预算",
                "决策 3：确认 3 月 15 日前完成德国、新加坡首批核心负责人任命",
            ],
        ),
    ],
)

BRAND_PROPOSAL = dict(
    title="山野浮光 · 品牌全案焕新提案",
    subtitle="以当代东方松弛感重塑新中式茶饮视觉、空间体验与 Z 世代社交传播",
    audience="BRAND PROPOSAL · SHANYE TEA · 2026 REBRAND",
    purpose="向品牌主与市场团队呈现完整的品牌定位升级与全渠道传播方案",
    scenario_id="brand_proposal",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · BRAND AUDIT & CONSUMER INSIGHT",
            title="国风茶饮同质化严重，消费者渴望真实松弛感",
            body="调研 3,000 名 18–30 岁一线白领发现：千篇一律的古风雕花与高糖奶茶已引发审美疲劳，「一眼高级的色彩辨识度 + 轻负担原叶好茶」正成为新刚需。",
            bullets=[
                "视觉淹没：82% 竞品沿用沉重暗红与繁体书法，街区门店缺乏抓眼记忆点",
                "体验断层：线上种草精致但线下出杯杂乱，缺少令人想拍照分享的社交锚点",
                "心智模糊：产品名过度晦涩，首次进店顾客平均犹豫 95 秒不知如何点单",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · THE NEW BRAND UNIVERSE",
            title="三大品牌支柱：把「山野茶席」搬进都市日常",
            cards=[
                dict(tag="IDENTITY 01 · 超级视觉", title="高辨识三色视觉锤", desc="用鲜明自然主色 + 柔润奶油底 + 跳色印章重构杯身与手提袋，10 米外一眼认出。", metric="记忆度 +3x"),
                dict(tag="SPACE 02 · 门店剧场", title="都市 15 分钟茶歇绿洲", desc="打造开放式手冲闻香吧台与自然光打卡角，让排队等待变成感官预热。", metric="打卡率 48%"),
                dict(tag="PRODUCT 03 · 场景菜单", title="按情绪与时段直觉点单", desc="推出「晨醒清茶 / 午后轻乳 / 晚风无因」三大系列，点单决策缩至 20 秒。", metric="点单快 4x"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · CAMPAIGN KPI & COMMERCIAL IMPACT",
            title="焕新首季核心传播与商业转化目标",
            metrics=[
                dict(value="+240%", label="全网社交声量增速", delta="小红书/抖音双爆", subtext="目标打造 5,000+ 篇自然 UGC"),
                dict(value="85家", label="首批焕新标杆门店", delta="覆盖 12 大核心城", subtext="统一新 VI 与闻香吧台"),
                dict(value="42%", label="月度会员复购率", delta="较焕新前 +15pct", subtext="轻负担原叶茶拉升日常频次"),
                dict(value="¥28", label="客单价稳步提升", delta="周边礼盒拉动", subtext="文创茶具与冷泡包贡献 18%"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · BEFORE & AFTER BRAND SHIFT",
            title="品牌升级前后核心体验维度对照",
            table={
                "headers": ["品牌触点", "原有旧形象", "行业常规国风", "山野浮光 2.0 焕新"],
                "rows": [
                    ["色彩与包装", "素淡灰白无记忆点", "繁复暗红古风贴画", "60-30-10 摩登三色杯身"],
                    ["点单菜单", "28 款复杂工艺名", "长清单无重点", "3 大情绪时段直觉推荐"],
                    ["门店体验", "纯外卖取餐窗口", "厚重木质隔断", "开放闻香吧台 + 社交光影"],
                    ["社交传播", "仅靠优惠券裂变", "单一联名贴纸", "季节限定色彩杯 + 艺术联名"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · SOCIAL PLAYBOOK & CO-BRANDING",
            title="以「城市色彩收集计划」引爆小红书自然传播",
            body="摒弃硬广轰炸，将每个季节的新品杯身设计成值得收藏的城市色彩单品，联动独立插画师、香氛品牌与城市骑行社群共创体验。",
            bullets=[
                "爆款视觉单品：推出 4 款限定撞色冷泡杯与可复用帆布提袋，自带出片基因",
                "分层达人矩阵：20 位审美头部博主定调 + 500 位同城探店 KOC 精准铺量",
                "跨界快闪事件：联合先锋户外品牌在 4 城公园落地「周末山野茶局」快闪",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · 12-WEEK REBRAND ROLLOUT",
            title="12 周品牌焕新落地排期与里程碑",
            cards=[
                dict(tag="W1–W3 · 视觉定稿", title="VI 手册与包材打样", desc="完成主视觉规范、12 款包材打样及小程序界面全套换肤。", metric="100% 规范"),
                dict(tag="W4–W6 · 试点验证", title="上海/杭州 5 家旗舰首秀", desc="跑通闻香吧台动线与新菜单话术，收集首批 2,000 份顾客调研。", metric="5 家旗舰"),
                dict(tag="W7–W9 · 声量引爆", title="秋季联名与全城快闪", desc="官宣设计师联名杯，小红书话题挑战赛与 4 城快闪同步上线。", metric="5,000万曝光"),
                dict(tag="W10–W12 · 全面铺开", title="85 家门店全面焕新", desc="完成全国重点门店视觉换装，进入会员日常态化内容运营。", metric="85 家落地"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · NEXT STEPS & CREATIVE SIGN-OFF",
            title="共创下一个刷屏城市的现象级东方茶饮品牌",
            body="本提案已备妥完整 VI 视觉样机、包材成本报价与首批联名备选清单，期待今日确认主视觉方向后即刻进入打样周期。",
            bullets=[
                "确认主视觉配色方案与三大核心系列命名体系",
                "敲定上海、杭州 5 家首批试点旗舰门店改造排期",
                "启动 10 月跨界联名方商务接洽与内容拍摄筹备",
            ],
        ),
    ],
)

TRAINING_DECK = dict(
    title="高效结构化复盘工作坊",
    subtitle="管理者必修实战课 · 从情绪化归因到可落地的组织进化闭环",
    audience="MANAGEMENT WORKSHOP · 90 MIN · PRACTICAL TRAINING",
    purpose="面向项目经理与业务骨干开展可落地的复盘方法论培训",
    scenario_id="training_deck",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · WHY MOST RETROSPECTIVES FAIL",
            title="为什么 80% 的复盘会最后变成了「甩锅大会」？",
            body="很多团队每次项目结束都开复盘会，却依然在同一个坑里反复跌倒。核心症结在于混淆了「客观事实、主观猜测与情绪评价」。",
            bullets=[
                "沦为追责批斗：一上来问「谁的责任」，团队立刻进入防御沉默模式",
                "停留在空洞口号：结论全是「加强沟通、提高重视」，次日无人跟进",
                "缺少数据锚点：靠记忆拍脑袋回忆过程，忽略关键时间线与真实数据",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · THE 4-STEP GRAI FRAMEWORK",
            title="结构化复盘三步核心心法：事实 → 根因 → 行动",
            cards=[
                dict(tag="STEP 01 · 对齐事实", title="目标回顾与结果还原", desc="把原定目标与实际结果并排投影，只讲可验证的时间、数据与客观动作。", metric="零情绪"),
                dict(tag="STEP 02 · 深挖根因", title="5-Why 穿透表象归因", desc="连续追问「为什么流程允许这个错误发生」，区分可控内因与外部变量。", metric="挖到流程"),
                dict(tag="STEP 03 · 固化行动", title="产出 SOP 与责任清单", desc="每条改进必须包含具体动作、唯一责任人、截止日期与验收标准。", metric="100% 闭环"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · WORKSHOP DESIGN & OUTCOMES",
            title="90 分钟高互动实战课程设计一览",
            metrics=[
                dict(value="4步法", label="标准 GRAI 复盘模型", delta="拿来即用模板", subtext="覆盖目标/结果/根因/规律"),
                dict(value="90分钟", label="沉浸式工作坊时长", delta="70% 动手演练", subtext="拒绝纯听讲，现场输出清单"),
                dict(value="6个", label="真实跨部门商业案例", delta="含反面教材拆解", subtext="研发/运营/交付全场景覆盖"),
                dict(value="98%", label="往期学员实战好评", delta="2 周内复用率 86%", subtext="显著降低同类返工率 40%"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · REWRITING VAGUE CONCLUSIONS",
            title="实战改写训练：把空洞套话改造成可执行动作",
            table={
                "headers": ["常见无效结论", "诊断缺失要素", "高质量可执行改写"],
                "rows": [
                    ["跨部门沟通不到位", "缺交接节点与输入标准", "需求冻结前 48h 召开三方评审并签核清单"],
                    ["测试阶段时间太紧", "缺前置准入与缓冲机制", "提测前必须通过自动化冒烟用例 100% 达标"],
                    ["大家重视程度不够", "情绪评价无法落地执行", "设立每日 15 分钟阻塞站会，红灯 2h 内升级"],
                    ["下次注意控制风险", "无责任人与检查触发点", "PM 每周五更新风险台账并同步大组负责人"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · FACILITATOR GOLDEN RULES",
            title="主持人控场三条黄金铁律，让团队敢讲真话",
            body="复盘会的心理安全感决定了信息质量。管理者必须率先示范「对事不对人」，先自查自身管理盲区，再引导团队共创机制改进。",
            bullets=[
                "铁律一 · 聚焦系统而非个人：把「你为什么忘了」换成「什么检查机制能防止遗漏」",
                "铁律二 · 事实与观点物理分区：白板左侧只贴数据与时间轴，右侧再写推论假设",
                "铁律三 · 少而精的 Top 3 行动：单次复盘最多锁定 3 项高杠杆改进，确保件件闭环",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · IN-CLASS GROUP EXERCISE",
            title="现场小组实战演练：45 分钟拆解真实项目案例",
            cards=[
                dict(tag="00–10 min · 读案", title="还原项目关键时间轴", desc="4 人一组阅读《双十一系统延期案例》，标出 5 个核心事实转折点。", metric="事实对齐"),
                dict(tag="10–25 min · 寻因", title="绘制鱼骨图定位根因", desc="运用 5-Why 剔除 3 个表面借口，锁定 2 个流程与协作根本缺陷。", metric="根因锁定"),
                dict(tag="25–35 min · 共创", title="填写行动改进画布", desc="产出 3 条包含动作、Owner、DDL 与验收集的硬核改进项。", metric="3 条清单"),
                dict(tag="35–45 min · 点评", title="跨组互评与讲师拆解", desc="各组 2 分钟路演改进清单，讲师现场点评可落地性与盲点。", metric="即时反馈"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · POST-WORKSHOP 7-DAY CHALLENGE",
            title="学以致用：本周内在你的团队主持一次结构化复盘",
            body="真正的学习发生在回到工位之后。请下载配套《复盘一页纸画布》与主持人话术卡，7 天内完成一次真实项目复盘并提交行动清单。",
            bullets=[
                "扫码领取《GRAI 复盘一页纸模板》与主持人控场清单",
                "7 天实战作业：主持 1 次 45 分钟复盘并沉淀 Top 3 改进项",
                "两周后线上答疑营：携带真实卡点参与讲师 1 对 1 复诊",
            ],
        ),
    ],
)

BUSINESS_REVIEW = dict(
    title="Q3 华南大区客户交付与增长评审",
    subtitle="Quarterly Business Review (QBR) · 交付效能、健康度预警与 Q4 冲刺",
    audience="Q3 BUSINESS REVIEW · SOUTH CHINA · 2026",
    purpose="向业务管理层与区域负责人同步 Q3 经营进度、偏差与 Q4 行动",
    scenario_id="business_review",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · Q3 EXECUTIVE SUMMARY & VARIANCES",
            title="Q3 整体跑赢预期，但 KA 定制交付出现局部积压",
            body="华南大区 Q3 新签与回款均超额达成 108%，核心交付周期压缩 18.5 天；但 3 个千万级定制大项目因客户接口延期，需跨研发团队协调支援。",
            bullets=[
                "亮点突出：标准版实施周期由 42 天缩至 23.5 天，客户上线满意度创新高",
                "局部告警：3 个大客户深度定制项目处于黄灯，涉及 2 个底层 API 依赖",
                "续约窗口：Q4 即将到期客户共 28 家（合同额 ¥6,400 万），需提前 60 天锁定",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · Q3 OPERATIONAL DRIVERS",
            title="驱动本季度效能跃升的三大运营抓手",
            cards=[
                dict(tag="DRIVER 01 · 模板交付", title="行业实施包标准化", desc="沉淀制造与物流 12 套标准配置包，一线实施人效提升 46%。", metric="人效 +46%"),
                dict(tag="DRIVER 02 · 健康预警", title="客户活跃度周报雷达", desc="自动监测周活下跌超 20% 的账号，客户成功团队 48 小时内主动介入。", metric="挽回 9 家"),
                dict(tag="DRIVER 03 · 产研联动", title="前线需求周度直通车", desc="打通大区交付与总部研发排期，高频阻断 Bug 修复耗时压缩 65%。", metric="快 65%"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · Q3 OPERATING DASHBOARD",
            title="Q3 华南大区四大核心经营健康指标",
            metrics=[
                dict(value="¥4.2亿", label="Q3 季度回款总额", delta="达成率 108%", subtext="同比增长 27.6%，现金流健康"),
                dict(value="96.8%", label="项目按期交付率", delta="环比 +4.2pct", subtext="创近 6 个季度最高交付记录"),
                dict(value="18.5天", label="平均上线周期缩短", delta="降至 23.5 天", subtext="标准化实施包覆盖率达 78%"),
                dict(value="12项", label="重点风险闭环数", delta="清零率 92%", subtext="仅剩 1 项需总部资源协同"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · KEY ACCOUNT STATUS TRACKER",
            title="重点大客户交付红绿灯与下一步跟进表",
            table={
                "headers": ["重点客户项目", "合同金额", "当前健康度", "阻塞点与下一步动作"],
                "rows": [
                    ["华兴智造 MES 对接", "¥1,800 万", "● 绿灯 · 已验收", "10 月 12 日前完成尾款回款归档"],
                    ["南粤冷链全网调度", "¥1,450 万", "▲ 黄灯 · 延迟 5 天", "总部派 2 名架构师驻场攻关接口"],
                    ["广域跨境清关中台", "¥1,200 万", "● 绿灯 · 试运行", "启动二期增购报价与高管拜访"],
                    ["岭南零售会员通", "¥950 万", "▲ 黄灯 · 待确认", "本周四召开三方范围冻结评审会"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · ESCALATIONS & CROSS-TEAM ASKS",
            title="需要本次评审会现场拍板的三项跨部门支援",
            body="为确保 Q4 冲刺 ¥5.1 亿回款且零逾期交付，华南大区梳理出 3 项必须由总部产研、法务与人力协同解除的明确卡点。",
            bullets=[
                "产研支援：申请抽调 2 名高级网关工程师，支援南粤冷链项目 2 周驻场联调",
                "法务绿色通道：28 家 Q4 续约大客户统一启用新版简化续签协议，审批缩至 24h",
                "人力补编：提前释放 Q4 4 名资深交付顾问 HC，承接双十一后新签爆发",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · Q4 SPRINT ACTION PLAN",
            title="Q4 冲刺节奏：清积压、保续约、冲年度满贯",
            cards=[
                dict(tag="10 月 · 清灯月", title="黄灯项目 100% 销项", desc="完成南粤冷链与岭南零售上线验收，确保积压项目全面清零。", metric="0 逾期"),
                dict(tag="11 月 · 续约月", title="28 家核心续约攻坚", desc="大区总监带队逐一高管回访，锁定 95%+ 金额续约率与 15% 增购。", metric="¥6,400万"),
                dict(tag="12 月 · 收官月", title="Q4 回款冲刺 ¥5.1 亿", desc="全面拉通财务对账与开票绿色通道，冲刺华南大区全年超额收官。", metric="¥5.1亿"),
                dict(tag="2027 蓄水 · 管线", title="储备 Q1 商机 ¥3.5 亿", desc="老客转介绍与行业标杆沙龙并行，为明年一季度开门红备足弹药。", metric="3x 覆盖"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · ACTION OWNERS & SIGN-OFF",
            title="对齐责任人，全力打赢 Q4 交付与回款收官战",
            body="各项阻塞事项与 Q4 目标已拆解至具体周次与唯一责任人，会后 24 小时内同步更新至区域 OKR 追踪看板。",
            bullets=[
                "产研支援名单：请研发 VP 于明日 12:00 前确认 2 位驻场架构师",
                "续约攻坚专班：下周一启动 28 家客户健康度逐一过筛例会",
                "下次评审节点：11 月 15 日召开 Q4 期中健康度校准会议",
            ],
        ),
    ],
)

KEYNOTE_SPEECH = dict(
    title="重塑创造力：一人即团队的 AI 时代",
    subtitle="2026 全球数字创作者峰会主旨演讲 · 当工具开始理解意图，人类的边界在哪里？",
    audience="OPENING KEYNOTE · GLOBAL CREATORS SUMMIT 2026",
    purpose="面向大会千名观众发表极具感染力与思想深度的主旨演讲",
    scenario_id="keynote_speech",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · THE SILENT SHIFT AROUND US",
            title="过去三年，创意最大的门槛第一次被彻底拆除",
            body="曾经，把脑海里的一个绝妙想法变成一款产品、一部短片或一份研究报告，需要组建 10 人团队耗时 3 个月；今天，一个充满好奇心的个体在一个周末就能完成。",
            bullets=[
                "执行成本趋零：代码、设计、剪辑与数据分析的边际制作成本下降 90%",
                "瓶颈发生转移：稀缺的不再是「如何做出来」，而是「为什么要做它」",
                "新的焦虑诞生：当所有人都能一键生成及格作品，平庸内容正迅速泛滥",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · THREE WAVES OF HUMAN-AI COLLABORATION",
            title="人机协作的三次跃迁：从指令到共创",
            cards=[
                dict(tag="ERA 01 · 工具时代", title="人操作软件", desc="我们花 80% 的时间学习复杂菜单与快捷键，只有 20% 的时间在思考作品本身。", metric="20% 思考"),
                dict(tag="ERA 02 · 副驾时代", title="人提示 AI", desc="自然语言取代了繁琐操作，但我们仍需逐字校对、反复拼接零散输出。", metric="3x 提速"),
                dict(tag="ERA 03 · 团队时代", title="人指挥智能体团队", desc="创作者化身为导演与建筑师，定义审美、判断取舍，由 AI 团队协同交付。", metric="10x 杠杆"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · SIGNALS FROM 5 MILLION CREATORS",
            title="来自 500 万独立创作者的真实时代信号",
            metrics=[
                dict(value="10x", label="个体创作者产能杠杆", delta="同等质量提速", subtext="从构思到首版原型缩至 48h"),
                dict(value="500万", label="全球活跃 AI 共创者", delta="年增长 +310%", subtext="独立开发者与微型工作室爆发"),
                dict(value="73%", label="高分作品核心归因", delta="审美与洞察力", subtext="顶尖作品依然高度依赖人的品味"),
                dict(value="2030", label="十亿美元一人公司", delta="新组织范式来临", subtext="小而美的超级个体成为创新主体"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · WHAT AI REPLACES VS WHAT HUMANS OWN",
            title="分水岭：机器擅长概率，人类定义意义",
            table={
                "headers": ["创作环节", "传统作坊模式", "纯 AI 自动生成", "人机共创超级个体"],
                "rows": [
                    ["提出好问题", "依赖资深专家直觉", "易陷入平均化套路", "人类洞察 + AI 跨域启发"],
                    ["原型与探索", "每次试错成本高昂", "海量输出缺乏筛选", "1 小时探索 50 种极致方向"],
                    ["审美与取舍", "受限于团队执行力", "趋向均值审美疲劳", "人类坚守独特品味与克制"],
                    ["情感与共鸣", "真实但难以规模化", "精致却缺乏生命温度", "真实经历 × 高效多媒介表达"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · A REAL STORY FROM THE STAGE",
            title="一个真实故事：一位建筑师如何用周末做出现象级应用",
            body="去年秋天，一位从未写过一行代码的独立建筑师，带着对城市老街区的热爱，指挥 3 个 AI 助手在 48 小时内做出了一款城市漫步声音地图，首月收获 40 万真实用户。",
            bullets=[
                "她没有问 AI「帮我做个赚钱 App」，而是先写下 20 条自己走过的街区故事",
                "她否决了 AI 给出的前 14 版平庸配色，坚持用胶片质感保留黄昏的温暖记忆",
                "技术放大了她的双手，但真正打动 40 万人的，是她眼睛里看见的那束光",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · THREE HABITS FOR THE NEXT DECADE",
            title="面向未来十年的创作者进化三步曲",
            cards=[
                dict(tag="HABIT 01 · 养品味", title="建立不可替代的审美库", desc="每天多看顶级原作、少刷二手拼接，因为你的审美天花板就是 AI 的上限。", metric="审美护城河"),
                dict(tag="HABIT 02 · 练提问", title="把模糊灵感拆解为结构", desc="训练自己定义边界、目标受众与核心矛盾的能力，做最清晰的「总导演」。", metric="结构化思考"),
                dict(tag="HABIT 03 · 敢发布", title="以周为单位高频交付作品", desc="不要等完美再出手，用真实世界的反馈不断迭代你的想法与工具链。", metric="每周交付"),
                dict(tag="HABIT 04 · 留温度", title="永远把人放在故事中心", desc="在算力过剩的时代，真诚的观点、脆弱的经历与克制的克己最稀缺。", metric="人文内核"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · ONE QUESTION TO TAKE HOME",
            title="如果执行不再是限制，你最想为世界造出什么？",
            body="感谢每一位在场创造者。别再等待「等我有了一个 20 人团队再开始」——今晚打开电脑，你的第一支 AI 梦之队已经在等你下达第一个指令。",
            bullets=[
                "把你搁置最久的那个「疯狂想法」写回今晚的待办第一行",
                "用 48 小时做出最小可用原型，发给前 10 位真实用户",
                "保持好奇、坚守审美，让我们在 2027 峰会见证你的作品",
            ],
        ),
    ],
)

PORTFOLIO = dict(
    title="林屿 · 品牌与产品作品集",
    subtitle="2021–2026 精选商业实战 · 以系统化视觉语言与克制交互驱动商业增长",
    audience="DESIGN PORTFOLIO · LIN YU · 2021–2026",
    purpose="向招聘团队、设计总监与商业客户展示个人设计代表作与方法论",
    scenario_id="portfolio",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · DESIGN PHILOSOPHY & APPROACH",
            title="好设计不是装饰图层，而是帮用户少走弯路",
            body="五年来我横跨消费科技、效率软件与新消费品牌三个领域，坚持「先厘清商业与用户真问题，再构建克制、可复用、自带记忆点的视觉系统」。",
            bullets=[
                "问题定义优先：在打开 Figma 之前，先做 5 场真实用户任务走查与漏斗拆解",
                "系统化交付思维：不止交几张炫技飞机稿，更沉淀可扩展的设计系统与 Token",
                "为商业结果负责：每个改版项目均绑定核心转化、留存或品牌认知量化指标",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · SELECTED FEATURED CASE STUDIES",
            title="三大代表性商业落地项目精选",
            cards=[
                dict(tag="CASE 01 · 效率产品", title="Kova 协同工作台", desc="重构信息架构与深色设计系统，高频任务耗时缩短 42%。", metric="提效 42%"),
                dict(tag="CASE 02 · 品牌视觉", title="Nori 洗护全案", desc="打造东方胶片色彩体系与环保包装，首季登新品榜前三。", metric="转化 +68%"),
                dict(tag="CASE 03 · 硬件交互", title="Velo 车机 HMI", desc="设计极简高对比仪表与骑行导航，获红点与 iF 双项大奖。", metric="双国际大奖"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · FIVE-YEAR TRACK RECORD",
            title="五年深耕沉淀的量化设计影响力",
            metrics=[
                dict(value="28个", label="完整商业落地项目", delta="0->1 与重构并重", subtext="横跨 App / Web / 品牌 / 硬件"),
                dict(value="6项", label="国际权威设计奖项", delta="Red Dot / iF / TDC", subtext="作品入选 2025 亚洲设计年鉴"),
                dict(value="3.2亿", label="累计触达真实用户", delta="头部产品核心改版", subtext="多款作品保持 4.9 分应用评分"),
                dict(value="+54%", label="改版平均转化提升", delta="数据驱动验证", subtext="深度协同 PM 与前端高保真还原"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · CASE DEEP-DIVE: KOVA 3.0 REDESIGN",
            title="代表案例复盘：Kova 工作台从「臃肿难用」到「直觉流畅」",
            table={
                "headers": ["核心体验痛点", "初版探索误区", "最终验证方案", "上线量化结果"],
                "rows": [
                    ["导航层级过深", "简单折叠二级菜单", "合并高频 4 入口 + 命令面板", "找功能耗时 -51%"],
                    ["看板信息过载", "缩小字号强塞字段", "建立 3 级字重层级与渐进披露", "新用户首日留存 +22%"],
                    ["多端样式割裂", "逐页人工微调间距", "落地 120 个语义 Design Token", "研发还原提速 2.4x"],
                    ["协作反馈零散", "增加独立消息弹窗", "页内锚点批注 + 一键转任务", "团队日均互动 +38%"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · CORE CAPABILITIES & ROLE BOUNDARIES",
            title="清晰的能力象限与跨职能协作边界",
            body="既能在 0–1 阶段独立把控品牌调性与概念原型，也擅长在百人研发团队中搭建规范、推动像素级落地，不夸大个人贡献边界。",
            bullets=[
                "产品体验与交互架构（主力 50%）：复杂 B/C 端流程梳理、信息层级与可用性测试",
                "品牌视觉与设计系统（主力 35%）：色彩策略、字体排印、组件库与动态微交互规范",
                "前端协作与 AI 工作流（赋能 15%）：熟悉 HTML/CSS 布局机制，用 AI 快速构建交互原型",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · END-TO-END CRAFT PROCESS",
            title="从模糊需求到像素级落地的四步工作法",
            cards=[
                dict(tag="01 · DISCOVER", title="现场访谈与数据诊断", desc="跟访一线使用者、拆解埋点漏斗，将模糊诉求收敛为 1 句核心设计命题。", metric="命题清晰"),
                dict(tag="02 · EXPLORE", title="多方向视觉与交互发散", desc="快速输出 3 套差异化构图与情绪板，用低成本原型提前暴露体验取舍。", metric="3 套方向"),
                dict(tag="03 · SYSTEMIZE", title="组件化与边界态补齐", desc="覆盖空状态、极长文案、暗黑模式与多端适配，交付研发零歧义标注。", metric="全边界覆盖"),
                dict(tag="04 · VALIDATE", title="走查验收与上线复盘", desc="逐像素参与前端走查，上线两周后复盘核心指标并规划下一轮微迭代。", metric="闭环验证"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · LET'S BUILD SOMETHING MEMORABLE",
            title="期待与重视产品与审美的团队同行",
            body="目前开放资深产品设计师 / 品牌视觉负责人机会及精选商业顾问合作，完整交互原型与源码走查视频均可在面试现场深度拆解。",
            bullets=[
                "联系邮箱：linyu.design@example.com · 坐标上海 / 支持远程协作",
                "可现场演示 3 个完整项目的 Figma 设计系统与真实上线效果",
                "期待聊一聊你们正在打磨的下一代产品与品牌升级计划",
            ],
        ),
    ],
)

SHOWCASE = {
    "pitch_deck": PITCH,
    "annual_review": ANNUAL_REVIEW,
    "product_launch": PRODUCT_LAUNCH,
    "research_report": RESEARCH_REPORT,
    "strategy_deck": STRATEGY_DECK,
    "brand_proposal": BRAND_PROPOSAL,
    "training_deck": TRAINING_DECK,
    "business_review": BUSINESS_REVIEW,
    "keynote_speech": KEYNOTE_SPEECH,
    "portfolio": PORTFOLIO,
}

# Signature scenario pairing for each of the 26 styles so the showcase demonstrates
# all 10 business scenarios naturally instead of repeating Pitch Deck 26 times.
STYLE_DEFAULT_SCENARIO = {
    # Western W1-W8
    "apple_titanium": "product_launch",
    "goldman_institutional": "research_report",
    "silicon_valley": "pitch_deck",
    "editorial_luxury": "brand_proposal",
    "data_journalism": "annual_review",
    "brutalist_impact": "product_launch",
    "editorial_split": "portfolio",
    "visionos_glass": "keynote_speech",
    # Chinese C1-C8
    "feishu_workplace": "business_review",
    "alibaba_commercial": "annual_review",
    "government_formal": "strategy_deck",
    "mckinsey_mece": "strategy_deck",
    "clean_tech_lab": "training_deck",
    "social_green": "business_review",
    "financial_banking": "annual_review",
    "oriental_classical": "keynote_speech",
    # Color Aesthetics Lab A1-A10 (1-to-1 coverage across all 10 scenarios!)
    "nordic_glacier": "portfolio",
    "morandi_oatmeal": "strategy_deck",
    "vintage_burgundy_mint": "annual_review",
    "forest_cream_persimmon": "product_launch",
    "charcoal_sand_klein": "research_report",
    "bauhaus_primary": "training_deck",
    "nocturne_lavender_acid": "keynote_speech",
    "dopamine_coral_cobalt": "brand_proposal",
    "emerald_ivory_vermilion": "business_review",
    "cobalt_white_lime": "pitch_deck",
}


def showcase_brief(scenario_id, style_id):
    """Return a fictional showcase brief for any of the 10 scenarios."""
    if scenario_id not in SHOWCASE:
        return None
    brief = deepcopy(SHOWCASE[scenario_id])
    brief["style_id"] = style_id
    for section in brief["sections"]:
        section.setdefault("sources", list(SRC))
    return brief
