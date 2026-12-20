# poteto-mode 的调度与迁移

审读基线为 poteto/plugins 的 74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12 下 pstack/skills/poteto-mode。范围含入口、全部 playbooks 和 references/plan.md。以下尺寸按本地检出字节计算，受换行影响，不代表 token。

## 入口决策 ADAPT → wek486-mode

- 原职责是把个人工程偏好编排成执行合同。显式名称、斜杠命令或风格请求触发，元数据关闭模型自动触发。输入含目标、疑问类型、代码边界、是否无人值守及当前工具。输出按场景包含判断、证据、取舍和未决项，可能产生代码、决策日志和 PR。
- 原顺序为多步任务先列待办并读原则索引，再全文加载命中叶子，逐字复制流程，注明跳过原因，探明数据形态，分派执行，主控复核，按消费者与维护者的影响汇报。能实验的事实自行测量，偏好问题再询问。保留证据和判断，压缩待办与汇报格式。
- 入口 14560 字节，另付流程、叶子和可能的多角色对话。固定四模型、跨函数必探索、并行必选优和重复抄录让微改也昂贵。改用风险和写集触发，叶子按场景聚合，一次读取当前分支，串行可用。命令和角色绑定可移植性低，证明方式可移植性高。
- 宿主依赖含 AskQuestion、Task 后台运行及 agent 模式下 MCP、poteto-agent、setup-pstack 指定角色模型、Cursor 内置 create-skill、babysit、/loop、工作区 agent-transcripts、云会话、Bugbot 与安全审查评论。cursor-team-kit 提供 deslop、control-cli 和 control-ui。另有 Git worktree、gh 和团队堆叠工具。迁移后按真实能力读取、操作和等待，对审查意见逐条复核。原先可直接发团队消息、更新工单、另开修复 Skill 的 PR，现均须在用户授权内，禁用默认外发及破坏性清理。

## 原始依赖邻接表与迁移

根 → 全部 20 个 principle-*（按需读取叶子）、how、architect、interrogate、unslop、show-me-your-work、setup-pstack、poteto-agent、figure-it-out（跨域或无匹配）、下表全部流程和上述宿主工具。表内原则省略 principle- 前缀，control 表示对应操作面，PR 表示 opening-a-pr。入口虽有统一 PR 尾步，调查等只读流程显式排除，迁移后统一采用授权判定。每行 ADAPT 至 references/flows/ 同名文件，除标注的合并和移除项。箭头表示条件边，非全部必调。

|流程及字节|原触发、动作与产出|出边|迁移取舍|
|---|---|---|---|
|investigation 1138|只读解释、质疑或选型，跟踪机制并给引用与判断|how、why、unslop → bug-fix 或 feature|保留只读边界，去掉空吞吐检查|
|bug-fix 2512|复现后分割假设，用运行证据锁定机制，修复后同面复测|control、how、why、/loop、architect、interrogate、tdd、sequence-verifiable-units、PR|去掉指定修复模型与强制提交，保留红绿证据且脱敏|
|perf-issue 902|慢请求等先取基线再单变量修改，对比 trace|control、how、architect、sequence-verifiable-units、PR|固定负载并评估噪声，免强制 SQLite|
|runtime-forensics 1338|在线异常采信号、验证机制、定位到行|control、guard-the-context-window → bug-fix 或 perf-issue|限制在线注入，仅获准环境做探针|
|trace-forensics 2094|已有采样离线查询、符号映射、配对比较|guard-the-context-window → bug-fix 或 perf-issue|按格式聚合，无对照降为假设|
|feature 2784|行为变化先定形，拆阻塞项、并行写集与共享状态，逐块验收|how、architect、arena、interrogate、separate-before-serializing-shared-state、sequence-verifiable-units、control、PR|保留四维拆分，解除强制嵌套委派|
|refactoring 3571|特征测试锁定契约，删减、迁移、等价验证并衡量阅读负担|how、architect、figure-it-out、prove-it-works、foundational-thinking、redesign-from-first-principles、subtract-before-you-add、laziness-protocol、migrate-callers-then-delete-legacy-apis、minimize-reader-load、sequence-verifiable-units、control、PR|外部兼容政策优先，禁止机械删接口|
|prototype 2546|用隔离草图比较可观测分歧并建议方向|laziness-protocol 的例外、exhaust-the-design-space、control → feature 或 architect|减少依赖，草图不直接投产|
|visual-parity 1356|迁移前冻结基线，按组件逐像素比对|separate-before-serializing-shared-state、control、/loop、PR|保留严格零差，去掉无限循环|
|authoring-a-skill 870|编写规则，检查元数据、引用与样例|create-skill、encode-lessons-in-structure、PR|直接做结构和行为检查|
|eval 3141|自然请求、隔离候选、盲评、核对实际读取和产物|arena、agent-transcripts|固定模型隔离自变量，记录盲评限制，禁止越界读历史|
|autonomous-run 1430|无人值守先定退出条件，再监听、迭代并留痕|/loop、sequence-verifiable-units、show-me-your-work|无唤醒工具只在当前会话推进，连续停滞要换路|
|session-pickup 2004|定位旧记录，对照分支恢复待办，验证历史结论|agent-transcripts、guard-the-context-window、prove-it-works → 目标流程|以最新要求和当前代码裁决，允许关键复测|
|pause-safely 1519|暂停、重启或压缩前收尾保存恢复点|show-me-your-work → session-pickup|REMOVE 强制 WIP 提交，区别暂停与继续|
|multi-phase-plan 92 + 5119|转向 references/plan.md，原按文件数筛选，探查后只交付含静态和实际运行验收的阶段计划|全部原则、AskQuestion、poteto-agent 或 generalPurpose、how、interrogate、deslop、unslop、show-me-your-work、create-skill、control、babysit|MERGE plan，按风险拆分，明确仅规划和已授权实施的区别|
|opening-a-pr 1402|隔离工作树、整理提交、建 PR、查看状态和评论|Git、gh、deslop、unslop、interrogate、babysit|REMOVE 默认硬重置、改写历史、外发与无限跟踪|
