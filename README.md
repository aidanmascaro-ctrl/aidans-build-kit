# Claude Build Kit

**Tell Claude an idea. Get a working website, app or tool. You never write code.**

[![Tests](https://github.com/aidanmascaro-ctrl/claude-build-kit/actions/workflows/test.yml/badge.svg)](https://github.com/aidanmascaro-ctrl/claude-build-kit/actions/workflows/test.yml)
![Mac, Windows and Linux](https://img.shields.io/badge/works_on-Mac_%7C_Windows_%7C_Linux-1240e0)
[![MIT licence](https://img.shields.io/badge/licence-MIT-1240e0)](LICENSE)

This is a free set of instructions and safety checks for Claude Code, the part of Claude that can
make files and run programs on your computer. It shows you a clickable plan before it builds
anything, checks its own work, and stops for you only when it matters.

<p align="center"><img src="docs/pictures/flow.png" width="480" alt="You act four times. 1: you say it, your idea in your own words, and Claude maps it as a page you can click through. 2: you sign it, changing anything first, and Claude builds it, tests it and fixes what breaks. 3: you try it, five minutes with the real thing, and Claude fixes whatever you said was off. 4: you release it, only when you say so, and Claude puts it live, then checks that it works."></p>

## Start

You need a [paid Claude plan](https://claude.com/pricing) and a Mac, Windows PC or Linux computer.

1. Get the [Claude desktop app](https://claude.com/download), sign in and open the **Code** tab.
2. Make a new, empty folder for your idea and pick it there.
3. Paste this:

   ```
   Set me up with https://github.com/aidanmascaro-ctrl/claude-build-kit
   ```

Claude does the rest, and explains each step as it goes. The first time, it gets your computer
ready, which takes 10 to 15 minutes and usually one restart. After that, you open a new folder and
describe your idea.

## How it works

Here's a made-up example: a house painter who needs a website for their business.

### 1. You say it

Describe your idea, as roughly as you like. Claude reads any notes you point it to, then asks a few
questions, one at a time.

<p align="center"><img src="docs/pictures/say.png" width="480" alt="You: I'm a house painter. I need a website that shows my work and lets people ask for a quote. Claude asks: What should people see first? Photos of my work (recommended), reviews, or who I am."></p>

**Then Claude maps it:** every screen, what happens when something goes wrong, and the rule behind
each one.

### 2. You sign the map

Click through it like the real thing. Changing your mind is cheap here, because nothing is built
yet. When it looks right, say "signed".

<p align="center"><img src="docs/pictures/sign.png" width="480" alt="Two phone screens from the map. Ask for a quote: name, rooms and a Send button; rule: every request goes to your email. Nearly there: add a phone number so I can call you back; rule: no number, no request sent. Below, for you to decide: show prices, no, quotes only, my pick; area you cover, 20 miles, my pick. You: Make it 30 miles. Signed."></p>

**Then Claude builds it** and tests everything on the map. For a website, a helper that has never
seen the code also tries to use it, and makes mistakes on purpose. Claude fixes what it finds.

### 3. You try it

Use it for five minutes. Say "works", or say what's off. Claude lists the small choices it made for
you, so you can change any of them.

<p align="center"><img src="docs/pictures/try.png" width="480" alt="Ready to try: your website. Try this: ask for a quote, on your phone. My checks: 8 of 8 pass. I chose: newest jobs show first. You: Works! Make the photos bigger."></p>

### 4. You release it

Nothing goes online until you say so. Then Claude puts it live and checks that it works.

<p align="center"><img src="docs/pictures/release.png" width="480" alt="You: Release it. Claude: Your website is live. Every page loads: checked. Test request: reached your email. Map: updated to match."></p>

**Next time is shorter.** A new feature is added to the same map. A small fix skips the map: you
ask, and Claude fixes it, checks it and tells you.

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

<p align="center"><img src="docs/pictures/hub.png" width="480" alt="You: The text is tiny. Add a reviews page. And let people send photos of their rooms. Claude: Got 3. Here's the board. Bigger text: done, checks passed. Reviews page: building. Room photos: ready for you to try."></p>

Each one uses some of your Claude plan. On a smaller plan, ask for two at a time.

**Two more phrases worth knowing:**
- **"continue my project"** picks up where you stopped.
- **"what does that mean?"** works any time.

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
  [open an issue](https://github.com/aidanmascaro-ctrl/claude-build-kit/issues) and say what happened.
- **What's tested:** the guards and installer, on Mac, Windows and Linux, every time the kit
  changes. The full first-time setup has been tried on a Mac.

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
home folder, and you can remove it all.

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
- **Remove a plugin:** ask Claude, or run `claude plugin uninstall <name>@<marketplace>`.

On Windows, type `python` instead of `python3`. The basic tools stay, and you can remove them like
any other program.

</details>

<details>
<summary><b>What's in this repo</b></summary>

```
SETUP.md         what Claude does when you paste the link
install.py       installs, checks, updates and removes the kit
skills/          new-project, hub-workflow and unslop
agents/          the four helpers
hooks/           the four guards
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
