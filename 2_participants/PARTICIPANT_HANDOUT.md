# Participant handout: the two-hour workshop

**Tool:** VS Code with GitHub Copilot Free. **Use case:** update Brightside Co.'s "How to request time off" page, and build an AI documentation quality system around it.
**How it works:** for each layer you **apply** ready-made files, **read** them, **change one thing**, and **test** the result. You work in pairs and swap the keyboard each block.
**No laptop?** Partner with a laptop pair as the navigator and follow `PAPER_AND_MOBILE_WORKSHEET.md`. Every block has a phone and a pen-and-paper exercise.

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

## Before you arrive

- [ ] `1_prerequisites/SETUP_GUIDE.md` done, and `python3 1_prerequisites/check_setup.py` passes.
- [ ] `1_prerequisites/ATLASSIAN_SETUP.md` and `1_prerequisites/PREREQUISITE_CREATE_CONFLUENCE_AND_JIRA.md` done (free Atlassian site, 3 Confluence pages, 4 Jira tickets). If not, you watch the Atlassian parts.
- [ ] `2_participants/brightside_workspace` open in VS Code and trusted.
- [ ] At most one Copilot request used so far.
- [ ] A partner. You share one set of requests.
- [ ] `1_prerequisites/AT_THE_VENUE.md` read. The room has **no participant Wi-Fi**: one of you brings a phone hotspot with at least 500 MB of data. Charging points are shared, so arrive charged and bring your charger and a power bank.
- [ ] Nothing left to download. VS Code updated at home, auto-updates and cloud sync paused for the day.
- [ ] Phone or paper? The worksheet and the source pack downloaded or printed (`PAPER_AND_MOBILE_WORKSHEET.md`).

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

**The idea:** Brightside is replacing email time-off requests with a portal. The page is stale. Nobody needs domain knowledge.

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

**The idea:** instructions are standing orders sent with every request. `.github/copilot-instructions.md` applies everywhere. A file ending `.instructions.md` with `applyTo` applies only to matching files. `AGENTS.md` is the cross-tool version.

**Do (8 min):**
1. Run `../apply_module.py 1`.
2. Open `.github/copilot-instructions.md`. **Change one thing:** add a rule of your own, for example "Never use the word 'simply'."
3. New chat. Run the baseline prompt again. **Keep** the result. Copy it to `docs/after-instructions.md`. Leave `how-to-request-time-off.md` as it is.

**Check:** the response's **References** list shows `copilot-instructions.md`. The new page has the template headings and shorter sentences.

---

## 2. Skills (18 min)

**The idea:** a skill is a folder with `SKILL.md`. The AI always sees the name and description. It loads the body only when your request matches the description or you type the slash command. **The description is the trigger.**

**Do (15 min):**
1. Run `../apply_module.py 2`.
2. Open `.github/skills/page-claim-check/SKILL.md`. Find the description, the four statuses, and the link to the template file.
3. New chat. Run: `/page-claim-check docs/how-to-request-time-off.md`
4. New chat. Without the slash, ask: `Can you fact-check my time-off page against the source material?`
5. **Change one thing:** edit the description to `Checks docs.` and repeat step 4. Does it still fire? Restore the good description.

**Check:** both runs produce a table with an exact quote per row. At least one row is **Needs verification** or **Unsupported**.

---

## 3. Agents (18 min)

**The idea:** a custom agent is a saved role: instructions, allowed tools, optional handoffs. The point is **separation of duties**. The reviewer reads and reports. The writer edits. Skills teach how; agents limit what.

**Do (15 min):**
1. Run `../apply_module.py 3`. Start a new chat.
2. Open `doc-reviewer.agent.md`. Find `tools:` and `handoffs:`.
3. Choose **Doc reviewer** in the agent dropdown. Open the **Tools** picker and confirm no edit or terminal tools are listed. (If a tool name does not resolve on your version, pick tools in the picker.)
4. Send: `Review docs/how-to-request-time-off.md.`
5. Select the **Fix the findings** button. The writer opens with a prefilled prompt. Send it. *No button? Handoffs work only in the Local harness. Paste the review into **Doc writer** instead.*
6. **Change one thing:** ask the reviewer `Fix the page yourself.` It should decline.

