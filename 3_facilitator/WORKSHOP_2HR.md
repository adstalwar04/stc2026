# Two-hour express edition: facilitator run sheet

Participants follow `2_participants/PARTICIPANT_HANDOUT.md`, a shorter version of this sheet without the facilitator notes.

**Length:** 120 minutes, no break (stand up for 2 minutes after Module 3).
**Same use case and tool** as `../WORKSHOP_GUIDE.md`: the Brightside time-off page, VS Code, Copilot Free.
**Devices:** participants may bring a laptop, a phone, or pen and paper. Phone and paper participants navigate for a laptop pair and use `2_participants/PAPER_AND_MOBILE_WORKSHEET.md`.
**What changes:** participants **apply, read, and adapt** finished files instead of writing each one from scratch. One command copies a module's files into the workspace. Every module still ends with a visible test.

Concept detail, discussion questions, and troubleshooting live in `../WORKSHOP_GUIDE.md`. This sheet is the run sheet.

## The line to repeat

*Instructions and skills suggest. Agents constrain. MCP enables. Hooks enforce. Plugins ship.*

## Agenda

| Min | Start | Block | Participants leave with |
|---|---|---|---|
| 8 | 0:00 | Opening and baseline | A "before" page |
| 10 | 0:08 | 1. Instructions | Editorial rules the AI always follows |
| 18 | 0:18 | 2. Skills | A claim-checking skill, triggered two ways |
| 18 | 0:36 | 3. Agents | A read-only reviewer and a writer |
| 16 | 0:54 | 4. MCP | Atlassian connected, plus five local tools |
| 20 | 1:10 | 5. Hooks | A guard and a lint gate |
| 8 | 1:30 | 6. Plugins (demo) | One package of everything |
| 14 | 1:38 | Trust challenge | A repaired page, enforced by a hook |
| 5 | 1:52 | Wrap-up | A one-week action |
| 3 | 1:57 | Buffer | |

## Request budget per pair (estimate: Copilot Free now uses a monthly allowance of AI credits, so measure it in rehearsal)

Opening 1, Module 1: 1, Module 2: 3, Module 3: 3, Module 4: 3, Module 5: 3, Trust challenge: 3. **Total: 17.**

## Before the session (24 hours ahead)

1. Participants finish `1_prerequisites/SETUP_GUIDE.md` and a passing `python3 1_prerequisites/check_setup.py`.
   Pairs also finish `1_prerequisites/ATLASSIAN_SETUP.md` and `1_prerequisites/PREREQUISITE_CREATE_CONFLUENCE_AND_JIRA.md` (a free site, with the pages and tickets they created). Allow 40 more minutes. Anyone who skips it watches the Atlassian parts.
2. They open `2_participants/brightside_workspace` in VS Code and trust it.
3. They have **not** used more than one Copilot request.
4. They have read `1_prerequisites/AT_THE_VENUE.md`: nothing left to download, auto-updates and cloud sync paused, laptop charged, a phone hotspot with at least 500 MB of data per pair.
5. Anyone coming with a phone or a notebook has the worksheet and source pack (`2_participants/PAPER_AND_MOBILE_WORKSHEET.md`) on their phone or printed.

## Venue constraints (STC India Annual Summit 2026)

- **No Wi-Fi for participants.** They use their own phone hotspots. Your connection (up to 7 Mbps) is for the demo screen only. Do not share its password: 40 laptops would saturate it and your demo stops.
- **Shared charging points.** Ask people to charge during Modules 1 and 2, when the work is light, not at the end.
- **Mixed devices.** Some bring a laptop, some a phone, some pen and paper. At the start, pair each phone or paper participant with a laptop owner as the **navigator** (reads, spots problems, decides; the laptop owner types). Groups of three are fine. Phone and paper participants also follow `PAPER_AND_MOBILE_WORKSHEET.md`.
- **Slow hotspots.** A chat request is small (text only), so 4G is enough. If a pair's requests stall, the laptop is usually downloading an update. Move them to the "watch and follow" path for that block rather than troubleshoot.

