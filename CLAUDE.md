# CLAUDE.md: STC India Annual Summit 2026 - AI Workshop

This repo holds a hands-on workshop for technical communicators: skills, agents, hooks, plugins, and MCP, taught in VS Code with GitHub Copilot Free and a free Atlassian site. One use case runs through it: updating Brightside Co.'s "How to request time off" page.

This file is on `adstalwar04/stc2026`, branch `main`. Read it before changing anything.

## Where things live

Everything a participant or a facilitator needs is in **this one repo**, on `main`. The only other place anything lives is the `gh-pages` branch, which carries the promo page.

| Repo / branch | Visibility | What it holds | Audience | Purpose |
|---|---|---|---|---|
| `adstalwar04/stc2026`, branch `main` | Public | `1_prerequisites/`, `2_participants/`, `3_facilitator/`, `stc_ai_workshop_marketplace/`, `.claude-plugin/`, `deck/`, `workshop_deck.html`, `WORKSHOP_GUIDE.md`, `README.md`, `CLAUDE.md`, `.gitignore` | Everyone | The whole workshop: setup guides, session materials, run sheets, the sample plugin marketplace, and the public deck. Entry point and this file. |
| `adstalwar04/stc2026`, branch `gh-pages` | Public | `0_promo/`, root `index.html` | Public marketing | The single-slide promo page, served by GitHub Pages. |

**Live promo page:** https://adstalwar04.github.io/stc2026/ (GitHub Pages, served from the root of `gh-pages`).

Notes:

- `gh-pages` is an **orphan branch**: it shares no history with `main`. Do not merge it into `main`.
- `gh-pages` carries no copy of `main`'s folders. Work on the promo page there and nowhere else.
- The workshop was split across three repos until 4 Dec 2026, when `2_participants/` and `3_facilitator/` were consolidated onto this `main`. **This repo is now the only source**, and one link to it is all a participant or a facilitator needs. Earlier docs that told people to download a second repo and sit the folders side by side have been updated: do not reintroduce that instruction, and do not send anyone to another repo for workshop files. If the old side repos still exist on GitHub, treat them as stale copies, not as somewhere to push.
- `1_prerequisites/`, `2_participants/` and `3_facilitator/` are sibling folders in one checkout, which is what the guides and scripts assume. `3_facilitator/seed_atlassian.py` reads `1_prerequisites/atlassian_seed/`, and `check_setup.py` and `apply_module.py` resolve paths from the workshop root.
- GitHub Pages is on and serves `gh-pages`. A push to that branch republishes the page in about a minute.
- **The reveal is public.** `3_facilitator/trust_challenge_evidence.md` and `reveal_comment.md` are on this public `main`, and the facilitator material was meant to be private but never was. The decision of 4 Dec 2026 was to **accept it and adapt the workshop**, not to lock it down. Rule 6 says what that changes. Reversing it later would mean purging `3_facilitator/` from this repo's history, not just deleting the files.

## What each folder contains

### Repo root and `1_prerequisites/` (branch `main`)

