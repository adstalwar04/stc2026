# STC India Annual Summit 2026 - AI Workshop

Skills, agents, hooks, plugins, and MCP for technical communicators

A hands-on workshop in VS Code with GitHub Copilot Free. One use case runs through every module: updating Brightside Co.'s "How to request time off" page, backed by a free Jira and Confluence site.

- **Workshop page:** <https://adstalwar04.github.io/stc2026/>
- **Guide to this repo:** open [`workshop_deck.html`](workshop_deck.html) in a browser. 40 slides covering what is here, how to use it, a quick reference on MCP, the six modules, and how to install the plugin marketplace. It works offline.

## What is in this repo

| Folder | What it holds | Who it is for |
|---|---|---|
| [`1_prerequisites/`](1_prerequisites/) | The setup guides, `check_setup.py`, and the Atlassian content you create | Everyone, before the day |
| [`2_participants/`](2_participants/) | The handout, the starter workspace, every finished file, the plugin, the cheat sheet | Attendees, during the session |
| `3_facilitator/` | Run sheets, the session listing, and the facilitator deck | Written for the facilitator. **Contains spoilers** |
| [`stc_ai_workshop_marketplace/`](stc_ai_workshop_marketplace/) | A working sample marketplace with two installable plugins | Anyone, during and after |
| `.claude-plugin/` | `marketplace.json`: the catalog that lists those plugins | — |
| [`deck/`](deck/) | The source of `workshop_deck.html` | Anyone rebuilding the deck |
| `WORKSHOP_GUIDE.md` | The 3.5-hour full edition of the run sheet | The facilitator. **Contains spoilers** |

Everything sits in this one repo, so the folders the guides refer to are already side by side. Download the lot with **Code > Download ZIP**.

## If you are attending

Do the prerequisites **at least 24 hours before** the session. They take about 90 minutes and cost nothing.

1. Open [`1_prerequisites/README.md`](1_prerequisites/README.md). It gives the order of the three guides.
2. Follow [`SETUP_GUIDE.md`](1_prerequisites/SETUP_GUIDE.md): VS Code, Python 3, and GitHub Copilot Free.
3. Follow [`ATLASSIAN_SETUP.md`](1_prerequisites/ATLASSIAN_SETUP.md): a free Atlassian site, connected to VS Code.
4. Follow [`PREREQUISITE_CREATE_CONFLUENCE_AND_JIRA.md`](1_prerequisites/PREREQUISITE_CREATE_CONFLUENCE_AND_JIRA.md): create the Confluence pages and Jira tickets with two paste-in prompts.
5. Read [`AT_THE_VENUE.md`](1_prerequisites/AT_THE_VENUE.md): the room has **no Wi-Fi for participants**, so you use your own mobile hotspot, and every download and sign-in happens at home.

If you cannot finish steps 3 or 4, come anyway. You will watch those parts and keep everything else.

## On the day

Start with [`2_participants/PARTICIPANT_HANDOUT.md`](2_participants/PARTICIPANT_HANDOUT.md), the run sheet for the two hours.

Coming with a phone or a notebook instead of a laptop? Read step 5 above, then use [`2_participants/PAPER_AND_MOBILE_WORKSHEET.md`](2_participants/PAPER_AND_MOBILE_WORKSHEET.md). You still take part.

## The plugin marketplace

This repo is also a Claude Code plugin marketplace. In a Claude Code session:

```
/plugin marketplace add adstalwar04/stc2026
/plugin install doc-skills@stc-ai-workshop
/plugin install docs-lsp@stc-ai-workshop
```

`stc-ai-workshop` is the marketplace name, not the repo name. See [`stc_ai_workshop_marketplace/README.md`](stc_ai_workshop_marketplace/README.md) for what is in the two plugins and how to build your own.

## For the facilitator

`3_facilitator/` holds the 2-hour run sheet, the session listing and the facilitator deck; `WORKSHOP_GUIDE.md` at the root is the 3.5-hour edition. Both are readable by anyone, but **if you are attending, leave them alone until afterwards**: they give away the trust challenge, and that exercise is better met during the session.

## Privacy

The workshop uses only a fictional company. Never paste real company content into a free AI tool, and use personal accounts, not work accounts. Afterwards, revoke the Atlassian app authorization under **Security** in the account you used.
