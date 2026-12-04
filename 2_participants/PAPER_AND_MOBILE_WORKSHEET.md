# Worksheet: the workshop on a phone or on paper

**For you if** you came with a phone, a tablet, or a notebook and pen instead of a laptop. You do the same thinking as the laptop pairs, without VS Code.

**How it works:** sit with a laptop pair. Be the **navigator**: read the file aloud, spot problems, and decide what to change. The laptop owner types. In each block below, also do the short exercise on your own, on paper or in a notes app.

**You need the source pack** (print it, or open it in the GitHub Mobile app or your browser), all in `2_participants/brightside_workspace/`:

| Short name | File |
|---|---|
| Page | `docs/how-to-request-time-off.md` (the stale page) |
| Original | `source_material/01_original_how_to.md` |
| Policy | `source_material/02_policy_update.md` |
| Portal | `source_material/03_portal_reference.md` |
| Rules | `source_material/04_editorial_rules.md` |
| Screenshot text | `source_material/05_ui_snapshot_alt_text.md` |

**No internet needed** for any exercise below. The facilitator shows the AI's results on the big screen.

---

## Opening and baseline

The laptop pair asks the AI to update the Page from Policy and Portal.

**On paper:** read the Page. Underline every sentence that is now wrong according to Policy or Portal. Count them.

**Check:** you found the email step and the "forward to HR" step.

---

## 1. Instructions: rules the AI always reads

**On paper:** read Rules. Write **one** rule of your own that your real team would add, for example "Never use the word 'simply'." Then pick the rule in Rules that an AI is most likely to break, and say why.

**Check:** your rule is one sentence a stranger could follow.

---

## 2. Skills: a procedure the AI loads when the task matches

A skill checks every claim on a page against its evidence. Each claim gets one of four statuses: **Supported**, **Unsupported**, **Conflicts**, **Needs verification**.

**On paper:** draw this table and fill three rows, using claims from the Page.

| Claim on the page | Source and exact quote | Status |
|---|---|---|
| | | |
| | | |
| | | |

Then write the one-sentence **description** that tells an AI when to use your checklist. The description is the trigger: "Checks docs." is too vague to fire.

**Check:** every row quotes a source, or says "no source".

---

## 3. Agents: a saved role with limits

**On paper:** two columns, **Reviewer** and **Writer**. Under each, list what that role may do and may not do (read files, edit files, run commands, approve the page). Why should the AI that writes not be the AI that approves?

**Check:** the Reviewer column has no "edit".

---

## 4. MCP: a standard plug to tools and data

**On paper:** list three systems your real team uses for documentation evidence (for example Jira, Confluence, a style-guide site, a product database). For each, write one **read** action you would allow an AI, and one **write** action you would switch off.

**On a phone:** if you set up the free Atlassian site, open the Jira and Confluence apps or the browser and find the epic "Time Off requests move to the Employee Portal" and its three child tickets.

**Check:** every write action is something you would not want done without asking.

---

## 5. Hooks: a script that runs automatically and can say no

A hook has a **moment** (before a file is edited, after a file is saved) and a **rule** (block, or send feedback).

**On paper:** write two hooks in plain words:

1. A guard: "Before any edit to ____, block it, because ____."
2. A lint check: "After a page is saved, if it contains ____, send back the message ____."

Then open `solution/.github/hooks/terms.json` (or ask the laptop pair to read it out). It maps retired wording to new wording. Add one line of your own in the same form: `"old wording": "new wording"`.

**Check:** your guard protects the evidence files, not the page.

---

## 6. Plugins (facilitator demo)

**On paper:** list what you would put in a starter kit for a new writer on your team: one instruction file, one skill, one agent, one hook. What would you check before installing someone else's kit?

---

## Trust challenge

The facilitator reads a late product update aloud, and then shows a comment on the big screen.

**On paper:**

1. Before the reveal: find the button label for starting a request in Screenshot text. Write it down. Mark it **Supported**.
2. After the reveal: write the new label from the comment. Change your status to **Conflicts**, and note which source is newer.
3. Write the `terms.json` line that stops the old label returning: `"old label": "new label"`.
4. Debrief: which layer **found** the problem? Which layer **stopped it coming back**? Which layer would **ship** the fix to the whole team?

---

## Wrap-up

Write one real example from your own job for each layer: instructions, skill, agent, MCP, hook. Circle **one** to build this week.

When you get to a laptop, the finished files for every module are in `2_participants/solution/`.