- `README.md`: the single entry point, merged on 4 Dec 2026 from the former `README_main.md`, `README_participants.md` and `README_facilitator.md`. It carries the title, the workshop page and deck links, a folder map, the prerequisite order, the on-the-day pointers, the marketplace install lines, and the privacy rules. It names `3_facilitator/` and `WORKSHOP_GUIDE.md` as facilitator material with a spoiler warning and links neither to them nor to the reveal files. It is the one link to give a participant.
- `1_prerequisites/README.md`: the order of the three guides (about 90 minutes in total).
- `1_prerequisites/SETUP_GUIDE.md`: install VS Code and Python 3, sign in to Copilot Free, trust the workspace, check settings, troubleshoot.
- `1_prerequisites/ATLASSIAN_SETUP.md`: free Atlassian site, Jira project `BRT`, Confluence space `BRT`, connect the Atlassian MCP server.
- `1_prerequisites/PREREQUISITE_CREATE_CONFLUENCE_AND_JIRA.md`: two paste-in prompts that make the AI create 3 Confluence pages and 4 Jira tickets, plus a manual route.
- `1_prerequisites/AT_THE_VENUE.md`: venue constraints (no participant Wi-Fi, own mobile hotspots, shared charging points, presenter link up to 7 Mbps), the laptop, phone, and pen-and-paper ways to take part, and the at-home download checklist. Points to `2_participants/PAPER_AND_MOBILE_WORKSHEET.md`.
- `1_prerequisites/check_setup.py`: tests the participant's computer. Run from the workshop root.
- `1_prerequisites/atlassian_seed/content/`: Markdown for the 3 pages and the Jira tickets.
- `1_prerequisites/atlassian_seed/confluence_pages/`, `jira/issues.json`: the same content as Confluence storage HTML and JSON. Used by the facilitator's seed script.
- `1_prerequisites/atlassian_seed/screenshots/`: 4 mock portal screenshots. `_screenshot_src/` holds the HTML they were rendered from.
- `.claude-plugin/marketplace.json`: the catalog for the sample marketplace, named `stc-ai-workshop`. **It has to sit at the repo root**: that is the only path `/plugin marketplace add adstalwar04/stc2026` reads. Each entry's `source` is a `./` path down into `stc_ai_workshop_marketplace/plugins/`, resolved from the repo root.
- `workshop_deck.html`: the **public** deck, 40 slides: the repo map, how to use the files, an MCP quick reference, the six modules as self-study, and the marketplace install. One self-contained file, built, never edited by hand.
- `deck/`: its source (`slides.py`, `deck_template.html`, `build_deck.py`) plus `README.md` with the rebuild steps. The mascots and logo come from `gh-pages` at build time; `deck/_build_assets/` is gitignored. It is a **separate deck** from `3_facilitator/workshop_deck.html`, which keeps the reveal, the facilitator notes and the session clock. The two share an ancestor but are not kept in sync, and must not be merged.
- `stc_ai_workshop_marketplace/`: the worked example for the Plugins block — two installable plugins (`doc-skills` and `docs-lsp`), a remote-MCP example, a standalone link-checker script, and a deliberately flawed sample doc. Its `README.md` teaches the marketplace / plugin / component hierarchy. Claude-format, so it is a Claude Code artefact rather than a VS Code one; the VS Code plugin participants build is at `2_participants/plugin/brightside-docs-kit/`.

### Branch `gh-pages`

- `index.html`: redirect to the promo page.
- `0_promo/workshop_promo.html`: **the built page. One self-contained file**: mascots and logo are embedded, so it needs no internet.
- `0_promo/README.md`: what viewers can do and how to rebuild.
- `0_promo/_build/promo_template.html`: **the source to edit**. Never edit `workshop_promo.html` by hand.
- `0_promo/_build/build_promo.py`: embeds the images into the template and writes `workshop_promo.html`. Needs Python 3 and Pillow.
- `0_promo/_build/mascots/`, `stc_india_logo.svg`: the source images (the mascots are 8 PNGs, about 8 MB).

### `2_participants/` (branch `main`)

- `2_participants/PARTICIPANT_HANDOUT.md`: the two-hour run sheet for participants. Generated from the facilitator run sheet with the facilitator notes removed.
- `2_participants/brightside_workspace/`: the starter project (source material and the stale page).
- `2_participants/apply_module.py`: copies one module's finished files into a workspace. Modules 1, 2, 3, 4, 4a, 5.
- `2_participants/solution/`: every finished file (instructions, skill, agents, hooks, MCP server, final page). It is a complete, working workspace.
- `2_participants/plugin/brightside-docs-kit/`: the same pieces packaged as a Claude-format plugin that VS Code reads.
- `2_participants/CONCEPT_CHEATSHEET.md`: the same ideas in other AI tools.
- `2_participants/PAPER_AND_MOBILE_WORKSHEET.md`: one exercise per block for participants on a phone or with pen and paper. It references the source files rather than copying their facts, and never contains the reveal.

### Facilitator material (branch `main`)

- `3_facilitator/WORKSHOP_2HR.md`: the 2-hour run sheet with facilitator notes.
- `WORKSHOP_GUIDE.md`: the 3.5-hour full edition, with the concept detail and a 3-hour cut. It sits at the **repo root**, not in `3_facilitator/`, so paths to it from the facilitator folder are `../WORKSHOP_GUIDE.md`.
- `3_facilitator/SESSION_LISTING.md`: website text (synopsis, audience level, objectives, prerequisites).
- `3_facilitator/trust_challenge_evidence.md` and `reveal_comment.md`: the late-label twist. Anyone can read them; rule 6 says how to run the exercise anyway.
- `3_facilitator/seed_atlassian.py`: optional script that builds the Atlassian content through the API. It reads `1_prerequisites/atlassian_seed/`, resolved from the repo root.

## Rules for changing things

