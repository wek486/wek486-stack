# 0.2.0-rc.1 · 双端只读派发

在项目根目录按 README 装好 jsonschema。脚本只发送明确指定的完整任务包，第二端额外收到首轮答案与举例。使用已登录的本机 CLI 及对应账户额度。每次一条任务，只支持自包含分析与建议，不读任务列出的文件，不应用代码。主控自行验证。两个进程没有共同聊天记录，但后者看得到提案，属于复审，不能当作盲评。

## 实测

Windows，codex-cli 0.151.0，Claude Code 2.1.201。输入 [cart02](../evals/cart02.json) 的计价表达式会错误去重。逐次耗时含启动至响应解析，不含暂停间隔。每条路线一次。参考实现来自已跑回归的 [C 组](../evals/C/cart.py)。评分只接受已知表达式 sum(values)，可能漏掉等价实现。绝不执行模型返回的代码。

|顺序|首轮|复审|结论|
|---|---|---|---|
|Codex → Claude|6.758 秒，10102 输入，109 输出，命中参考|1.424 秒，auth_required|保留第一轮，等待登录|
|Claude → Codex|1.432 秒，auth_required|未调用|无可用首轮结果|
|Codex → Codex|7.159 秒，10100 输入，104 输出|6.590 秒，10158 输入，114 输出|两次均命中，复审 accept|

同端对照第一次用 --pause，再启动新进程续跑，第三次同命令显示已收两阶段，未新增调用。中间两次 PowerShell 参数展开错误被命令行拒绝，没有发送请求。合计输入 20258，输出 218，缓存输入 0。第二轮增加 6.590 秒，单例未发现首轮错误。保持简单任务单人执行，暂不扩展常驻调度、并行评审或额外模型选择层。该实验无法推断跨端成功率或一般性提速。缺失用量保留 null。每端原始计数口径独立。

## 登录后接续

在终端执行 claude auth login，再用 claude auth status 确认已登录。不粘贴凭据。以下 PowerShell 示例将合成样本的原始记录复制到新的本地运行目录，保留原件。首次复制只做一次，后续重复使用同一个 $run。所有参数均从项目根目录解释。

```powershell
$run = ".agent/relay-02"
if (Test-Path $run) { throw "Use existing state directly or choose another directory" }
New-Item -ItemType Directory -Force $run | Out-Null
Copy-Item -Recurse evals/relay/forward,evals/relay/reverse,evals/relay/control $run
$bridge = "skills/wek486-mode/scripts/relay.py"
python -B $bridge evals/cart02.json "$run/forward" codex claude --retry --send
python -B $bridge evals/cart02.json "$run/reverse" claude codex --retry --send
python -B evals/relay_report.py $run
```

正向只补 Claude 复审，反向从 Claude 提案开始。新任务另选空目录，不用 --retry。只在收件人和内容都获准后加 --send。需先审阅首轮时加 --pause，检查 state.json，去掉 --pause 再运行。默认每次 90 秒，--timeout 范围 1–600 秒。失败退出码 2，检查 attempts。进程被硬中断时先确认无活动写入者、检查本目录 running.lock 和 pending 状态，确认没有在途请求才移除失效锁并显式重试。请求已经送出却未收到回执时，重试可能重复计费。

## 边界和复核

- 限 12000 UTF-8 字节的规范化任务 JSON，空写集、无待依赖。不会自动读取任意文件或历史。手工排除个人信息、密钥、环境值、私有路径。任务、回包只做有限模式检测。state.json 含模型输出，只放在可信本地目录。摘要绑定任务与路线，防误用，不能抵御人为篡改。
- 新临时工作目录、标准输入传包。Codex 临时只读，关闭部分工具与记忆并尝试跳过宿主技能发现（实验选项）。Claude 关闭会话保存、内置工具和额外 MCP，只选项目设置。两者仍使用宿主进程环境与登录体系。隔离针对桥接器显式传递的内容，无法证明供应商内部无其他上下文，也没有进程级保密保证。
- result 和 handoff 由回包映射并做三包校验。返回 partial / not_run 是有意设计。collected 只说明已收合法数据。绑定输入改变须换目录。第一阶段失败不调用第二端。失败与未知状态不会自动重发。
- 用 python -B -m unittest verify test_relay 执行离线回归，再用 python -B evals/relay_report.py 校验归档。离线替身只覆盖解析、异常与隔离，不计作真实 Claude 请求。归档见 [report.json](../evals/relay/report.json)。