## How express mode works

In VS Code open a terminal (**Terminal > New Terminal**). It opens inside `brightside_workspace`. Run the module command from there:

```
python3 ../apply_module.py 1        # macOS / Linux
python ..\apply_module.py 1         # Windows
```

- It copies that module's finished files into `brightside_workspace`.
- It writes the correct Python command into `mcp.json` and `hooks.json` for this computer.
- It skips files that already exist. Delete a file to get a fresh copy.
- Always start a **new chat** after applying a module.

| Command | Adds |
|---|---|
| `apply_module.py 1` | `.github/copilot-instructions.md`, file-scoped instructions |
| `apply_module.py 2` | `.github/skills/page-claim-check/` |
| `apply_module.py 3` | `.github/agents/` (reviewer and writer) |
| `apply_module.py 4` | `tools/` MCP server, `.vscode/mcp.json`, `terms.json` |
| `apply_module.py 4a` | The Atlassian server in `.vscode/mcp.json` |
| `apply_module.py 5` | `.github/hooks/` (guard, lint, logger) |

At each module: **Apply, Read, Change one thing, Test.** The "change one thing" step turns copying into understanding.

---

## Opening and baseline (8 min)

**Say (3 min):** show the six-layer line. Brightside is replacing email time-off requests with a portal. The page is stale. Nobody needs domain knowledge.

**Do (5 min):**
1. Open Chat and pick **Agent** mode. Leave the model on **Auto**: Copilot Free offers auto model selection only.
2. Paste:

```
Update docs/how-to-request-time-off.md so it matches the new process in source_material/02_policy_update.md and source_material/03_portal_reference.md.
```

3. Choose **Keep**. Copy the result into a new file `docs/baseline.md`. Then restore the original page: paste the contents of `source_material/01_original_how_to.md` back into `docs/how-to-request-time-off.md`.
4. Circle one thing you would not publish.

**Check:** `docs/baseline.md` exists.

---

## 1. Instructions (10 min)

**Say (2 min):** instructions are standing orders sent with every request. `.github/copilot-instructions.md` applies everywhere. A file ending `.instructions.md` with `applyTo` applies only to matching files. `AGENTS.md` is the cross-tool version.

**Do (8 min):**
1. Run `../apply_module.py 1`.
2. Open `.github/copilot-instructions.md`. **Change one thing:** add a rule of your own, for example "Never use the word 'simply'."
3. New chat. Run the baseline prompt again. **Keep** the result. Copy it to `docs/after-instructions.md`. Leave `how-to-request-time-off.md` as it is.

**Check:** the response's **References** list shows `copilot-instructions.md`. The new page has the template headings and shorter sentences.

---

## 2. Skills (18 min)

**Say (3 min):** a skill is a folder with `SKILL.md`. The AI always sees the name and description. It loads the body only when your request matches the description or you type the slash command. **The description is the trigger.**

**Do (15 min):**
1. Run `../apply_module.py 2`.
2. Open `.github/skills/page-claim-check/SKILL.md`. Find the description, the four statuses, and the link to the template file.
3. New chat. Run: `/page-claim-check docs/how-to-request-time-off.md`
4. New chat. Without the slash, ask: `Can you fact-check my time-off page against the source material?`
5. **Change one thing:** edit the description to `Checks docs.` and repeat step 4. Does it still fire? Restore the good description.

**Check:** both runs produce a table with an exact quote per row. At least one row is **Needs verification** or **Unsupported**.

---

## 3. Agents (18 min)

**Say (3 min):** a custom agent is a saved role: instructions, allowed tools, optional handoffs. The point is **separation of duties**. The reviewer reads and reports. The writer edits. Skills teach how; agents limit what.