1. **Keep the facts in sync.** The same facts appear in `source_material/` (workspace and solution copies), the Markdown pages in `atlassian_seed/content/`, the Confluence HTML, the screenshots, and the final page. Change all of them together.
2. **Keep the numbers in sync.** The 2-hour agenda totals 120 minutes and the full agenda 210. Request budgets (17 and 29 per pair, plus about 2 for the prerequisite) appear in `WORKSHOP_2HR.md`, `PARTICIPANT_HANDOUT.md`, and `3_facilitator/README.md`. `SESSION_LISTING.md` and the promo page state about 90 minutes of prerequisites.
3. **`PARTICIPANT_HANDOUT.md` mirrors `WORKSHOP_2HR.md`.** Edit the run sheet first, then regenerate or edit the handout to match, removing the facilitator voice.
4. **The skill, agents, and hooks exist twice**: in `solution/.github/` and in `plugin/brightside-docs-kit/`. Keep them equal. The plugin's reviewer agent has no handoff on purpose.
5. **Paths matter.** Docs refer to `1_prerequisites/`, `2_participants/`, and `3_facilitator/` by those names and to commands like `python3 ../apply_module.py 1`. Do not rename folders without updating every doc and script (`check_setup.py` and `seed_atlassian.py` locate files relative to the workshop root). Renaming `stc_ai_workshop_marketplace/` also breaks both `source` paths in `.claude-plugin/marketplace.json`, and moving that file out of the repo root breaks the marketplace for everyone who added it as `adstalwar04/stc2026`.
6. **The reveal is public: manage the timing, not the secret.** `trust_challenge_evidence.md` and `reveal_comment.md` sit in this public repo and are readable by anyone (decision of 4 Dec 2026). The exercise never depended on surprise. It depends on the reviewer reporting **Supported** from evidence that is stale, and that happens whether or not a pair read ahead. So: keep introducing the Jira comment at the scheduled moment, keep the labels off the slide until then, and keep the reveal out of `PARTICIPANT_HANDOUT.md`, `PAPER_AND_MOBILE_WORKSHEET.md` and the public deck. That is pacing, not concealment. If someone asks, say plainly that it is in the repo, and point them at `3_facilitator/`. Do not write anything that claims the material is hidden, private or sealed.
7. **Do not commit** `.DS_Store`, `__pycache__`, or tokens. No real company data anywhere: the workshop is fictional.
8. **Use the GitHub noreply address for commits** (set repo-local `user.name` and `user.email`). Do not use a work email.

## Venue constraints (STC India Annual Summit 2026)

- No Wi-Fi for participants: they use their own mobile hotspots. The facilitator gets a connection of up to 7 Mbps for the demo screen.
- Common (shared) charging points, rectangular tables. Participants may bring a laptop, a phone, or only a notebook and pen.
- So: every download and sign-in is a prerequisite, never an in-room step. Any new exercise needs a phone and a paper path in `PAPER_AND_MOBILE_WORKSHEET.md`.

## Known unknowns (verify before each run)

- Whether the Atlassian Rovo MCP server works on the Atlassian **Free** plan, and which URL is current (`https://mcp.atlassian.com/v2/mcp`; older `.../v1/mcp/authv2` also appears in Atlassian docs).
- Copilot Free limits (about 50 chat requests a month) and which models are available.
- VS Code preview features: hooks (`.github/hooks/*.json`), agent plugins (`chat.pluginLocations`), and the exact tool names for the reviewer agent's `tools:` list.
- The two paste-in Atlassian prompts were written but not run against a live site. `seed_atlassian.py` was tested only against a local mock of the Atlassian APIs.

## What was tested

- `check_setup.py`, `apply_module.py` (all modules), the hook scripts, and the local MCP server pass on macOS with Python 3.9.
- The promo page was checked in headless Chrome at four desktop sizes and a phone width.
- Not tested: anything that needs a signed-in Copilot session or a live Atlassian site.

## Promo page: how to change it

1. Check out `gh-pages`.
2. Edit `0_promo/_build/promo_template.html`.
3. Run `python3 0_promo/_build/build_promo.py`.
4. Commit the template and the rebuilt `workshop_promo.html` together, and push. GitHub Pages republishes automatically.

The page has a white header band (STC India logo, summit name, date, venue, and a **Reserve a seat** button linking to `https://stcindia.org/events/2026/annual-summit/register`) and a white footer band (Hands-on Workshop by Amandeep Singh Talwar, with a LinkedIn link). Event: STC India Annual Summit 2026, 4 and 5 December 2026, The Chancery Pavilion, Bengaluru.