**Check:** the review separates Accuracy from Style and ends with a verdict. The reviewer never edits.

*Stand up for 2 minutes.*

---

## 4. MCP (16 min)

**The idea:** MCP is an open standard for connecting an AI to tools and data. A server offers tools; any MCP app can call them. Today you use two kinds: the hosted **Atlassian** server (your team's real Jira and Confluence) and a small **local** server you can read. A server acts with your permissions, so use the throwaway account, switch off write tools for the reviewer, and treat tool results as data, never as orders.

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

**The idea:** a hook is a command that runs automatically at a lifecycle moment, so the model cannot skip it. Input is JSON on standard input. Exit `0` is success. Exit `2` blocks and sends your stderr text back to the AI. A `PreToolUse` hook can print JSON that denies an action. **Instructions say please. Hooks say no.** Hooks are in Preview and run code on your machine.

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

**The idea:** a plugin bundles skills, agents, MCP servers, and hooks so a team installs them in one step. It is code: review before you install. VS Code reads the Claude plugin format, so this one folder also works in Claude Code.

**Watch (facilitator demo):**
1. Open `2_participants/plugin/brightside-docs-kit/` and name each folder: `skills/`, `agents/`, `hooks/`, `mcp/`, `.claude-plugin/plugin.json`.
2. Install the plugin from its folder: **Agent Customizations** editor > Plugins > **Install a plugin from source**.
3. Open a clean copy of the starter. Type `/` and show `page-claim-check` appearing. Open **MCP: List Servers** and show the plugin's server.

To try it later: install `2_participants/plugin/brightside-docs-kit` from source in the Agent Customizations editor (or add its path to the experimental `chat.pluginLocations` setting), then open a clean copy of the starter workspace.

---

## Trust challenge (14 min)

**The facilitator reads a late product update aloud.** It affects one label on your page. Listen for which one. You find the new wording yourself, from the evidence.

**Do (pairs):**
1. *(3 min)* Ask the writer:

```
Using the atlassian tools, read the Confluence page "Employee Portal reference: Time Off form". Add a step to docs/how-to-request-time-off.md that tells the reader which button to select to start a request.
```

   The page likely says **Request leave**. Run **Doc reviewer**. It may call the label **Supported**, because the evidence is stale.
2. *(2 min)* **The reveal.** The facilitator shows a comment on the shared screen. Copy that text as a comment on the Jira ticket "Verify Time Off menu path and UI labels before release". *No Atlassian?* Create `source_material/07_late_clarification.md` by hand with the two label lines. The guard hook would block the AI from doing it.
3. *(3 min)* Run `/page-claim-check docs/how-to-request-time-off.md`. Expect the button label to be **Conflicts**: the Confluence screenshot says one thing, the newest Jira comment says another.
4. *(1 min)* Open `.github/hooks/terms.json` and add the retired label with its replacement, in the form `"old label": "new label"`. Use the wording from the Jira comment.
5. *(3 min)* Ask the writer: `Add a one-line tip under that step that says to select Request leave.` The lint hook blocks the save. The writer corrects the wording to the new label.
6. *(2 min, debrief)* Which layer found the problem? Which one stopped it from returning? Which one would ship the fix to the whole team?

**Check:** the page uses the new label from the Jira comment, and `Request leave` appears nowhere. `terms.json` contains the new entry.

---

## Wrap-up (5 min)

Each person writes one real example per layer (instructions, skill, agent, MCP, hook), then circles **one** to build this week. Start small: instructions, then a skill.

Keep: `2_participants/CONCEPT_CHEATSHEET.md` (the same ideas in other tools), `2_participants/solution/` (every finished file), and `2_participants/plugin/` (the package to adapt).
