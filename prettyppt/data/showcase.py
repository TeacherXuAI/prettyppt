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
            eyebrow="02 · A PURCHASE ORDER IN TRANSIT",
            title="一笔采购申请，为什么要录入三遍？",
            body="采购在审批系统填单，财务再录入 ERP，月底还要把两边的编号抄到对账表。样本中，500 人规模的企业平均使用 37 个软件工具。",
            bullets=[
                "每位员工平均每周花 9.3 小时在不同系统间搬运数据",
                "传统自动化脚本约需 8 周部署，页面改版后要重新调试",
                "对话助手可以解释报销规则，执行付款前仍需要授权和复核",
            ],
        ),
        dict(
            role="solution",
            eyebrow="03 · PRODUCT WALKTHROUGH",
            title="从一句业务要求到一条可查的审批记录",
            cards=[
                dict(tag="01 · 画流程", title="先核对订单和发票", desc="描述金额不符时由谁复核，系统生成流程草图，业务负责人确认。", metric="5 分钟出稿"),
                dict(tag="02 · 接系统", title="沿用财务已有的工具", desc="通过连接器读取 ERP、客户系统和内网数据，保留原单据编号。", metric="400+ 连接器"),
                dict(tag="03 · 查记录", title="异常交回人工处理", desc="每步保留执行快照，异常可回滚，财务能查到每次操作和授权。", metric="成功率 99.98%"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="04 · IMPLEMENTATION OPTIONS",
            title="同一条审批流程，三种工具怎么做？",
            table={
                "headers": ["评估维度", "传统 RPA 脚本", "通用 AI 助手", "FlowAI 工作流"],
                "rows": [
                    ["上线周期", "实施团队用时 6–12 周", "需另接执行系统", "业务团队配置 1–3 天"],
                    ["审批规则变更", "修改并重测脚本", "人工更新指令", "用文字改写后复核"],
                    ["异常处理", "页面变化可能中断", "人工判断处理结果", "执行成功率 99.98%，可回滚"],
                    ["审计记录", "保留执行日志", "另存对话与操作记录", "逐步查阅授权与快照"],
                ],
            },
        ),
        dict(
            role="evidence",
            eyebrow="05 · PAID ADOPTION",
            title="上线 18 个月，付费企业超过 2,400 家",
            metrics=[
                dict(value="$1.2M", label="月经常性收入 MRR", delta="环比 +18.4%", subtext="年化收入达 1,440 万美元"),
                dict(value="2,400+", label="付费企业", delta="同比 +210%", subtext="大客户占 38%"),
                dict(value="142%", label="净收入留存率 NRR", delta="行业前 5%", subtext="老客户增购席位和执行量"),
                dict(value="3.2%", label="年化客户流失率", delta="同比下降 2.1 个百分点", subtext="按客户数统计"),
            ],
        ),
        dict(
            role="business",
            eyebrow="06 · REVENUE MIX",
            title="订阅占收入的 62%，增购来自流程扩展",
            body="客户先为席位和连接器付费。更多部门接入后，超出套餐的执行量按阶梯计费。客户终身价值约为获客成本的 6.8 倍。",
            bullets=[
                "年度订阅占 62%，旗舰套餐参考价每年 4.8 万美元，订阅毛利率 82%",
                "执行量扩展包占 28%，老客户从单个部门逐步扩展到跨部门审批",
                "合作分成占 10%，渠道伙伴带来 31% 的新增商机",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · MILESTONES TO 2027",
            title="从私有部署到海外销售，四个交付节点",
            cards=[
                dict(tag="2026 Q4", title="升级调度引擎", desc="发布支持多智能体并发的 2.0 引擎和企业内网部署包。", metric="目标提速 3.5 倍"),
                dict(tag="2027 Q1", title="推出行业模板库", desc="覆盖高端制造、财务共享和零售运营的常用流程。", metric="120+ 个模板"),
                dict(tag="2027 Q2", title="进入亚太和北美市场", desc="开放第三方插件商店，跟踪海外订单占比。", metric="目标超过 25%"),
                dict(tag="2027 Q4", title="验证经营盈利能力", desc="付费客户目标 6,000 家，争取自由现金流转正。", metric="目标 ARR $50M"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · SERIES A FINANCING",
            title="计划融资 3,000 万美元，研发占 45%",
            body="本轮拟按 1.5 亿美元投后估值融资。投资人可重点核查引擎性能、企业交付进度和海外渠道签约情况。",
            bullets=[
                "研发投入 1,350 万美元，占 45%，用于多智能体调度和内网部署",
                "销售和交付投入 1,050 万美元，占 35%，目标将 500 强客户覆盖率提高到现有的 3 倍",
                "海外业务投入 600 万美元，占 20%，用于安全认证和支持 500 多家合作伙伴",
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
            eyebrow="02 · LETTER TO THE BOARD",
            title="全年营收超预算 2.8 亿元，新店仍需观察",
            body="华东消费零售事业群全年营收 18.6 亿元，年初预算 15.8 亿元。老会员复购和更快的补货速度，抵消了部分获客成本上涨的压力。",
            bullets=[
                "线上每新增一名顾客，平均成本比上年高出 28%",
                "一二线门店坪效领先，部分新店开业半年仍未达到盈亏平衡",
                "畅销款缺货和长尾商品积压同时出现，需要按门店调整补货量",
            ],
        ),
        dict(
            role="evidence",
            eyebrow="03 · FY2026 SCORECARD",
            title="全年四个季度达标，净利率升至 21.4%",
            metrics=[
                dict(value="¥18.6亿", label="全年营收", delta="同比 +34.2%", subtext="增幅按未取整金额计算"),
                dict(value="118%", label="年度营收预算达成率", delta="连续 4 季达标", subtext="三条业务线均超过预算"),
                dict(value="21.4%", label="经营净利润率", delta="同比提高 3.8 个百分点", subtext="供应链降本贡献六成增量"),
                dict(value="94.2%", label="核心会员满意度", delta="净推荐值提高 14 分", subtext="会员复购收入占 52%"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="04 · BUDGET AND ACTUALS",
            title="直营门店多卖了 1.4 亿元，贡献一半超预算收入",
            table={
                "headers": ["经营项目", "2025 实际约值", "2026 预算", "2026 实际"],
                "rows": [
                    ["直营旗舰门店", "6.8 亿元", "7.5 亿元", "8.9 亿元"],
                    ["电商与会员渠道", "4.9 亿元", "5.8 亿元", "6.8 亿元"],
                    ["企业集采", "2.1 亿元", "2.5 亿元", "2.9 亿元"],
                    ["库存周转天数", "49 天", "38 天", "31 天"],
                ],
            },
        ),
        dict(
            role="solution",
            eyebrow="05 · MERCHANDISING AND REPEAT SALES",
            title="哪些经营调整值得保留？",
            cards=[
                dict(tag="01 · 商品组合", title="集中采购 18 款高毛利商品", desc="下架 32% 的低动销商品，给畅销款留出货架和采购预算。", metric="毛利率升 4.6 个百分点"),
                dict(tag="02 · 会员复购", title="统一门店与小程序权益", desc="黑金会员在店内和线上都能查到可用权益，年复购频次随之增加。", metric="年均复购 6.4 次"),
                dict(tag="03 · 库存管理", title="由区域仓按销量补货", desc="根据各店销售预测自动补货，库存周转时间比去年减少 18 天。", metric="周转 31 天"),
            ],
        ),
        dict(
            role="business",
            eyebrow="06 · MISSED TARGETS",
            title="开店速度超过了店长培养速度",
            body="六家新店开业半年仍未收支平衡。下一批门店签约前，需要一起检查客流预测、店长到岗时间和区域仓配送能力。",
            bullets=[
                "选址模型高估了部分低线城市的新店客流，需补做实地客流核算",
                "双十一期间，部分区域订单比承诺时间晚了 18 小时",
                "按华南开店计划测算，目前还缺 24 名储备店长",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · FY2027 OPERATING PLAN",
            title="明年目标 24 亿元，先验证新店回本周期",
            cards=[
                dict(tag="2027 Q1", title="重算单店投入", desc="结合现场客流和装修成本调整选址标准，测算投资回收期。", metric="目标 11 个月"),
                dict(tag="2027 Q2", title="测试夏季联名系列", desc="推出 4 款限定产品，比较各店的新客购买转化率。", metric="目标提高 25%"),
                dict(tag="2027 Q3", title="向华南和西南扩店", desc="计划启用广州和成都前置仓，按店长到岗情况分批开店。", metric="计划新增 45 家"),
                dict(tag="2027 Q4", title="核对营收与成本", desc="目标会员数 600 万，全年运营成本节省 1.2 亿元。", metric="目标营收 24 亿元"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · BOARD APPROVALS",
            title="提请审议 1.6 亿元开店与供应链预算",
            body="建议分批拨款。每月核对签约门店、到岗店长和仓库进度，若任一项滞后，调整下一批开店时间。",
            bullets=[
                "批准年度资本开支上限 1.6 亿元，并授权签订前置仓租约",
                "启动百名储备店长培养计划，优先补足 24 人缺口",
                "由事业群按月向董事会报告新店回本周期和区域履约延迟",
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
            role="solution",
            eyebrow="02 · INSIDE AURA X1",
            title="198 克，装进了什么？",
            cards=[
                dict(tag="01 · 降噪", title="A3 双核芯片", desc="每秒采集 96,000 次环境声，按噪声变化调整降噪强度。", metric="最大深度 -52dB"),
                dict(tag="02 · 佩戴", title="钛金属头梁", desc="将一体加工的钛金属骨架与记忆海绵耳垫结合，减轻头部负担。", metric="整机 198g"),
                dict(tag="03 · 空间音频", title="六轴头部追踪", desc="转动头部时，耳机会根据姿态更新声场方向。", metric="延迟 0.02s"),
            ],
        ),
        dict(
            role="context",
            eyebrow="03 · LISTENING TEST",
            title="试听时，固定曲目和音量",
            body="从一段熟悉的人声开始。先听背景噪声，再感受耳垫和头梁，最后打开空间音频。一次只换一个条件，更容易听出差别。",
            bullets=[
                "切换降噪开关，注意空调低频和近处谈话声分别变化了多少",
                "戴上眼镜试一试，观察头梁受力和耳垫接触的位置",
                "坐在原位缓慢转头，听主唱的声音能否留在舞台中央",
            ],
        ),
        dict(
            role="evidence",
            eyebrow="04 · LAB MEASUREMENTS",
            title="开启降噪后，单次续航可达 48 小时",
            metrics=[
                dict(value="-52dB", label="最大主动降噪深度", delta="比上代加深 12dB", subtext="4kHz 测试频段降噪率 91%"),
                dict(value="48h", label="开启降噪的续航", delta="快充 5 分钟", subtext="可继续播放约 4 小时"),
                dict(value="198g", label="整机重量", delta="比 320g 参考机型轻 38%", subtext="含头梁和耳垫"),
                dict(value="0.02s", label="头部追踪延迟", delta="即 20 毫秒", subtext="支持 24bit/192kHz 音源"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · HEADPHONE SPECIFICATIONS",
            title="三款头戴式耳机的重量、续航与传输方式",
            table={
                "headers": ["规格", "型号 S", "型号 M", "Aura X1"],
                "rows": [
                    ["最大降噪深度", "-42dB", "-45dB", "-52dB"],
                    ["整机重量", "254g，塑料", "384g，铝合金", "198g，钛金属头梁"],
                    ["开启降噪续航", "30 小时", "20 小时", "48 小时"],
                    ["音频传输", "蓝牙有损压缩", "限指定设备", "超宽带无损传输"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · MODELS AND PRICING",
            title="标准版 2,499 元，专业版增加监听发射器",
            body="两个版本都配备 A3 芯片，支持双设备切换和 14 天试听。可选钛原色、午夜曜石和森雾青。",
            bullets=[
                "Aura X1 标准版售价 2,499 元，适合日常通勤与长途差旅",
                "Aura X1 Studio 售价 2,999 元，随附低延迟监听发射器，方便剪辑时核对声音",
                "前 5,000 名预订用户获赠铝制便携盒和 2 年意外损坏保障",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · AVAILABILITY",
            title="10 月 15 日开始预售，一周后开放门店试听",
            cards=[
                dict(tag="10 月 15 日", title="开放首批预订", desc="当晚 20 时，官网和主流电商开放 1 元预订。", metric="首批 3 万台"),
                dict(tag="10 月 22 日", title="快闪店开放试听", desc="在全国一二线城市的核心商圈设置静音舱，提供盲听对比。", metric="120 家门店"),
                dict(tag="11 月 1 日", title="推送空间音频 2.0", desc="新增个性化声学设置和多人影院共享模式。", metric="免费更新"),
                dict(tag="12 月", title="海外渠道发售", desc="首批城市包括东京、伦敦和旧金山。", metric="计划覆盖 18 国"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · AT THE LISTENING ROOM",
            title="带上自己的播放列表，试试两款耳机",
            body="现场开放 40 组试听设备。除了静音舱，展厅还准备了通勤噪声和录音监听演示，便于比较两版耳机。",
            bullets=[
                "日常听歌可用自己的手机连接标准版，试听后保留个人声学设置",
                "音频创作者可用专业版监听发射器检查画面与声音是否同步",
                "媒体可在服务台登记评测机和声学工程师一对一访谈",
            ],
        ),
    ],
)

RESEARCH_REPORT = dict(
    title="2026 企业生成式 AI 白皮书",
    subtitle="覆盖 12 个行业、1,200 家中大型企业的应用现状、投入回报与治理问题",
    audience="INDUSTRY RESEARCH · 1,200 ENTERPRISES · 2026",
    purpose="向行业决策者、客户与研究团队介绍生成式 AI 的应用现状",
    scenario_id="research_report",
    is_demo=True,
    sections=[
        dict(
            role="evidence",
            eyebrow="02 · ADOPTION AND RETURNS",
            title="68.4% 已投入生产，21% 实现净收益",
            metrics=[
                dict(value="1,200家", label="有效样本", delta="覆盖 12 个行业", subtext="500 强及上市公司占 34%"),
                dict(value="68.4%", label="生产环境采用率", delta="同比增加 29.5 个百分点", subtext="较 2024 年翻倍"),
                dict(value="3.4x", label="领先组平均投资回报", delta="样本前 20%", subtext="按项目收益和投入测算"),
                dict(value="14周", label="标杆项目平均回本周期", delta="比上年缩短 45%", subtext="仅统计已回本项目"),
            ],
        ),
        dict(
            role="context",
            eyebrow="03 · SAMPLE AND DEFINITIONS",
            title="怎样判断一个项目已经投入生产？",
            body="三家研究机构历时 6 个月，追踪了 1,200 家年营收超过 1 亿元的企业。只有进入日常业务、持续产生调用记录的项目才计入生产环境。",
            bullets=[
                "样本中制造业占 26%，金融占 22%，零售占 20%，医疗、能源等行业合计占 32%",
                "用信息主管问卷核对系统调用日志，再对照项目支出和节省的费用",
                "净收益为正的企业占全部样本的 21%，计算时计入了部署和持续运维成本",
            ],
        ),
        dict(
            role="comparison",
            eyebrow="04 · INDUSTRY COMPARISON",
            title="从金融到医疗，生产采用率相差 38 个百分点",
            table={
                "headers": ["行业", "采用率", "优先应用场景", "主要障碍"],
                "rows": [
                    ["金融与保险", "82%", "投研摘要、合规审查", "数据访问范围受限"],
                    ["零售与电商", "76%", "商品文案、智能导购", "渠道间统计口径不同"],
                    ["高端制造", "58%", "工艺排产、质检记录", "设备数据相互隔离"],
                    ["医疗与医药", "44%", "病历整理、文献检索", "错误信息的复核成本高"],
                ],
            },
        ),
        dict(
            role="solution",
            eyebrow="05 · WHERE RETURNS CONCENTRATE",
            title="四类高频任务贡献了 74% 的项目收益",
            cards=[
                dict(tag="01 · 任务选择", title="重复任务更容易衡量", desc="客服、代码辅助、财务核验和营销内容生成，都可比较单件处理成本。", metric="收益占 74%"),
                dict(tag="02 · 数据质量", title="知识治理投入与准确率相关", desc="数据治理预算超过三成的企业，特定任务准确率为样本均值的 2.8 倍。", metric="均值的 2.8 倍"),
                dict(tag="03 · 模型组合", title="按任务复杂度分配模型", desc="81% 的领先企业同时使用通用和专用模型，按需选择推理成本。", metric="成本下降 62%"),
            ],
        ),
        dict(
            role="business",
            eyebrow="06 · LIMITS OF THE STUDY",
            title="中大型企业的结果能推广到小微企业吗？",
            body="样本偏向数字化基础较好的企业。小微企业未纳入本次抽样，采用率可能低 25 至 30 个百分点的估计仍待验证。",
            bullets=[
                "43% 的受访企业低估了指令维护和持续评测所需的人力",
                "缺少权限审计的项目中，52% 被内部评审叫停",
                "只有技术部门参与的项目，后续仍在使用的比例不足 18%",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · A TWELVE-MONTH PILOT",
            title="先记录每笔业务的成本，再决定是否扩大试点",
            cards=[
                dict(tag="第 1 个月", title="选取可核算的任务", desc="找出 2 至 3 个重复流程，记录人工单价、耗时与差错率。", metric="建立成本基线"),
                dict(tag="第 2–3 个月", title="核查数据权限", desc="对敏感字段做脱敏处理，记录每次调用和访问范围。", metric="完成访问审查"),
                dict(tag="第 4–6 个月", title="在原系统中试用", desc="让员工在已有业务界面内处理任务，按周统计实际使用人数。", metric="采用率目标 75%"),
                dict(tag="第 7–12 个月", title="按季度复算回报", desc="合并模型费用、运维投入和人工节约额，再决定哪些流程值得推广。", metric="回报目标 3 倍"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · QUESTIONS FOR FOLLOW-UP",
            title="下一轮调查要追踪哪些费用？",
            body="建议沿用本次 12 个行业的统计口径。将试点成本、稳定运行后的费用和业务收益分开记录，才能解释采用率与回报之间的差距。",
            bullets=[
                "在 120 页行业分册中按行业、规模选择对照组",
                "用脱敏问卷和财务明细复核节约金额，补记返工和人工抽检时间",
                "在 2027 年季度追踪中加入小微企业样本，检验现有估计",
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
            role="evidence",
            eyebrow="02 · 2029 TARGETS",
            title="三年营收从 20 亿到 50 亿元，海外需贡献多少？",
            metrics=[
                dict(value="¥50亿", label="2029 年营收目标", delta="年均复合增长约 35.7%", subtext="相当于 2026 年的 2.5 倍"),
                dict(value="40%", label="海外收入占比目标", delta="目前为 8%", subtext="海外营收需达 20 亿元"),
                dict(value="12国", label="重点海外市场", delta="设立本地团队", subtext="目标进入当地品类前三"),
                dict(value="25%", label="订阅与服务毛利占比", delta="按毛利额计算", subtext="含云服务和耗材订阅"),
            ],
        ),
        dict(
            role="context",
            eyebrow="03 · GROWTH GAP",
            title="海外业务需要新增 18.4 亿元收入",
            body="2026 年海外收入为 1.6 亿元，三年后目标是 20 亿元。同期国内收入要从 18.4 亿元增至 30 亿元。两块业务面临不同的增长约束。",
            bullets=[
                "国内细分市场份额已达 24%，收入增速从 45% 放缓至 16%",
                "欧洲和东南亚同类产品渗透率不足 9%，当地渠道和售后能力有待验证",
                "采购和供应链系统可以复用，定价、客服与招聘需要当地团队负责",
            ],
        ),
        dict(
            role="comparison",
            eyebrow="04 · MARKET ENTRY OPTIONS",
            title="先进入 12 国，能否兼顾速度和售后？",
            table={
                "headers": ["评估维度", "深耕国内", "进入 50 国", "优先进入 12 国"],
                "rows": [
                    ["收入增长", "预计年均 12%", "首批铺货快，复购难估", "目标年均约 36%"],
                    ["资金分配", "集中在现有渠道", "各地备货分散", "按市场表现追加"],
                    ["定价能力", "面临本土价格竞争", "由代理商主导", "当地团队测试价格"],
                    ["售后服务", "沿用现有网络", "依赖外包", "按区域设客服中心"],
                ],
            },
        ),
        dict(
            role="solution",
            eyebrow="05 · INVESTMENT PRIORITIES",
            title="国内守住利润，海外先建渠道，再做订阅",
            cards=[
                dict(tag="01 · 国内产品", title="保留高毛利旗舰系列", desc="优先改善老客户的换购体验，持续跟踪现金流利润率。", metric="目标超过 22%"),
                dict(tag="02 · 海外渠道", title="先验证六个核心市场", desc="海外资源的 70% 投向德国、英国、法国、新加坡、马来西亚和泰国。", metric="资源占 70%"),
                dict(tag="03 · 后续服务", title="试行云服务和耗材订阅", desc="跟踪设备售出后的服务使用和耗材复购，比较订阅与单次购买。", metric="复购目标提高 40%"),
            ],
        ),
        dict(
            role="process",
            eyebrow="06 · FOUR EXPANSION MILESTONES",
            title="三年扩至 12 国，先看德国和新加坡",
            cards=[
                dict(tag="2027 Q1", title="成立海外事业部", desc="任命首批负责人，明确当地定价、营销与招聘权限。", metric="2 个试点市场"),
                dict(tag="2027 年底", title="核算单国经营结果", desc="比较德国和新加坡的直营店与客服成本，验证单国盈利条件。", metric="海外 4.5 亿元"),
                dict(tag="2028 年底", title="扩展至 10 国", desc="建设区域总仓，接入当地大型商超，同步试行会员订阅。", metric="海外 11 亿元"),
                dict(tag="2029 年底", title="覆盖全部 12 国", desc="目标各国业务盈利，订阅用户超过 150 万，总营收达到 50 亿元。", metric="海外 20 亿元"),
            ],
        ),
        dict(
            role="business",
            eyebrow="07 · INVESTMENT LIMITS",
            title="单国试点投入上限为 3,000 万元",
            body="建议将 80% 的新增资本用于产品研发和海外本地化。暂缓跨行业收购，避免用长期补贴换取短期销量。",
            bullets=[
                "每个市场试点满 12 个月复核投资回报，低于目标时暂停追加资金",
                "战略委员会每季检查 6 项经营指标，决定国别预算和研发优先级",
                "各地团队在发售前核对数据处理、产品认证和环保要求",
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · DECISIONS FOR THE COMMITTEE",
            title="请委员会确认首年预算和两地负责人",
            body="若本次会议通过，海外事业部将按首批两国的开店、招聘和客服进度分批申请拨款。",
            bullets=[
                "审议 12 国进入顺序及 2029 年总营收 50 亿元目标",
                "批准设立海外事业部，并审议 2027 年首批 1.2 亿元专项预算",
                "在 2027 年 3 月 15 日前完成德国与新加坡负责人的任命",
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
            role="comparison",
            eyebrow="02 · A WALK THROUGH THE STORE",
            title="从看见杯子到点完一杯茶，哪些地方会变？",
            table={
                "headers": ["顾客接触点", "原有设计", "同类茶饮常见做法", "山野浮光新方案"],
                "rows": [
                    ["杯身", "灰白包装", "暗红底配繁复纹样", "米白、茶绿与朱红印章"],
                    ["菜单", "28 款工艺名称", "单页列出所有茶品", "按一天中三个时段推荐"],
                    ["取茶区", "外卖取餐窗口", "木质隔断分区", "开放闻香吧台与窗边座位"],
                    ["分享", "领取优惠券", "联名贴纸", "季节杯与城市插画"],
                ],
            },
        ),
        dict(
            role="context",
            eyebrow="03 · FIRST-TIME CUSTOMERS",
            title="第一次进店，顾客平均要选 95 秒",
            body="我们访问了 3,000 名年龄在 18 至 30 岁之间的城市白领。第一次来店的人拿起菜单，最常问的是哪一款茶味更浓、哪一款适合下午喝。",
            bullets=[
                "竞品走访中，82% 使用暗红色和书法字体，远处很难分辨门头",
                "顾客在线上看到完整的茶席，进店后却只能在取餐口等杯",
                "菜单先写工艺名称，顾客需要再问一次才能知道口味和茶底",
            ],
        ),
        dict(
            role="solution",
            eyebrow="04 · A FIFTEEN-MINUTE TEA BREAK",
            title="把一刻钟的茶歇放进杯身、吧台和菜单",
            cards=[
                dict(tag="01 · 包装", title="米白留给山形，朱红留给印章", desc="杯身按 60、30、10 分配三色面积，在十米外测试品牌辨识度。", metric="记忆度目标 3 倍"),
                dict(tag="02 · 空间", title="等茶时先闻一闻原叶", desc="在取茶动线上加一段开放吧台，保留靠窗自然光和短暂停留的位置。", metric="拍照率目标 48%"),
                dict(tag="03 · 菜单", title="按喝茶时间推荐", desc="首屏只列晨醒清茶、午后轻乳、晚风无因三组，再按口味细选。", metric="点单目标 20 秒"),
            ],
        ),
        dict(
            role="business",
            eyebrow="05 · CITY COLOUR SERIES",
            title="每座城市选一种颜色，印在当季冷泡杯上",
            body="首季请独立插画师沿本地骑行路线采集色彩。顾客在门店拿到的杯身图案，也能在周末公园茶席上找到。",
            bullets=[
                "试制 4 款限定冷泡杯与帆布袋，用同一组插画连接包装和活动",
                "邀请 20 位设计创作者讲解选色过程，500 位本地体验者记录实际点单和取茶",
                "联合户外品牌在 4 座城市举办周末茶席，记录到场和返店人数",
            ],
        ),
        dict(
            role="process",
            eyebrow="06 · TWELVE-WEEK ROLLOUT",
            title="先试五家店，十二周内完成首批改造",
            cards=[
                dict(tag="第 1–3 周", title="杯身与菜单打样", desc="确认视觉规范，打样 12 款包装，同步调整小程序点单页。", metric="12 款样品"),
                dict(tag="第 4–6 周", title="在上海、杭州试点", desc="选 5 家店测试闻香吧台和新菜单，收集顾客反馈。", metric="2,000 份问卷"),
                dict(tag="第 7–9 周", title="推出秋季联名杯", desc="配合插画师发布和四城茶席，跟踪线上曝光及线下到访。", metric="目标曝光 5,000 万"),
                dict(tag="第 10–12 周", title="推广到重点商圈", desc="根据试点结果修正吧台位置和菜单，再铺到 12 座城市。", metric="覆盖 85 家店"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="07 · FIRST-QUARTER TARGETS",
            title="焕新首季，重点看会员是否愿意再来",
            metrics=[
                dict(value="42%", label="月度会员复购率目标", delta="原为 27%", subtext="提高 15 个百分点"),
                dict(value="¥28", label="目标客单价", delta="跟踪茶具和冷泡包", subtext="周边收入占比目标 18%"),
                dict(value="85家", label="计划改造门店", delta="覆盖 12 城", subtext="统一包装和闻香吧台"),
                dict(value="+240%", label="社交平台提及量目标", delta="跟踪小红书和抖音", subtext="自然分享目标 5,000 篇"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · PILOT APPROVALS",
            title="样杯定稿前，请确认三件事",
            body="建议先用五家试点店的点单时间和顾客反馈决定是否量产。首批可保留旧菜单作对照，分开记录新客与会员的选择。",
            bullets=[
                "确认杯身三色比例和三个时段的系列名称",
                "确定上海、杭州五家门店的改造时间和现场观察负责人",
                "确定 10 月联名合作名单及样杯拍摄排期",
            ],
        ),
    ],
)

TRAINING_DECK = dict(
    title="高效结构化复盘工作坊",
    subtitle="用一次延期案例，练习还原事实、追查根因和制定行动",
    audience="MANAGEMENT WORKSHOP · 90 MIN · PRACTICAL TRAINING",
    purpose="面向项目经理与业务骨干开展复盘方法培训",
    scenario_id="training_deck",
    is_demo=True,
    sections=[
        dict(
            role="context",
            eyebrow="02 · THE MISSED RELEASE",
            title="上线晚了两天，复盘会从哪里开始？",
            body="小组练习以双十一系统延期为例。记录显示，周一确认范围，周三新增需求，周四提测，原定周五上线，实际周日才发布。",
            bullets=[
                "已知事实是上线比计划晚了两天，不能单凭时间线断定是测试团队的责任",
                "需要核实周三新增需求时，谁评估了工作量，是否同步调整了测试计划",
                "如果结论只有加强沟通，下一个项目仍不知道在何时、由谁修改排期",
            ],
        ),
        dict(
            role="evidence",
            eyebrow="03 · TODAY’S WORKSHOP",
            title="90 分钟后，每组交一张改进清单",
            metrics=[
                dict(value="3步", label="复盘方法", delta="事实、根因、行动", subtext="把目标和结果放在一起看"),
                dict(value="90分钟", label="工作坊总时长", delta="70% 用于练习", subtext="改写 18 分钟，小组练习 45 分钟"),
                dict(value="6个", label="跨部门练习案例", delta="研发、运营、交付", subtext="本次选用系统延期案例"),
                dict(value="98%", label="往期学员好评率", delta="两周内复用率 86%", subtext="回访组同类返工减少 40%"),
            ],
        ),
        dict(
            role="solution",
            eyebrow="04 · THREE STEPS TO A RETROSPECTIVE",
            title="复盘三步，先还原事实，再追问根因，最后定行动",
            cards=[
                dict(tag="第一步 · 事实", title="把原目标和结果并排写", desc="按时间列出能查证的动作和数据，把待核实的判断单独放置。", metric="一条时间线"),
                dict(tag="第二步 · 根因", title="追问流程在哪一步失效", desc="沿着五问法向下核查，区分团队可改变的条件和外部限制。", metric="一项关键原因"),
                dict(tag="第三步 · 行动", title="写清下次怎么做", desc="每项行动写明负责人、截止时间和能观察到的完成标准。", metric="一张改进清单"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · EIGHTEEN-MINUTE REWRITE",
            title="用 18 分钟，把模糊评价改成可检查的动作",
            table={
                "headers": ["原结论", "还缺什么", "改写示例"],
                "rows": [
                    ["跨部门沟通不到位", "交接时点与记录", "产品经理在冻结前 48 小时收齐三方签字"],
                    ["测试时间太紧", "提测条件", "开发负责人在提测前附上冒烟测试全通过记录"],
                    ["大家不够重视", "阻塞上报规则", "组长每日开 15 分钟短会，阻塞两小时内上报"],
                    ["下次注意风险", "责任人与检查点", "项目经理每周五更新并发送风险台账"],
                ],
            },
        ),
        dict(
            role="business",
            eyebrow="06 · FACILITATOR NOTES",
            title="主持人怎样把争论带回事实？",
            body="当有人把延期归咎于另一组时，先请他指出时间线上的具体节点。再请当事人补充当时能看到的信息和可供选择的方案。",
            bullets=[
                "先请管理者说出自己漏看的一条信息，给其他人留出补充的机会",
                "白板左栏写已核对的时间和数据，右栏写推测和待查记录",
                "每组最多保留三项行动，请负责人现场说明怎样验收",
            ],
        ),
        dict(
            role="process",
            eyebrow="07 · FORTY-FIVE-MINUTE GROUP EXERCISE",
            title="四人一组，用 45 分钟复盘这次延期",
            cards=[
                dict(tag="00–10 分钟", title="复原发布过程", desc="把开场案例的五个时间点写上白板，圈出新增需求的那一天。", metric="5 个事实"),
                dict(tag="10–25 分钟", title="查找排期失效的原因", desc="用鱼骨图列出两个可能原因，并写出各自需要查验的记录。", metric="2 个假设"),
                dict(tag="25–35 分钟", title="形成改进清单", desc="为下次需求变更设计动作，补上负责人、期限和验收证据。", metric="最多 3 项"),
                dict(tag="35–45 分钟", title="交换清单互评", desc="每组用两分钟说明改法，请另一组指出最难验收的一条。", metric="1 条修改建议"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · SEVEN-DAY ASSIGNMENT",
            title="下周带回一项已完成的改进",
            body="请在 7 天内选一个刚结束的项目，主持一次 45 分钟复盘。会议记录只需一页，让没有参会的人也能看懂发生了什么。",
            bullets=[
                "会前写下目标、实际结果和一条有记录可查的时间线",
                "会上完成三步复盘，最多确定三项改进，并约定下次检查时间",
                "两周后交流一次，把完成证据和仍未解决的困难带回来",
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
            role="evidence",
            eyebrow="02 · Q3 OPERATING RESULTS",
            title="华南三季度回款 4.2 亿元，达成目标的 108%",
            metrics=[
                dict(value="¥4.2亿", label="季度回款", delta="同比 +27.6%", subtext="目标达成率 108%"),
                dict(value="96.8%", label="项目按期交付率", delta="环比增加 4.2 个百分点", subtext="近六个季度最高"),
                dict(value="18.5天", label="平均上线周期缩短", delta="从 42 天降至 23.5 天", subtext="标准实施包覆盖 78% 的项目"),
                dict(value="12项", label="已解决的重点风险", delta="完成率约 92%", subtext="共 13 项，剩 1 项需总部支援"),
            ],
        ),
        dict(
            role="context",
            eyebrow="03 · DELIVERY EXCEPTIONS",
            title="标准版交付提速，定制项目仍需单独跟进",
            body="三季度新签和回款都达到目标的 108%。标准版实施周期缩短了 18.5 天，但南粤冷链和岭南零售仍需单独安排接口联调与范围确认。",
            bullets=[
                "南粤冷链已延期 5 天，两个接口的联调时间需要总部确认",
                "岭南零售还未锁定交付范围，继续变更会影响验收日期",
                "四季度有 28 家客户合同到期，涉及 6,400 万元，应提前 60 天开始续约沟通",
            ],
        ),
        dict(
            role="solution",
            eyebrow="04 · DELIVERY PRACTICES",
            title="哪些做法能沿用到下一批项目？",
            cards=[
                dict(tag="01 · 标准交付", title="复用行业实施包", desc="制造与物流项目使用 12 套标准配置，减少现场逐项设置的时间。", metric="人效提升 46%"),
                dict(tag="02 · 客户预警", title="按周检查账号活跃度", desc="周活跃度下降超过 20% 时，客户团队在 48 小时内联系负责人。", metric="挽回 9 家客户"),
                dict(tag="03 · 研发协作", title="每周确认阻塞问题", desc="大区交付与总部研发一起排定修复日期，每周核对结果。", metric="修复耗时降 65%"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="05 · KEY ACCOUNT REVIEW",
            title="四个重点项目中，两家需要本周介入",
            table={
                "headers": ["客户与项目", "合同额", "交付状态", "下一步"],
                "rows": [
                    ["华兴智造 MES 对接", "1,800 万元", "已验收", "10 月 12 日前核对尾款"],
                    ["南粤冷链调度", "1,450 万元", "延期 5 天", "申请两名工程师到场联调"],
                    ["广域跨境清关", "1,200 万元", "试运行", "提交二期增购报价"],
                    ["岭南零售会员通", "950 万元", "范围待确认", "本周四召开三方评审会"],
                ],
            },
        ),
        dict(
            role="process",
            eyebrow="06 · Q4 COLLECTIONS PLAN",
            title="四季度先完成验收，再落实续约和回款",
            cards=[
                dict(tag="10 月", title="处理两项交付例外", desc="完成南粤冷链接口联调，确认岭南零售范围和验收日期。", metric="目标零逾期"),
                dict(tag="11 月", title="逐户确认续约金额", desc="跟进 28 家客户，按合同额计算续约率，增购目标为 15%。", metric="续约率目标 95%"),
                dict(tag="12 月", title="核对发票与到账日期", desc="逐笔检查验收单、开票记录和付款条件。", metric="回款目标 5.1 亿元"),
                dict(tag="2027 Q1", title="核实新增商机", desc="核对老客户转介绍与行业交流会带来的商机金额。", metric="储备 3.5 亿元"),
            ],
        ),
        dict(
            role="business",
            eyebrow="07 · REQUESTS TO HEAD OFFICE",
            title="本次评审需落实三项总部支持",
            body="南粤冷链的联调排期最紧。续约协议和顾问到岗时间也要在下月前明确，否则会挤占年底的客户交付时间。",
            bullets=[
                "研发安排两名高级网关工程师驻场两周，负责两个接口的联调",
                "法务为 28 家续约客户提供简版协议，将标准审批时长压缩到 24 小时",
                "人力部门提前开放四个资深交付顾问岗位，承接双十一后的新增项目",
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · OWNERS AND DEADLINES",
            title="明日确认驻场名单，11 月 15 日复查回款",
            body="区域运营会在会后 24 小时内把责任人、截止时间和验收记录写入同一张跟进表。未确认的事项保留为待办。",
            bullets=[
                "研发负责人明日中午前确认两名工程师和到场日期",
                "区域总监下周一逐户检查 28 家客户的续约进度",
                "财务负责人在 11 月 15 日例会上更新已到账金额与剩余差额",
            ],
        ),
    ],
)

KEYNOTE_SPEECH = dict(
    title="重塑创造力：一人即团队的 AI 时代",
    subtitle="2026 全球数字创作者峰会主旨演讲 · 当工具开始理解意图，人类的边界在哪里？",
    audience="OPENING KEYNOTE · GLOBAL CREATORS SUMMIT 2026",
    purpose="面向大会观众分享 AI 辅助创作的工作方式与取舍",
    scenario_id="keynote_speech",
    is_demo=True,
    sections=[
        dict(
            role="business",
            eyebrow="02 · A SOUND MAP IN ONE WEEKEND",
            title="一位建筑师，想把老街的声音留住",
            body="想象一位从没写过代码的建筑师。她走过二十条老街，录下早点摊的锅铲声、路口的车铃声。一个周末，她把录音做成了一张可以听的地图。",
            bullets=[
                "她先写下 20 段街区故事，再请三个 AI 助手分别整理录音、画地图和写代码",
                "她试了 14 版配色，最后选了接近黄昏的那一版",
                "48 小时后，第一版可以用了。这个故事里，首月有 40 万人打开了地图",
            ],
        ),
        dict(
            role="context",
            eyebrow="03 · THE CREATIVE DECISION",
            title="地图能自动生成，第一段声音该放什么？",
            body="假如第一段声音由你来选，你会放车流、钟声，还是熟悉的邻居卷起铁门的声音？三个选择，带我们走进的是三条不同的街。",
            bullets=[
                "录音可以批量整理，选哪一段当开头，却决定了观众先遇见谁",
                "界面可以很快重画，哪些细节值得留下，需要回到那条街上判断",
                "当制作时间减少九成，省下的时间可以用来再听一次、再问一个人",
            ],
        ),
        dict(
            role="solution",
            eyebrow="04 · THREE WAYS OF WORKING",
            title="同一张声音地图，创作者有三种工作方式",
            cards=[
                dict(tag="01 · 自己操作", title="逐条剪辑和标注", desc="假设八成时间花在软件操作上，留给故事的就只剩两成。", metric="两成时间想故事"),
                dict(tag="02 · 逐项委托", title="请助手先整理素材", desc="先把录音转成文字，再按街区归类。创作者逐项检查地点和人物。", metric="整理提速 3 倍"),
                dict(tag="03 · 分头制作", title="让三项工作同时进行", desc="先确定观众听到的第一段声音，地图、音频和交互可以并行试做。", metric="原型提速 10 倍"),
            ],
        ),
        dict(
            role="evidence",
            eyebrow="05 · SIGNALS AND A QUESTION",
            title="作品做得更快，观众又记住了什么？",
            metrics=[
                dict(value="10倍", label="原型制作速度", delta="示例项目用时 48 小时", subtext="比较相同范围的首版"),
                dict(value="500万", label="活跃共创者", delta="示例平台年增长 310%", subtext="含独立创作者和小型工作室"),
                dict(value="73%", label="高分作品的评语", delta="提到审美或观察力", subtext="观众在意创作者看到了什么"),
                dict(value="2030", label="留给未来的问题", delta="一家只有一个人的公司", subtext="能否创造十亿美元的价值？"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="06 · WHO MAKES THE CALL",
            title="把决定权留在哪一步？",
            table={
                "headers": ["创作环节", "自己动手", "交给助手", "创作者做决定"],
                "rows": [
                    ["提出问题", "重走一条熟悉的街", "整理访谈里的线索", "选择要讲的那个人"],
                    ["探索原型", "画出第一条路线", "一小时试做 50 种布局", "挑出最容易边走边听的一种"],
                    ["调整色彩", "拍下黄昏的老街", "生成不同色温的样张", "保留原来路灯的颜色"],
                    ["完成故事", "听完所有录音", "去掉重复片段", "决定最后一秒要不要留白"],
                ],
            },
        ),
        dict(
            role="process",
            eyebrow="07 · FOUR CREATIVE HABITS",
            title="下一个周末，可以试试这四个习惯",
            cards=[
                dict(tag="01 · 观察", title="存一段亲耳听到的声音", desc="连同录音写下地点、时间和你当时注意到的细节。", metric="一份原始素材"),
                dict(tag="02 · 提问", title="给作品选一位观众", desc="写下他会在什么地方打开作品，最想从中带走什么。", metric="一位具体观众"),
                dict(tag="03 · 试做", title="每周交出一个能用的版本", desc="请朋友独立试一次，留意他第一次停下来的地方。", metric="每周一版"),
                dict(tag="04 · 倾听", title="回到故事里的人身边", desc="把完成的片段放给当事人听，问他有没有听出那条街。", metric="一次回访"),
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · A QUESTION FOR THE AUDIENCE",
            title="如果只有 48 小时，你想留下哪一段声音？",
            body="也许你已经想起一个地方。今晚把那个地名写下来，再写下你最希望谁听见它。",
            bullets=[
                "明天出门时带上手机，录下一段只有你会留意的声音",
                "用这个周末做出第一版，给十位听众试用",
                "等他们听完，问问哪一刻让他们想起了自己的街",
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
            role="solution",
            eyebrow="02 · SELECTED PROJECTS",
            title="三件作品，分别处理查找、选择和阅读",
            cards=[
                dict(tag="01 · 效率产品", title="Kova 协同工作台", desc="我重排了导航和任务入口，补齐深色模式。让常用任务集中在同一屏。", metric="任务耗时降 42%"),
                dict(tag="02 · 品牌设计", title="Nori 洗护包装", desc="我用胶片色调区分不同香型，重做瓶身和外盒。新品首季进入榜单前三。", metric="转化率提高 68%"),
                dict(tag="03 · 硬件交互", title="Velo 骑行仪表", desc="我负责高对比仪表和骑行导航。项目获得红点与 iF 两项设计奖。", metric="两项设计奖"),
            ],
        ),
        dict(
            role="comparison",
            eyebrow="03 · KOVA 3.0 IN DETAIL",
            title="Kova 的四次修改，哪些经受住了上线检验？",
            table={
                "headers": ["用户遇到的问题", "初版尝试", "最终方案", "上线后变化"],
                "rows": [
                    ["常用功能难找", "折叠二级菜单", "集中四个入口，增加命令面板", "查找耗时降 51%"],
                    ["看板信息太密", "缩小字号", "分三级字重，按需展开详情", "首日留存提高 22%"],
                    ["多端样式不一", "逐页调整间距", "统一 120 个语义化样式变量", "研发实现提速 2.4 倍"],
                    ["协作反馈零散", "增加消息弹窗", "允许页内批注转成任务", "日均互动提高 38%"],
                ],
            },
        ),
        dict(
            role="process",
            eyebrow="04 · FROM PROTOTYPE TO RELEASE",
            title="从用户找不到入口，到新导航上线",
            cards=[
                dict(tag="01 · 观察", title="跟着用户完成一次任务", desc="记录每次返回和停顿，再核对行为数据，确定最费时的一步。", metric="一个关键问题"),
                dict(tag="02 · 试做", title="用同一批任务测试三版导航", desc="只换入口位置，保留任务内容，让用户自行找到目标页面。", metric="三版原型"),
                dict(tag="03 · 交付", title="把例外情况放进组件库", desc="补齐空页面、超长标题、深色模式和小屏幕的显示规则。", metric="四类边界情况"),
                dict(tag="04 · 验收", title="上线两周后再做一遍", desc="对比同一任务的操作路径、完成时间和用户反馈，记录下一轮修改。", metric="两周回访"),
            ],
        ),
        dict(
            role="context",
            eyebrow="05 · DESIGN NOTES",
            title="我在哪里决定删掉一个入口？",
            body="Kova 的初稿把二级菜单收了起来，画面变干净了，老用户却要多点一次才能找到任务。我把四个高频入口重新放回了首页。",
            bullets=[
                "动笔前先看五次用户操作，记下他们靠什么认出常用功能",
                "评审时把新旧路径放在一起，比较完成同一件事需要几步",
                "交付后保留修改理由，方便下一位设计师判断哪些细节可以改",
            ],
        ),
        dict(
            role="evidence",
            eyebrow="06 · FIVE YEARS OF WORK",
            title="五年交付 28 个项目，怎样衡量改版效果？",
            metrics=[
                dict(value="28个", label="已上线项目", delta="从新产品到旧版改造", subtext="涵盖应用、网站、品牌和硬件"),
                dict(value="6项", label="设计奖项", delta="红点、iF、TDC", subtext="作品入选 2025 亚洲设计年鉴"),
                dict(value="3.2亿", label="产品累计触达用户", delta="按项目汇总", subtext="多款应用评分为 4.9 分"),
                dict(value="+54%", label="改版项目平均转化增幅", delta="按各项目自身基线比较", subtext="仅统计有前后记录的项目"),
            ],
        ),
        dict(
            role="business",
            eyebrow="07 · MY ROLE ON THE TEAM",
            title="我负责什么，哪些工作由团队共同完成？",
            body="在 Kova，我负责导航原型、交互规则和组件验收。产品经理定义留存口径，工程师实现命令面板，上线结果由三方共同复盘。",
            bullets=[
                "约 50% 的时间用于用户任务分析、流程设计和可用性测试",
                "约 35% 用于色彩、字体、组件库及品牌视觉规范",
                "约 15% 用于与前端核对 HTML 和 CSS 实现，借助 AI 快速试做交互原型",
            ],
        ),
        dict(
            role="closing",
            eyebrow="08 · PROJECT REVIEWS AND CONTACT",
            title="面谈时，可以一起试用 Kova 的两版原型",
            body="我在上海，也接受远程协作。目前关注资深产品设计师、品牌视觉负责人岗位，以及有明确交付范围的设计顾问项目。",
            bullets=[
                "可以现场演示三个项目的 Figma 原型和上线效果",
                "若团队正在改版，可挑一个高频任务，一起比较新旧操作路径",
                "联系邮箱为 linyu.design@example.com",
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
    brief.update(style_id=style_id, sample_art=True, medium="meeting")
    for section in brief["sections"]:
        section.setdefault("sources", list(SRC))
    return brief
