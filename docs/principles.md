# pstack 原则审读与出边

依据 poteto/plugins 74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12 的 pstack/skills/ 下各同名目录 SKILL.md。B 为 Git 对象字节数，表示整篇加载规模，不推算 token。编号列构成有向邻接表，出边是正文点名的技能、对照或互补原则，≈ 表示概念指向，空边记 —。没有强制执行依赖。20 个文件都用 disable-model-invocation 元数据限制触发，正文均无 Cursor 专属 API。移除对该开关的依赖，按场景导航。可移植性「通」表示可直接用文字执行，「条件」表示依赖可选工具、语言或权限。决策指行为，统一收在 [场景索引](../skills/wek486-mode/references/principles.md) 内，无需注册 20 个入口。

|号|技能|B|场景及职责|输入 → 方法 → 产物|出边|移植|决策及风险处理|
|---|---|---:|---|---|---|---|---|
|01|principle-boundary-discipline|1662|建模，接入外部数据|配置或报文 → 解析收窄，薄适配层调用纯函数 → 领域值或错误|—|通|ADAPT 内部信任以不变量仍成立为限，跨权限重新检查|
|02|principle-build-the-lever|2655|交付，非平凡改动的可重放性|人工样本 → 脚本重跑比对或分派只读配方 → 可复查工具|09、03、15|条件|ADAPT 强制新增文件代价高，先查已有命令|
|03|principle-encode-lessons-in-structure|2243|演进，反复纠错|纠正记录 → 分级选类型、lint、助手或运行检查 → 防回归机制|—|条件|ADAPT 两次同类信号未必同因，先确认证据并测误报|
|04|principle-exhaust-the-design-space|1055|设计，无先例且有多解|交互或架构约束 → 并排比较两三种草案 → 选择|—|通|KEEP 原版排除机械任务，补统一比较指标以免偏好主导|
|05|principle-experience-first|1308|设计，功能取舍|核心路径和消费者 → 原型检查反馈、失败态和维护负担 → 优先级|07|通|ADAPT 精简提案不能自行砍掉验收项|
|06|principle-fix-root-causes|1252|诊断，缺陷定位|症状 → 复现、插桩、回溯和同类搜索 → 根因修复|—|条件|ADAPT 重启异常先用副本比较缓存，限制同类修复范围|
|07|principle-foundational-thinking|1626|建模，工作排序|访问路径 → 设计结构、隔离并发、安排公共设施 → 基础类型与顺序|≈19|通|MERGE 与 16 合并，避免先建无收益设施|
|08|principle-guard-the-context-window|1152|交付，大输出与长任务|相关文件和阶段预算 → 筛选、隔离、压缩 → 摘要|—|条件|ADAPT 缺代理时本地过滤，保留定位和版本供恢复|
|09|principle-laziness-protocol|1268|简化，新增层次前|改动方案 → 查删除机会、集中决策、缩短信号路径 → 小差异|—|通|MERGE 与 12、19 共用检查，取消机械三层阈值|
|10|principle-make-operations-idempotent|1390|并发，重试与重启|残留状态 → 对账、接管活跃实例、重复执行 → 收敛终态|—|通|ADAPT PID 可复用，清理前确认所有权和存活性|
|11|principle-migrate-callers-then-delete-legacy-apis|1152|迁移，无外部兼容负担|旧调用清单 → 同批更新测试和调用，删除旧入口 → 单一契约|—|通|KEEP 查动态调用防漏，外部依赖不明时保留|
|12|principle-minimize-reader-load|1734|简化，代码难追踪|层次与可变状态 → 内联无效包装、缩小状态范围 → 可追溯来源与写者|08|通|MERGE 与 09 合并，单调用者也可能承担隔离责任|
|13|principle-never-block-on-the-human|1596|交付，等待决策|意图与可逆性 → 自主执行或询问 → 结果与假设|—|条件|ADAPT 可逆性不代表获权，敏感或外发另核授权|
|14|principle-outcome-oriented-execution|1132|迁移，分阶段重写|目标及断点 → 局部检查、最终静态和运行验证 → 终态证据|—|条件|ADAPT 禁止中间破坏蔓延至共享分支，显式回退点|
|15|principle-prove-it-works|2068|交付，完成前验真|产物 → 查实际值、端到端运行、重放核验 → 直接证据|show-me-your-work|条件|ADAPT 缺环境标未测，留证需脱敏|
|16|principle-redesign-from-first-principles|943|建模，需求变化|受影响设计 → 假设从初始即有要求，传播契约 → 分步改造|—|通|MERGE 与 07 合并，用引用定位约束重设范围|
|17|principle-separate-before-serializing-shared-state|1631|并发，多方写入|共享写点 → 按所有者分离，必要时锁或单写 → 互斥方案|—|通|KEEP 补读端合并验证以防漏写|
|18|principle-sequence-verifiable-units|2290|交付，批量变更|基线 → 每单元变更前后运行检查 → 可重放红绿序列|15、02|条件|ADAPT 禁止自动 rebase 用户工作，以记录当前基线替代|
|19|principle-subtract-before-you-add|1187|简化，扩展前减负|现状及使用证据 → 删除冗余、裁减模板 → 较小基础|—|通|MERGE 与 09 合并，先证明无消费者|
|20|principle-type-system-discipline|3817|建模，类型签名|权威模式 → 派生类型、区分语义 ID、穷尽变体 → 受约束模型|typescript-best-practices、01、03|条件|ADAPT 动态语言以解析与契约测试补足，避免伪造编译保证|

## 冲突裁决

18 的逐步通过与 14 的阶段性破坏按验收边界协调。隔离迁移内部可暂时无法全量编译，各单元仍须通过预先声明的局部检查，汇合点恢复全量验证。02 的工具优先与 09 的最小变更按可复验收益协调。先复用现成测试，人工不可可靠复核时再新增脚本。08 优先保护主上下文，16 所需全局视角由引用图和证据定位提供。
