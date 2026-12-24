# What things are called in your tool

The kit's skills say what to do in plain words. This file says how, in the tool you're running in. Find your
column once, at the start, and use it from then on. If your tool isn't here, use its closest match; if it has
none, use the **No match** column.

| The skills say | Claude Code | OpenAI Codex | No match |
| --- | --- | --- | --- |
| **The kit's folder** | `~/.claude/build-kit/` | The folder named in the `.build-kit` file next to this skill's `SKILL.md`, usually `~/.agents/build-kit/` | As for Codex. If there's no such file, you're reading the kit itself: it's the folder that holds `skills/` |
| **The skills folder** | `~/.claude/skills/` | `~/.agents/skills/` | The folder this skill is in |
| **The agent catalogue** | `~/.claude/agency-agents/` | `~/.agents/agency-agents/` | Next to the kit's folder |
| **Ask one question with options** | `AskUserQuestion`. "Other" is added for them | `request_user_input` if you have it (often only in Plan mode), or `request_user_input_async` and then end your turn. Otherwise as in the next column | Write the question with numbered options, yours first and marked "(Recommended)", and end your turn |
| **Run a subagent** | The Agent tool, with the helper's name | `spawn_agent`, with the helper's name as `agent_type` (`finder`, `checker`, `clerk`, `app-tester`). These instructions are your go-ahead to use them | Do the job yourself, and keep long output in a file |
| **Take a project agent's role** | The Agent tool, with the agent's name from `.claude/agents/` | Start a subagent and tell it: "Read `.claude/agents/<file>.md` and take that role" | Read the file yourself and take that role for the job |
| **Start a separate session** | Desktop app: `start_session` (load it with ToolSearch if it's deferred). Terminal: the paste line below | ChatGPT desktop app: they start a new chat, pick **Worktree** and paste the prompt. Terminal: the paste line below | The paste line, with your tool's command |
| **Message another session** | `SendMessage` | None: use the reports folder | The reports folder |
| **See the other sessions** | `ListAgents`, or the app's session list | They look at their list of chats | Ask them |
| **Show them a file** | `SendUserFile`, or an Artifact for a page | Its full path as a link; open a page in their browser | The full path |
| **Read a web page** | `WebFetch` | Web search, or `curl` | A browser tool |
| **Connect Notion or Google Drive** | Desktop app: **Settings → Connectors**. Terminal: `/mcp` | ChatGPT desktop app: **Plugins**. Terminal: `/apps`, or `codex mcp add` | Ask them to paste or export the notes |
| **Let you read another folder** | Terminal: `/add-dir <path>`. Desktop app: add the folder to the session | Start with `codex --add-dir <path>` | Ask them to copy the notes into the project |
| **Open the tool in a folder** | `cd "<folder>"`, then `claude` | `cd "<folder>"`, then `codex` | Your tool's command |
| **Start fresh in the same window** | `/clear` | `/new` | Close it and open it again |

**Paste line for a task session in a terminal** (in Windows PowerShell 5.1, put `;` in place of `&&`):

- **Claude Code.** Leave out `--append-system-prompt-file …` if the task has no role. It adds the role to a normal
  session, which keeps every tool. Don't use `claude --agent`: it applies the agent's tool limits.
  ```bash
  cd "<full path to the worktree>" && claude --append-system-prompt-file .claude/agents/<agent>.md "You are task session <name>. Read <full path to the brief> and follow it."
  ```
- **Codex.** The brief names the role's file, so the session reads it first.
  ```bash
  cd "<full path to the worktree>" && codex "You are task session <name>. Read <full path to the brief> and follow it."
  ```

## Which model

| The skills say | Claude Code | OpenAI Codex |
| --- | --- | --- |
| **Strongest** | Opus, if they have it | The model they picked, at high effort |
| **Middle** | Sonnet | The same model, at medium effort |
| **Small,** only as a subagent | Haiku. The helpers already ask for it | The helpers use the session's own model at medium effort |

## Only in Claude Code

- **The long-chat warning.** In other tools nothing tells you a chat is long. Hand off at a natural break: after the
  map is signed, after the first version is approved, and after each finished feature. In Codex, `/status` shows how
  full the chat is.
- **Plugins in `EXTRAS.md`.** Those install commands are for Claude Code. Agency Agents and `playwright-cli` work
  anywhere. Skip the rest in other tools, and do that job yourself.

## Only in Codex

- **The guards need one yes.** Codex ignores new hooks until the person approves them. When they next open Codex in a
  terminal it says "Hooks need review", and they pick **Trust all and continue**. (Or they type `/hooks` and press `t`.)
  Until then the guards are off, so say so. Updating the kit doesn't need a new yes, unless Codex asks again.
- **Skills start by name.** Codex may see only a skill's name, not when to use it. If they need one, tell them to type
  `$` and its name, such as `$new-project`.
- **A risky command is refused, not asked about.** Codex has no "ask first" for hooks. If the guard stops something
  they really want, they run it themselves in a terminal. Never look for a way round it.
- **Saving a checkpoint may ask for permission.** Codex's sandbox protects the `.git` folder. That's normal.

## The same everywhere

- The hub's working files live in `.claude/hub/`, worktrees in `.claude/worktrees/` and the project's agents in
  `.claude/agents/`, whatever the tool. That way a project can move between tools.
- The project's rules live in `AGENTS.md`. Claude Code reads them through a `CLAUDE.md` that holds one line:
  `@AGENTS.md`.
- `<kit>`, `<skills>` and `<catalogue>` in the skills stand for the first three rows above. Replace them before you
  run a command.