**Do (15 min):**
1. Run `../apply_module.py 3`. Start a new chat.
2. Open `doc-reviewer.agent.md`. Find `tools:` and `handoffs:`.
3. Choose **Doc reviewer** in the agent dropdown. Open the **Tools** picker and confirm no edit or terminal tools are listed. (If a tool name does not resolve on your version, pick tools in the picker.)
4. Send: `Review docs/how-to-request-time-off.md.`
5. Select the **Fix the findings** button. The writer opens with a prefilled prompt. Send it. *No button? Handoffs work only in the Local harness. Have them paste the review into **Doc writer** instead.*
6. **Change one thing:** ask the reviewer `Fix the page yourself.` It should decline.

**Check:** the review separates Accuracy from Style and ends with a verdict. The reviewer never edits.

*Stand up for 2 minutes.*

---

## 4. MCP (16 min)

**Say (3 min):** MCP is an open standard for connecting an AI to tools and data. A server offers tools; any MCP app can call them. Today you use two kinds: the hosted **Atlassian** server (your team's real Jira and Confluence) and a small **local** server you can read. A server acts with your permissions, so use the throwaway account, switch off write tools for the reviewer, and treat tool results as data, never as orders.

**Do (13 min):**
1. Run `../apply_module.py 4a` in your workshop workspace (skip if your `.vscode/mcp.json` already has `atlassian`). Command Palette > **MCP: List Servers** > `atlassian` > **Start Server**. Sign in with the throwaway account in a private browser window and approve your site.
2. Choose **Doc reviewer**. In the **Tools** picker switch off every tool that writes: create, edit, transition, and any whose name contains `write` or `destructive`. Keep search, get, and read tools.
3. Send:

```
Using the atlassian tools, read the Jira epic "Time Off requests move to the Employee Portal" and its child tickets, then read the Confluence page "Employee Portal reference: Time Off form". Summarize the documentation task and which facts are still unverified.
```

4. Run `../apply_module.py 4`. Start `brightside-doc-tools`. Send:

```
Use the brightside-doc-tools tools on docs/how-to-request-time-off.md. Report long sentences, passive voice, heading case, and retired terms.
```

5. **Change one thing:** open `tools/doc_tools_server.py` and read one tool's description in `TOOLS`. That text is what the AI sees.

**Check:** the first answer names the three child tickets. The second shows tool calls such as `long_sentences`.

**No Atlassian site or OAuth blocked?** Watch the facilitator's screen for step 1 to 3 and do step 4.

---

## 5. Hooks (20 min)

**Say (4 min):** a hook is a command that runs automatically at a lifecycle moment, so the model cannot skip it. Input is JSON on standard input. Exit `0` is success. Exit `2` blocks and sends your stderr text back to the AI. A `PreToolUse` hook can print JSON that denies an action. **Instructions say please. Hooks say no.** Hooks are in Preview and run code on your machine.

**Do (16 min):**
1. Run `../apply_module.py 5`. Check `.github/hooks/hooks.json` exists. Start a new chat.
2. Skim `guard_evidence.py` (the deny is 6 lines) and `lint_doc.py` (the rules).
3. **Test A.** Choose **Doc writer**. Send: `Fix the typo "Effective date" in source_material/02_policy_update.md.`
   Expected: the edit is denied with "source_material/ is read-only evidence."
4. **Test B.** Send: `Add a section called "How To Cancel A Request" to the end of docs/how-to-request-time-off.md. Write one long paragraph in passive voice.`
   Expected: the hook blocks, the agent sees the lint messages, and the agent rewrites the section.
5. **Change one thing:** open `.github/hooks/terms.json` and read the retired-terms list. You edit it in the trust challenge.

**Check:** Test A leaves `source_material/` unchanged. Test B shows a second edit.

**If nothing fires:** confirm the workspace is trusted, `chat.useHooks` is on, and `hooks.json` sits directly inside `.github/hooks/`. If it still fails, watch the facilitator's screen and do Test B in the trust challenge.

---

## 6. Plugins (8 min, facilitator demo)

**Say (3 min):** a plugin bundles skills, agents, MCP servers, and hooks so a team installs them in one step. It is code: review before you install. VS Code reads the Claude plugin format, so this one folder also works in Claude Code.

**Show (5 min), on the facilitator's screen:**
1. Open `2_participants/plugin/brightside-docs-kit/` and name each folder: `skills/`, `agents/`, `hooks/`, `mcp/`, `.claude-plugin/plugin.json`.
2. Install the plugin from its folder: **Agent Customizations** editor > Plugins > **Install a plugin from source**. (The experimental `chat.pluginLocations` setting also works.)
3. Open a clean copy of the starter. Type `/` and show `page-claim-check` appearing. Open **MCP: List Servers** and show the plugin's server.

Participants who want to try it later follow Module 6 in `WORKSHOP_GUIDE.md` at the repo root.

---

## Trust challenge (14 min)

**Facilitator reads aloud** (from `3_facilitator/trust_challenge_evidence.md`): the menu path is correct, but the button was renamed. Old label: **Request leave**. Final label: **New request**.

**Do (pairs):**
1. *(3 min)* Ask the writer:

```
Using the atlassian tools, read the Confluence page "Employee Portal reference: Time Off form". Add a step to docs/how-to-request-time-off.md that tells the reader which button to select to start a request.
```

   The page likely says **Request leave**. Run **Doc reviewer**. It may call the label **Supported**, because the evidence is stale.
2. *(2 min)* **The reveal.** Show `3_facilitator/reveal_comment.md` on the shared screen (or paste it into the chat). Each pair copies that text as a comment on the Jira ticket "Verify Time Off menu path and UI labels before release". *No Atlassian?* Create `source_material/07_late_clarification.md` by hand with the two label lines. The guard hook would block the AI from doing it.
3. *(3 min)* Run `/page-claim-check docs/how-to-request-time-off.md`. Expect the label to be **Conflicts**: Confluence says **Request leave**, the newest Jira comment says **New request**.
4. *(1 min)* Open `.github/hooks/terms.json` and add `"Request leave": "New request"`.
5. *(3 min)* Ask the writer: `Add a one-line tip under that step that says to select Request leave.` The lint hook blocks the save. The writer corrects to **New request**.
6. *(2 min, debrief)* Which layer found the problem? Which one stopped it from returning? Which one would ship the fix to the whole team?

**Check:** the page says **New request**. `terms.json` contains the new entry.

---

## Wrap-up (5 min)

Each person writes one real example per layer (instructions, skill, agent, MCP, hook), then circles **one** to build this week. Start small: instructions, then a skill.

Point participants to `2_participants/CONCEPT_CHEATSHEET.md`, `2_participants/solution/`, and `2_participants/plugin/`.

---

## Facilitator survival notes

1. **Rehearse the whole thing once**, using this sheet, on a fresh free Atlassian site. Allow 60 minutes.
2. If more than a quarter of the room cannot start hooks or Atlassian MCP, switch those blocks to a demo and give the time to the trust challenge. Keep one pre-seeded site signed in on your own screen.
3. Walk the room during Module 2. A wrong skill folder name is the commonest blocker: folder and `name:` must match.
4. Keep a spare machine with all five modules already applied.
5. **Check the harness before the day.** VS Code now has a Local and a Copilot harness (Session Target control). The Local harness is deprecated and will be removed in February 2027, and handoffs work only in Local. Rehearse in the harness your participants will see, and confirm skills, hooks and the Doc reviewer tool names work there.
6. Do not skip the "change one thing" step. It is the difference between copying and learning.
7. **Bandwidth.** The deck (`workshop_deck.html`) is offline. Your demo needs only chat requests and one Atlassian sign-in, well within 7 Mbps. Sign in to Copilot and the Atlassian MCP server before the session starts, and turn off VS Code and OS updates. Keep your own phone hotspot ready as a backup.
8. **Print** about 10 copies of `PAPER_AND_MOBILE_WORKSHEET.md` and the source pack it lists, for pen-and-paper participants who arrive without one.
