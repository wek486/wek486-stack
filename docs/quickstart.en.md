# wek486-stack · Quick start

[中文](../README.md) · [Download v0.2.0](https://github.com/wek486/wek486-stack/releases/tag/v0.2.0) · [Skill entry](../skills/wek486-mode/SKILL.md)

`wek486-mode` is a software engineering skill for Codex and Claude Code. It selects a workflow for the task, asks for evidence before declaring success, and can save a checkpoint for another session. The bundled instructions are in Chinese. You can ask for answers in your preferred language.

## Paste this into your coding assistant

Open the project where you want the skill. For a personal installation across projects, replace “this project only” with “my user account across projects”.

```text
Install wek486-mode for this client in this project only.
Clone https://github.com/wek486/wek486-stack.git at tag v0.2.0 into a fresh temporary directory.
Check that HEAD is 0951d3d39e56969cde3a68d8c2f40549c35e711b. Copy the entire skills/wek486-mode directory.
For Codex use <project>/.agents/skills/wek486-mode or ~/.agents/skills/wek486-mode for a user install.
For Claude Code use <project>/.claude/skills/wek486-mode or ~/.claude/skills/wek486-mode for a user install.
Use only the requested scope and current client. Ask if the client or project root is unclear.
If the destination exists, compare it and report differences without overwriting anything.
Do not edit other settings, commit changes, or call external models.
Compare the installed files with the source. Report the path, version, invocation and whether client discovery was verified.
```

For a manual install, extract the [ZIP](https://github.com/wek486/wek486-stack/releases/download/v0.2.0/wek486-stack-0.2.0.zip) and copy the complete folder to one destination above. You should see `wek486-mode/SKILL.md` alongside `references/`, `protocols/`, `examples/` and `scripts/`. No Python or second client is required to read the skill.

## Try a read-only task

Start a fresh session in the project and look for `wek486-mode` in the skills or commands list.

**Codex**

```text
$wek486-mode Trace the startup path of this project. Cite the entry file and the source of the run command. Do not edit files. Answer in English.
```

**Claude Code**

```text
/wek486-mode Trace the startup path of this project. Cite the entry file and the source of the run command. Do not edit files. Answer in English.
```

Check the cited paths. If the skill is missing, check for a duplicated directory level and open the client at the correct project root. You can also point the assistant directly at the installed `SKILL.md`.

Ask for `pause-safely` before switching sessions and `session-pickup` when you return. Keep the worktree and the checkpoint together. Checkpoints record progress and evidence, not a copy of your code. Use `reflect` to request a review of recurring mistakes. There is no automatic background learning or synchronization.

## Optional checks and relay

Run these commands from the repository root in a Python 3.10+ virtual environment. The tests and receipt replay do not call model APIs.

```sh
python -m pip install -r skills/wek486-mode/requirements.txt
python -B -m unittest verify test_relay
python -B evals/relay_report.py
```

The optional [relay](../skills/wek486-mode/scripts/relay.py) runs a proposal and a review in separate CLI processes. With `--send`, both services receive the task JSON and the reviewer also receives the proposal and evidence. Check permissions and remove sensitive content first. Both clients must be authenticated and may incur usage charges. The relay does not apply edits. [Trial records](../docs/relay.md) cover one synthetic task per route on Windows.

To update, compare your copy and back up customizations outside the skill search path before replacing the folder. To uninstall, move only that folder out of the search path. Keep `.agent/` if it contains project checkpoints.

Based on [pstack](../NOTICE.md) by Lauren Tan. [MIT license](../LICENSE).
