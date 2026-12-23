# The workflow map

One per project, made once, before any code, and used until release. A page the owner can click
through, made with invented content.

**It holds:**
1. **Every screen, clickable,** for each kind of user (a customer and the owner, say), on phone and
   laptop.
2. **The other states:** empty, loading, error, offline, not allowed, "someone got there first".
3. **The rule behind each screen,** next to it, in one plain sentence with exact numbers: "48 hours'
   notice".
4. **Numbered journeys:** `J1`, `J2`… Each is one person doing one thing, with how it ends: "J3: a
   customer books from their phone and sees the time". Include the ones that go wrong. Numbers are
   never reused or changed, because tests and briefs name them.
5. **Decisions still open,** all in one place at the end, each with a pick already made. This is the
   only time product questions are asked as a batch.
6. **Status:** each journey is not built, built or live.

**Size it to the project.** A one-page site needs one screen and two or three journeys. Anything
without screens (a script, a report) needs no map: SPEC.md is what the owner signs, with its
journeys written as "given this, you get that".

**Where it lives.** One self-contained file, `docs/workflow-map/index.html`, committed. Follow
DESIGN.md if there is one. Say on the page what is example content. Show it as a private page (an Artifact, in Claude Code) if this
session can make one, always at the same link; otherwise open the file in their browser.

**Signing.** The owner clicks through, answers the open decisions together and says "signed".
Record the link or path, the date and their words in AGENTS.md and on the board. No building before
that.

**Afterwards.** A changed rule: map first, then the test, then the code. A new feature: add its
screens and journeys with the next free numbers, and show the owner only what's new. Update the
status at each merge.
