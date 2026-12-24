# Aidan's Build Kit

**Tell Claude an idea. Get a working website, app or tool. You never write code.**

[![Tests](https://github.com/aidanmascaro-ctrl/aidans-build-kit/actions/workflows/test.yml/badge.svg)](https://github.com/aidanmascaro-ctrl/aidans-build-kit/actions/workflows/test.yml)
![Mac, Windows and Linux](https://img.shields.io/badge/works_on-Mac_%7C_Windows_%7C_Linux-1240e0)
[![MIT licence](https://img.shields.io/badge/licence-MIT-1240e0)](LICENSE)

This is a free set of instructions and safety checks for Claude Code, the part of Claude that can
make files and run programs on your computer. It also works in [OpenAI Codex](#using-something-other-than-claude),
with a few differences. It shows you a clickable plan before it builds
anything, checks its own work, and stops for you only when it matters.

## Start

You need a [paid Claude plan](https://claude.com/pricing) and a Mac, Windows PC or Linux computer.

1. Get the [Claude desktop app](https://claude.com/download), sign in and open the **Code** tab.
2. Make a new, empty folder for your idea and pick it there.
3. Paste this:

   ```
   Set me up with https://github.com/aidanmascaro-ctrl/aidans-build-kit
   ```

Claude does the rest, and explains each step as it goes. The first time, it gets your computer
ready, which takes 10 to 15 minutes and usually one restart. After that, you open a new folder and
describe your idea.

## How it works

<p><picture>
  <source media="(max-width: 600px)" srcset="docs/pictures/flow-phone.png">
  <img src="docs/pictures/flow-wide.png" width="100%" alt="You act four times, shown in yellow. You say it: your idea, in your own words. Claude maps it: a plan you can click through. You sign it: change anything, then say yes. Claude builds it: tests it and fixes what breaks. You try it: say works, or what's off. You release it: it goes live only when you say.">
</picture></p>

1. **Say it.** Describe your idea, as roughly as you like. Claude reads any notes you point it to and
   asks a few questions. Then it makes a **map**: every screen, and what happens when something goes wrong.
2. **Sign it.** Click through the map. Changing your mind is cheap here, because nothing is built yet.
   Say "signed", and Claude builds it, tests it and fixes what breaks.
3. **Try it.** Use it for five minutes. Say "works", or say what's off. Claude also lists the small
   choices it made for you, so you can change any of them.
4. **Release it.** Nothing goes online until you say so. Then Claude puts it live and checks it works.

**Next time is shorter.** A new feature is added to the same map. For a small fix, you just ask.

## Why not just use Claude by itself?

You can. For a quick question or a one-line fix, you should. Claude can also do most of what's below, if
you know to ask. The kit makes it the normal way of working, so you don't have to know.

| Claude by itself | With the kit |
| --- | --- |
| Often starts building straight away | Shows you a clickable plan first, while changes are cheap |
| How much gets tested depends on what you ask for | Runs the tests, then a helper tries your website like a stranger would |
| Long chats get summarised, and details can go missing | Writes notes and carries on in a fresh chat |
| What stops a risky delete depends on your settings | Guards block it, or ask you first, when they recognise one |
| One chat, one thing at a time, unless you set up more | Several changes side by side, each in its own copy |

### It can use fewer tokens too

Tokens are what use up your Claude plan. Ponytail, in the starter pack, keeps Claude's work short:

<p><picture>
  <source media="(max-width: 600px)" srcset="docs/pictures/savings-phone.png">
  <img src="docs/pictures/savings-wide.png" width="100%" alt="45% fewer output tokens with Ponytail, compared with Claude Code by itself. 26% lower cost and 41% less time. This is Ponytail's own test on 39 coding tasks. It measures Ponytail, not this whole kit.">
</picture></p>

**The kit as a whole hasn't been measured.** Its planning, testing and reviews use tokens too, so a small job can cost more.

<details>
<summary><b>Where the numbers come from, and how else the kit saves</b></summary>

- **The test:** [Ponytail's published benchmark](https://github.com/DietrichGebert/ponytail/blob/main/benchmarks/results/2026-10-07-agentic.md),
  run by Ponytail's author on 7 October 2026. It gave 39 tasks to Claude Code with Opus 5.5, five times each, with and
  without Ponytail. Ponytail also wrote 53% fewer lines of code. On the 18 tasks with hidden checks, it passed 97%,
  against 96% without.
- **Smaller models for small jobs:** finding things, running checks and tidying up go to helpers on a cheaper Claude model.
- **Less clutter:** long test results stay out of your main chat.
- **Shorter chats:** Claude re-reads the chat at every step, so a fresh one costs less to carry on.

</details>

## What you can make

- **A website:** your services, prices, photos and a contact form.
- **A booking page or portfolio:** let people pick a time, or show off your work.
- **A small app or tool:** sort a folder of photos, or turn receipts into a spreadsheet.
- **A video or animation:** an explainer, captions or a short promo.
- **Research:** a report on a market or business idea, with a clear verdict.

Research, videos and tools with no screen don't need a clickable map. You sign a short written plan instead.

## Got a list of ideas?

Once your first version works, say **"be the hub"**. Then tell Claude everything on your mind. It
writes it all on a board and builds several things side by side.

<p><picture>
  <source media="(max-width: 600px)" srcset="docs/pictures/hub-phone.png">
  <img src="docs/pictures/hub-wide.png" width="100%" alt="Several changes at once. You: The text is tiny. Add a reviews page. And let people send photos of their rooms. Bigger text: done, checks passed. Reviews page: Claude is building it. Room photos: ready for you to try.">
</picture></p>

Each one uses some of your Claude plan. On a smaller plan, ask for two at a time.

**Two more phrases worth knowing:**
- **"continue my project"** picks up where you stopped.
- **"what does that mean?"** works any time.

## Using something other than Claude?

**OpenAI Codex:** you need a ChatGPT plan that includes Codex. Open Codex in a new, empty folder and paste the same line.
After setup, Codex asks you to approve the kit's safety guards: **they're off until you do**. Then type
`$new-project` and your idea.

| | Claude Code | OpenAI Codex | Other tools |
| --- | --- | --- | --- |
| The four steps | Yes | They start, but nobody has built a whole project this way yet | Not tested |
| Password and key guards | Yes | Yes, once you approve them | No |
| Delete guard | Refuses the worst, asks about the rest | Refuses both, because it can't ask | No |
| Long-chat guard | Moves you to a fresh chat in time | Only a reminder after the chat has been shortened | No |
| The four helpers | Yes | Yes, on your chosen model | No |
| Starter pack | All of it | Playwright and Agency Agents. Ponytail and its savings are for Claude Code only | Not tested |

**Cursor, Grok Build, Antigravity, Gemini CLI and others:** not tested. The instructions are plain text, so they may work,
but the safety guards won't run.

This page says "Claude" throughout. In Codex, read that as "Codex".

## Staying safe

- **You decide what goes out.** Claude is told never to put anything online, send it, buy it or
  delete it for good without your yes.
- **Risky work waits for you.** Small changes, like wording and colours, are saved once their checks
  pass. Anything that touches money, sign-ins, people's data or deleting waits until you've tried it.
- **Automatic guards** watch for passwords in the chat or in files, and for commands that would wipe
  your work. They catch the common mistakes, not every possible one, so keep a backup of anything
  you can't lose.
- **Your notes are only read, never changed.** What Claude learns from them stays in a file in your
  project that isn't uploaded to GitHub.
- **Your accounts stay yours.** Claude never signs up, signs in or pays for you.

## Good to know

- **The kit is free,** and so is everything in its starter pack. You pay only for your Claude plan,
  and for extras you choose, like a web address.
- **The four-step way of working is new** (December 2026). If something trips you up,
  [open an issue](https://github.com/aidanmascaro-ctrl/aidans-build-kit/issues) and say what happened.
- **What's tested:** the guards and installer, on Mac, Windows and Linux, every time the kit
  changes. The full first-time setup has been tried on a Mac, in Claude Code.
- **What's tested in Codex:** on a Mac, in a terminal, with Codex 0.180. OpenAI's model tried a real delete command and the
  guard stopped it. Reading a `.env` file and saving a key into a file were stopped too, using a stand-in for the model.
  A new project started properly. The ChatGPT desktop app, Windows and Linux haven't been tried with Codex itself.

<details>
<summary><b>Words you'll see</b></summary>

- **Claude Code:** Claude that can work with files on your computer, not just chat. It's the
  **Code** tab in the desktop app.
- **Session:** one conversation with Claude Code, inside one project folder.
- **Map:** the clickable plan you sign before anything is built.
- **Hub:** the session that keeps your list and starts a separate session for each change.
- **Skill:** a written playbook Claude follows for one kind of job.
- **Agent** or **helper:** a specialist role, like a designer or a tester.
- **Plugin:** an add-on that gives Claude extra skills or tools.
- **Connector:** lets Claude read an app you already use, like Notion or Google Drive.
- **Guard** (or hook): an automatic safety check that runs before Claude does certain things.
- **Git:** save points for your project, so you can go back to a version that worked.
- **Repo:** a project folder with its save points. This page is one.
- **GitHub:** a website that stores repos online.
- **Terminal:** a window where you type commands. You'll rarely need it.

</details>

<details>
<summary><b>What gets installed</b></summary>

Claude tells you what each piece is first. The kit lives in a hidden folder called `.claude` in your
home folder, and you can remove it all. In Codex it uses two: `.agents` and `.codex`.

**The kit**
- **Three skills:** `new-project` (idea to first version), `hub-workflow` (several changes at once)
  and `unslop` (screens that look designed, not AI-made).
- **Four helpers:** one finds things, one runs checks, one tidies up, and one tries your website
  like a stranger would. They run on smaller Claude models.
- **Four guards:** two for passwords and keys, one for risky deletes, and one that moves a long chat
  to a fresh one, with notes, before details get lost.

**Starter pack** (recommended, but you can skip it)
- **mattpocock-skills:** helps Claude interview you, test and fix.
- **ui-ux-pro-max:** a library of styles, colours and fonts.
- **playwright-cli:** lets Claude open your website and click through it.
- **ponytail:** keeps changes small, and has Claude say what it skipped. It's on in every chat: say
  "normal mode" to switch it off for one.
- **Agency Agents:** about 280 specialist roles. Each project uses only a few.

**Basic tools,** if you don't have them: git, Python, Node.js, Claude Code's terminal tool and, on a
Mac, Homebrew. You might click **Install** or type your computer's password into its own window.
Claude never sees it.

[EXTRAS.md](EXTRAS.md) lists more. Claude suggests only what fits your project.

</details>

<details>
<summary><b>Update, check or remove it</b></summary>

- **Update:** tell Claude "update my build kit".
- **Check it:** `python3 ~/.claude/build-kit/install.py --check`
- **Remove it:** tell Claude "remove the build kit", or run
  `python3 ~/.claude/build-kit/install.py --uninstall`. Your own settings and skills stay. Then
  delete the `~/.claude/build-kit` folder, and `~/.claude/agency-agents` if it's there.
- **In Codex:** the folder is `~/.agents/build-kit`, and each command ends with `--for codex`. For example:
  `python3 ~/.agents/build-kit/install.py --check --for codex`
- **Remove a plugin:** ask Claude, or run `claude plugin uninstall <name>@<marketplace>`.

On Windows, type `python` instead of `python3`. The basic tools stay, and you can remove them like
any other program.

</details>

<details>
<summary><b>What's in this repo</b></summary>

```
SETUP.md         what Claude or Codex does when you paste the link
install.py       installs, checks, updates and removes the kit
skills/          new-project, hub-workflow and unslop
agents/          the four helpers
hooks/           the four guards, and the piece that runs them in Codex
kits/            tools for each kind of project
EXTRAS.md        optional plugins, agents, connectors and tools
tests/           self-checks for the guards and the installer
docs/pictures/   the pictures on this page: edit pictures.html, then run render.sh
```

</details>

## Credits

The destructive-command guard is a fresh, smaller take on the idea behind gstack's `/careful`.
The `unslop` skill is by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and included unchanged; the MIT licence
below doesn't cover it. The specialist agents come from [Agency Agents](https://github.com/msitarzewski/agency-agents).
The starter-pack plugins and those in EXTRAS.md belong to their authors. Everything else in this kit
is [MIT licensed](LICENSE): use it, change it, share it.
