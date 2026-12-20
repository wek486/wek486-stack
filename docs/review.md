# 调查、设计、评审与复盘的上游分析

范围为 pstack/skills 中下列六个目录的 SKILL.md 与全部 26 份参考文件。体积按本次检出的文件字节求和，包含参考材料，不代表每次加载量或实际 Token。六者均改为 [review.md](../skills/wek486-mode/references/review.md) 同名章节，按需取用。上游的固定模型列表和 Task 参数不随流程移植。

## 功能与取舍

|上游及决策|职责、触发与输入|上游执行过程与输出|Cursor 耦合、上下文与可移植性|缺陷及调整|
|---|---|---|---|---|
|architect ADAPT|非平凡设计、用户要求设计时，以需求与现有调用约束为输入|追踪现状，按调用示例推导类型和模块图，多方案综合，可选确认，填充实现，重复偏差时重画，输出草图及取舍|阶段 Todo 和指定模型，11066 B，叠加 how、why 与多份方案，设计方法易移植|候选被要求再读完整主流程，易递归。限定候选只产草图，设计任务止于方案|
|arena ADAPT|需要多条路线探索同一产物，以共同任务与验收要求为输入|私有评分表、隔离生成、只读异族模型交叉评分、主审选底稿、移植优点并验证，产物附综合记录|Todo、后台 run_in_background、指定模型及类 Unix 临时路径，5117 B，全文候选随人数增长，调度需替换|默认多路成本高，失败可能没有候选。限定产物大小，按收益启动，报告缺席，单人顺序比较|
|how MERGE|解释运行链、归属、分层或受邀做架构批评，输入问题与源码|简单也派解释员，复杂先派 2–4 个探索员再汇总，选做批评。输出链路、文件地图、陷阱和裁决|generalPurpose、readonly、Glob/Grep/Read，18595 B，批评者重复接收解释，检索可移植|小问题多一次交接，改成直接追踪。共用 interrogate 裁决|
|why ADAPT|追溯设计理由、回归历史、阈值，输入问题、符号和时间范围|定位代码与提交，七类调查员并查，综合并抽查引文，输出证据层级、反例、缺口与改动约束|依赖 Cursor 的 mcps/ 或工具清单与非只读 Task，78235 B，调查结果另计，证据法可移植|假定 Git 与 gh 永远可用，默认查遍数据源。按授权和线索逐层扩大，区分未查、无权与空结果|
|interrogate ADAPT|用户要求挑战实现或独立审查，输入意图、指定文件或相对基线的差异|同题同量表只读评审，合并异同，主审复核可达性，返回四档裁决，不自动修复|Task、模型标识及 readonly，22122 B，每份差异与量表重复发送，评审方法易移植|模型失配还要求另开配置 PR。去掉外发，文件长度只作提示，单个严重发现也要验证|
|reflect ADAPT|用户要求复盘、复杂流程落地、纠偏或反复试错，输入会话或摘要|匹配当前 JSONL，三路看判断、工具和遗漏，再综合，检查结构化替代，输出接受、拒绝、待办与修改记录|agent-transcripts 三种布局、Task 非只读模式、MCP、内建 create-skill，21568 B，原文三次读取，摘要路线可移植|自动报待办有外发风险，改用脱敏证据摘要，仅提建议，授权后变更并回归|

## 上游依赖邻接表

方向从调用方到被调用方。括号内为条件或方法引用。原则省略 principle- 前缀。参考文件均相对各自 references/，省略 .md。

- architect → how（既有系统）、why（重划所有权）、arena、interrogate（可选）、runner-prompt、rationale-template。主文引用 exhaust-the-design-space、foundational-thinking、outcome-oriented-execution、redesign-from-first-principles、fix-root-causes、subtract-before-you-add。runner-prompt 回指 architect 与模板，另引 separate-before-serializing-shared-state、encode-lessons-in-structure、boundary-discipline、make-operations-idempotent、laziness-protocol、minimize-reader-load。
- arena → separate-before-serializing-shared-state、laziness-protocol、redesign-from-first-principles、prove-it-works。无专属参考文件。
- how → explorer-prompt、explainer-prompt、critic-prompt 与 critique-rubric（批评）、interrogate（裁决方式）、why（动机分流）。
- why → how（机制分流）、investigator-prompt、synthesizer-prompt、epistemics、source-playbook → sources/ 下 code-archaeology、linear、notion、slack、datadog、sentry、databricks。incident-postmortem 为防御代码附加视角。databricks 另指外部 databricks-use-dbt-models。
- interrogate → reviewer-prompt、rubric、code-quality-review、lead-judgment。无其他必调 Skill。
- reflect → judgment-reviewer、tooling-reviewer、divergent-reviewer、synthesizer、encode-lessons-in-structure、外部 create-skill（新增、调描述或实质修改）、可选校验器及团队工单系统。

## 来源适配细节

why 的七类示例提供不同的证据。Git 需要沿重命名与压缩合并回溯。工单要检查父单与范围变化。文档需要区分草稿和定稿。聊天应还原线程和日期。监控要检查保留期和同期变更。异常系统要排除重新分组与采样影响。数仓要先确认表结构、去重、刷新延迟和埋点变化，只取限定时间窗内的聚合值。事故复盘的行动项能把现象连到修改。原版主文倾向从空结果推断未立项，而 epistemics 提醒证据缺失不能证明不存在。这里采用后者。
