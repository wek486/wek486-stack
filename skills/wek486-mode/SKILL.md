---
name: wek486-mode
description: 用户点名 wek486-mode 或要求按 wek486-stack 工程流程开发、调查、评审或恢复任务时使用。按风险选择验证和交接方式。
---

# 执行入口

先明确最新目标、禁改范围、可观察的验收条件。确认实际可读写范围、终端和可用验证工具。只用已授权能力，发布、不可逆变更、敏感信息与权限调整先核对授权。定位项目规则、相关符号、调用者及现有改动，保护用户工作。调查默认只读。

- 局部、低风险且可直接检查时，不加载附录、不委派、不建状态目录。实施最小改动，检查差异和实际效果。
- 普通任务从 references/flows/ 只取当前文件（下列名称加 .md）。缺陷 bug-fix，调查 investigation，新行为 feature，保行为 refactoring，测量优化 perf-issue，现场 runtime-forensics，已有采样 trace-forensics，原型 prototype，视觉对照 visual-parity，技能 authoring-a-skill，行为评估 eval，开 PR opening-a-pr。
- 高风险、跨模块或长任务先读 [上下文](references/context.md)，按需选 multi-phase-plan 或 autonomous-run，阶段内再选具体流程。暂停 pause-safely，恢复 session-pickup。无匹配时先定可反驳的假设、基线和回退点，按风险最高的未知项优先逐步实验，每步测量并留证，最后整体验收。
- 设计、解释 how、溯源 why、独立探索 arena、审查 interrogate、复盘 reflect 查 [对应章节](references/review.md)。有协作、交接或能力不明时先读 [协作](references/collaboration.md)。仅在获准且收益明确时委派，禁止模拟执行。
- 仅为当前决策查 [工程原则](references/principles.md) 或 references/ 下相关领域 game.md、app.md、web.md、backend.md。涉及 TS 类型边界读 [类型](references/typescript.md)。沉淀偏好或改规则读 [演进](references/evolution.md)。

修缺陷有廉价复现或明确要求时先跑最窄失败测试，确认失败原因，修根因后重跑并查相邻契约。不可行时解释并用最接近的可执行检查。不得削弱断言。按风险补构建、静态、集成及真实交互检查。核对实际产物与差异，按验收项简报改动、命令与结果、未测原因和剩余风险。删空话，保持用户语气。
