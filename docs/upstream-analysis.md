# 上游架构与迁移索引

来源与固定版本见 [NOTICE](../NOTICE.md)。从 main 取该提交完整工作树，pstack 下 85 个跟踪文件。复查用 git ls-tree -r 74dd2291 pstack（在包含该提交的上游仓库执行）。.gitignore 仅排除 node_modules、桌面元数据和日志。.cursor-plugin/plugin.json 指向 skills 和 agents，仓库字段仍指 cursor/plugins，取材以实际克隆的 poteto/plugins 为准。

README 的十五条入口说明漏列 opening-a-pr。唯一 agent 由描述提示复用会话，再完整读取 poteto-mode，通过内联索引下钻叶子。执行依赖宿主解释 Markdown，插件清单并不安装这些传递依赖。以下分表组成有向图，行名指向引用项，区分流程调用与原则引用。体量按文件或读取路径衡量，不推算 token。

- [主调度及16条分支](router.md)
- [20条工程原则](principles.md)
- [6个调查、设计和评审模块](review.md)
- 余下7项见下表。字符数为本次工作树 SKILL.md 的 PowerShell Length，未含附录。

|节点及成本|触发与输入 → 操作 → 输出|出边及平台耦合|决策、风险与落点|
|---|---|---|---|
|automate-me 7598|定制风格 → 查旧版日期，分片挖掘、多选澄清、归类、起草、评阅 → 个人模式 PR|poteto-mode 样例、unslop、create-skill、AskQuestion、agent-transcripts、Task、.cursor/skills，低移植性|MERGE 到 evolution，跨片重复有价值，默认挖掘及推送越界，改用获准样本并仅提案|
|figure-it-out 5216|无匹配或大型迁移 → 量化范围、基线、风险排序、逐项假设实验、整体验收 → 流程与审计|poteto-mode、prove-it-works、never-block-on-the-human、foundational-thinking、architect→arena、laziness-protocol、separate-before-serializing-shared-state、sequence-verifiable-units、show-me-your-work、encode-lessons-in-structure。Todo 和跨模型裁判耦合中|MERGE 到主入口兜底，取消机械任务的高成本评审|
|setup-pstack 3158|配置角色 → 枚举 Task 型号、读旧规则、确认列表、校验并覆盖 → alwaysApply mdc|AskQuestion、模型目录、全局规则，低移植性，所有选角者可读覆盖|REPLACE 为 collaboration 当次能力检查，避免全局污染与失效型号|
|show-me-your-work 6844|无人值守或要求留痕 → 追加决策、对账、异模型审计 → TSV 和关注点|unslop、encode-lessons-in-structure、工作区记录、Task、Bash，移植性中|MERGE 到 context。模板和 log.sh 的六列保留语义，脚本会补 UTC 表头、清理制表换行与公式前缀，但依赖 Bash 且无多写者协调。改由主控追加 Markdown，更正另记，避免原文要求只追加又删除错误行的冲突|
|tdd 3580|明确请求或有廉价复现 → 最窄失败样例、修复、邻近回归 → 前后证据|无硬依赖，可移植|KEEP 红绿规则并入入口，昂贵场景注明替代证据，避免把环境失败当红灯|
|typescript-best-practices 1717|读写 TS → 先定边界再选联合、品牌、收窄与派生 → 类型及检查|type-system-discipline、boundary-discipline、patterns.md 例集，无平台绑定|ADAPT 到 typescript，避免每次阅读都载入示例，区分合法断言与绕过校验|
|unslop 6466|所有文稿 → 扫描31种模式、重写、自审 → 简明文本|无工具依赖，英文风格移植性中|MERGE 到输出规则。删掉英文标点硬约束和强加个人语气，保留可核实的具体措辞|

## 外部边界

REMOVE 专用 agent 包装、固定模型表、全局规则写入和自动发布。cursor-team-kit 的 deslop 用差异审阅替代，control-cli 和 control-ui 由实际终端与可见界面工具替代。内置 babysit、loop 需要可用持续执行设施，缺失时只在当前回合推进并保存断点。create-skill 对应 authoring-a-skill。Plan、Todo、AskQuestion 可退到文本，Task 的派发与恢复可退到文件。外部数据源与其他可选依赖详见六模块分表。
ADD 五层上下文、交接协议与校验、四域路由、对照评估。单入口让宿主只发现一个描述，保留按名点选的能力，代价是失去独立斜杠命令。
