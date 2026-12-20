# wek486-stack

**给 Codex 和 Claude Code 的软件工程 Skill。** 用一个入口，让 AI 按任务选择调查、实现、验证和交接步骤。小改动直接检查结果，复杂任务可以保存进度，换会话后从检查点继续。

[English quick start](docs/quickstart.en.md) · [下载 v0.2.0](https://github.com/wek486/wek486-stack/releases/tag/v0.2.0) · [查看技能入口](skills/wek486-mode/SKILL.md) · [双端实测](docs/relay.md) · [MIT](LICENSE)

项目名是 `wek486-stack`，**安装和调用的技能名是 `wek486-mode`**。只使用一个客户端就能完成日常开发，无需同时安装两个 CLI。

## 让你的 AI 帮你安装

如果你的 AI 能读取 GitHub，直接发送这一句。

> 请读取 https://github.com/wek486/wek486-stack 的 README，按「让你的 AI 帮你安装」中的安装指令，只为当前客户端和当前项目安装 v0.2.0，并验证文件与加载状态。

也可以在目标项目里打开 Codex 或 Claude Code，复制下面的完整指令。需要客户端能访问 GitHub 并写入本地目录。想在所有项目中使用，把第一句的“当前项目”换成“当前用户全局”。

```text
请为当前客户端的当前项目安装 wek486-mode v0.2.0。
从 https://github.com/wek486/wek486-stack.git 的 v0.2.0 标签获取源码，使用独立临时目录。
确认检出提交为 0951d3d39e56969cde3a68d8c2f40549c35e711b。只复制 skills/wek486-mode 整个目录。
Codex 项目路径为 <项目根>/.agents/skills/wek486-mode，全局路径为 ~/.agents/skills/wek486-mode。
Claude Code 项目路径为 <项目根>/.claude/skills/wek486-mode，全局路径为 ~/.claude/skills/wek486-mode。
仅安装选定的客户端和范围。若无法确认客户端或项目根，先问我。
目标已存在时比较差异，相同就跳过，不同则列出差异，不覆盖。不要修改其他配置、提交代码或调用外部模型。
核对文件与源目录一致，确认 SKILL.md、references、protocols、examples 和 scripts 都在。
报告安装路径、版本和可直接复制的调用示例。若仅验证了文件，请明确说明客户端加载仍待确认。
```

无需给 AI 提供密码、Token 或 API Key。无法联网时，可手动下载 [完整 ZIP](https://github.com/wek486/wek486-stack/releases/download/v0.2.0/wek486-stack-0.2.0.zip)，解压后把上面第二、三句换成“从我指定的解压目录复制 `skills/wek486-mode` 整个文件夹”。

## 第一次使用

在目标项目里打开**新会话**，按客户端选择一条。这个例子只读代码，能帮你判断技能是否按预期工作。

**Codex**

```text
$wek486-mode 只读调查这个项目如何启动。请指出实际入口文件、启动命令的出处和一个尚未验证的假设。不要改文件。
```

**Claude Code**

```text
/wek486-mode 只读调查这个项目如何启动。请指出实际入口文件、启动命令的出处和一个尚未验证的假设。不要改文件。
```

先在技能或命令列表中查找 `wek486-mode`。回答中应能找到当前项目里的文件位置，可以逐项核对。只收到一句“已加载”不足以证明技能生效。

| 想做什么 | 接在调用名后面的请求 |
|---|---|
| 修复缺陷 | 购物车里两件同价商品只算了一件。先用最小测试复现，修好后重跑，并检查空购物车。 |
| 理解旧代码 | 用 how 追踪取消订单从按钮到数据库的调用链。再用 why 查找当初这样设计的证据，标明推测。 |
| 审查代码 | 用 interrogate 检查当前 Git 差异。只报告有触发条件和代码位置的问题，不改代码。 |
| 暂停任务 | 执行 pause-safely，把目标、约束、改动、验证结果和下一步保存到 .agent/checkpoints/，不要提交。 |
| 新会话接手 | 执行 session-pickup，先核对检查点、Git 差异和最新需求，再继续第一个未验收步骤。 |
| 总结经验 | 执行 reflect，找出重复失误，区分项目经验和通用规则，只提交改进建议。 |

`how`、`reflect` 等是入口内部的工作流名称。v0.2.0 没有后台自动存档、自动学习或全局技能同步服务。检查点记录进度，未提交的源码仍需单独保留。

## 手动安装

从 [Release](https://github.com/wek486/wek486-stack/releases/tag/v0.2.0) 下载并解压，或运行以下命令。后续命令均从包含 `README.md` 和 `skills/` 的仓库根目录开始。

```sh
git clone --depth 1 --branch v0.2.0 https://github.com/wek486/wek486-stack.git
cd wek486-stack
```

### 选择一个安装位置

将 `skills/wek486-mode/` **整个文件夹**复制到下表给出的最终位置。`~` 表示当前用户主目录。只复制 Markdown 入口会导致工作流和参考文件缺失。

| 客户端 | 当前项目，适合先试用 | 当前用户，适合多个项目 | 调用名 |
|---|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `<项目根>/.agents/skills/wek486-mode/` | `~/.agents/skills/wek486-mode/` | `$wek486-mode` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `<项目根>/.claude/skills/wek486-mode/` | `~/.claude/skills/wek486-mode/` | `/wek486-mode` |

**Codex 项目安装**可用内置脚本。将路径换成已有的目标项目。脚本拒绝覆盖已有目录，只支持这一种安装范围。

```powershell
python install.py "D:\code\my-project"
```

**全局安装**可用以下命令。示例选用 Codex，Claude Code 用户把 `.agents` 换成 `.claude`。如需两端都用，分别执行一次。

Windows PowerShell

```powershell
$dest = Join-Path $HOME ".agents/skills/wek486-mode"
if (Test-Path -LiteralPath $dest) { throw "Already installed. Compare before updating." }
New-Item -ItemType Directory -Force -Path (Split-Path $dest) | Out-Null
Copy-Item -Recurse -LiteralPath ./skills/wek486-mode -Destination $dest -ErrorAction Stop
Get-Item -LiteralPath (Join-Path $dest "SKILL.md")
```

macOS / Linux

```sh
dest="$HOME/.agents/skills/wek486-mode"
if [ -e "$dest" ] || [ -L "$dest" ]; then
  echo "Already installed. Compare before updating."
else
  mkdir -p "$(dirname "$dest")" && cp -R skills/wek486-mode "$dest" && ls "$dest/SKILL.md"
fi
```

### 没有出现技能？想更新或卸载？

- **找不到入口**。确认最终路径为 `…/skills/wek486-mode/SKILL.md`，没有多套一层目录。项目级安装要在目标项目打开新会话。仍未发现时，直接要求 AI 读取该文件并按需打开相对路径下的资料。
- **更新**。安装得到的是副本，拉取仓库不会更新已安装的技能。先比较版本与本地定制，把旧目录备份到技能搜索路径之外，再复制新版。两端独立更新。
- **卸载**。只移走对应安装位置的 `wek486-mode` 文件夹并重开会话。保留项目里的 `.agent/`，其中可能有交接记录。注意它与 Codex 的 `.agents/` 安装目录不同。

## 进阶功能

### 按需读取知识

[技能入口](skills/wek486-mode/SKILL.md) 根据任务选择 [16 个工作流](https://github.com/wek486/wek486-stack/tree/main/skills/wek486-mode/references/flows)、[工程原则](skills/wek486-mode/references/principles.md) 和相关领域资料。比如调查重复扣款时，AI 可以读[缺陷修复](skills/wek486-mode/references/flows/bug-fix.md)与[后端检查项](skills/wek486-mode/references/backend.md)，再定位项目中的事务边界。其他领域包括[游戏](skills/wek486-mode/references/game.md)、[桌面与移动应用](skills/wek486-mode/references/app.md)、[Web](skills/wek486-mode/references/web.md)，另有 [TypeScript 类型检查](skills/wek486-mode/references/typescript.md)。

### 可选的跨客户端复审

`relay.py` 让一个 CLI 提出方案，另一个 CLI 读取提案与证据并复审。支持中断恢复。复审者能看到首轮提案，因此不属于盲评。脚本不会把建议自动应用到项目中。

**只有明确执行 `--send` 才会派发。** 两个 CLI 需要分别登录，调用会使用账户额度。完整任务 JSON 会传给所选服务，复审端还会收到首轮方案与证据。发送前请检查授权范围、凭据和隐私。先用[合成样本](evals/cart02.json)试跑，具体命令见[双端试验与恢复步骤](docs/relay.md)。

### 离线验证

直接读取 Skill 不需要 Python。使用安装脚本、协议检查或测试时，建议 Python 3.10+。以下命令在仓库根目录的虚拟环境中执行。安装依赖后，测试和报告回放均无需登录或调用模型。

```sh
python -m pip install -r skills/wek486-mode/requirements.txt
python -B -m unittest verify test_relay
python -B evals/relay_report.py
```

v0.2.0 在 Windows 上通过 13 项测试，实测 Codex CLI 与 Claude Code 双向只读交接。每条路线只测了一个合成任务，不能据此判断一般性的效率或成本收益。其他客户端和系统见[兼容性记录](docs/compatibility.md)。

## 进一步阅读

- [项目结构与验收条件](docs/architecture.md) · [上下文管理](skills/wek486-mode/references/context.md) · [交接协议](skills/wek486-mode/references/collaboration.md)
- [行为评估方法](evals/README.md) · [实测结果](evals/relay/report.json) · [反馈问题](https://github.com/wek486/wek486-stack/issues)
- 本项目改编自 Lauren Tan 的 [pstack](https://github.com/poteto/plugins/tree/74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12/pstack)，采用 [MIT 许可证](LICENSE)。详见[改造来源](NOTICE.md)与[上游分析](docs/upstream-analysis.md)。
