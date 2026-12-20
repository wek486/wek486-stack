# wek486-stack 0.2.0

一个可复制的工程 Skill，带 16 个按需流程、4 个领域模块和可校验的交接包。入口只在点名或要求该工作流时使用。宿主负责工具执行，纯文本环境可按同一规则手动交接。

[双端 CLI 试验与恢复步骤](docs/relay.md) · [实测汇总](evals/relay/report.json)。在 Windows 上已实测 Codex CLI 与 Claude Code 双向只读派发、回收与恢复。未开放自动写入。

## 在 Codex 试用

解压后在本目录打开终端，使用 Python 3.10+。先指定已有项目目录，示例路径请换成自己的。安装仅复制技能目录，目标已存在则退出，不写全局配置。

```powershell
python install.py "D:\path\to\project"
```

在目标项目新会话选择 `$wek486-mode`，或直接给出下面的请求。安装前也可以把路径换成本仓库的 skills/wek486-mode/SKILL.md。

> 请读取 .agents/skills/wek486-mode/SKILL.md，按 wek486-mode 排查购物车同价商品漏算，先复现再修复，给出验证结果。

> $wek486-mode 设计 Rust + Tauri 跨平台游戏启动器。先明确启动、取消、失败恢复和 IPC 权限边界，只交设计与首个可验证切片。

不假设客户端提供 /wek486-mode 命令。更新时先比较并备份本地定制，卸载只移走本次复制的 wek486-mode 子目录。其他客户端见 [兼容性](docs/compatibility.md)。

## 复验

Markdown 本身无需 Python。下列命令在已有虚拟环境中运行，协议检查依赖 jsonschema。

```sh
python -m pip install -r skills/wek486-mode/requirements.txt
python -B -m unittest verify test_relay
python evals/report.py
cd skills/wek486-mode
python scripts/check.py bundle examples/task.json examples/result.json examples/handoff.json
```

[交接说明](skills/wek486-mode/references/collaboration.md) 中的三包使用同一任务 ID 和初始版本。handoff.verification 写 result.verification.status，重复字段保持一致。路径用正斜杠。校验器检查格式、部分凭据模式、字段一致性与声明写集。它无法证明真实执行、验证所有敏感信息、约束实际文件权限或发现所有链接别名，发送前仍须人工核对。

## 维护入口

- [上游分析和完整依赖索引](docs/upstream-analysis.md) · [设计与阶段验收](docs/architecture.md)
- [主入口](skills/wek486-mode/SKILL.md) · [上下文](skills/wek486-mode/references/context.md) · [行为评估](evals/README.md) · [交接进度](docs/checkpoint.md)
- 增加技术栈时先找能复现的漏验案例。在 references 增加独立短文，登记触发条件、可执行验证和反例。调整路由后更新 verify.py 对应结构预期并复跑。
- MIT，保留 [版权原文](LICENSE) 和 [改造来源](NOTICE.md)。
