# Facilitator materials

This folder holds the trust-challenge reveal, and it ships in the same public repo as everything else. Point participants at the repo root and at `2_participants/`, never here. If someone finds it, say so plainly: the exercise works on stale evidence, not on surprise. See rule 6 in `CLAUDE.md`.

| Item | What it is |
|---|---|
| `WORKSHOP_2HR.md` | The 2-hour run sheet, minute by minute, with facilitator notes. |
| `../WORKSHOP_GUIDE.md` | The 3.5-hour full edition, with the concept detail behind each module and a 3-hour cut. At the repo root. |
| `SESSION_LISTING.md` | Website text: synopsis, audience level, learning objectives, and prerequisites. |
| `trust_challenge_evidence.md` | The late-label twist. Read it aloud when the trust challenge starts. |
| `reveal_comment.md` | The Jira comment participants paste during the trust challenge. Show it on the shared screen. |
| `workshop_deck.html` | **The slide deck you run in the room.** One file, works offline. Open it in a browser and press F for full screen. Keys: arrow or Space = next step, O = overview, N = your notes, S = start the clock (it shows if you are ahead or behind), B = blank. Each step appears one press at a time, so you set the pace. Contains the reveal text: do not share it. |
| `deck/` | Source for the deck: `slides.py` (content, mirrors `WORKSHOP_2HR.md`) and `build_deck.py`. Needs Pillow and the mascots from the `gh-pages` branch. |
| `seed_atlassian.py` | Optional. Builds the Atlassian content with one command, for your own demo site. |

## Before the day: your checklist

1. Do all three prerequisite guides on a **fresh** free Atlassian site. Confirm the Atlassian MCP server connects on the Free plan. Atlassian's public pages do not say.
2. Rehearse `WORKSHOP_2HR.md` once end to end (about 60 minutes). Note any menu or tool name that differs on your VS Code version.
3. Re-check the **[verify]** items in `1_prerequisites/SETUP_GUIDE.md` and `ATLASSIAN_SETUP.md`: Copilot Free limits, the MCP URL, and Free-plan eligibility.
4. Tell participants to do `1_prerequisites/` with a 24-hour deadline. One download of the repo gives them that folder and `2_participants/` together. Point them at the repo root, not at this folder: it carries the reveal.
5. Keep a spare laptop with everything applied, and a demo site signed in on your own screen.
6. **Venue:** no participant Wi-Fi, shared charging, up to 7 Mbps for you. Email participants the pre-workshop instructions (hotspot, data, downloads at home, phone and paper options) at least 3 days ahead, and print about 10 copies of `2_participants/PAPER_AND_MOBILE_WORKSHEET.md` with its source pack. See "Venue constraints" in `WORKSHOP_2HR.md`.

## Optional: seed an Atlassian site with a script

`seed_atlassian.py` creates the 3 Confluence pages (with screenshots), the epic, and the 3 tickets through the Atlassian APIs. `--reveal` adds the reveal comment. It needs an API token from <https://id.atlassian.com/manage-profile/security/api-tokens> in the `ATLASSIAN_API_TOKEN` environment variable. Run from the workshop folder:

```
python3 3_facilitator/seed_atlassian.py --site <your-site>.atlassian.net --email you@example.com --dry-run
python3 3_facilitator/seed_atlassian.py --site <your-site>.atlassian.net --email you@example.com --check
python3 3_facilitator/seed_atlassian.py --site <your-site>.atlassian.net --email you@example.com
```

Tested against a local mock of the Atlassian APIs only, not a live site. Participants create their own content by hand (that is part of the learning), so use this script for your demo site.

## Request budgets (estimates: Copilot Free now uses a monthly allowance of AI credits; measure it in rehearsal)

| Edition | Per pair |
|---|---|
| 2-hour | about 17, plus about 2 in the Atlassian prerequisite |
| 3.5-hour | about 29, plus about 2 in the prerequisite |
