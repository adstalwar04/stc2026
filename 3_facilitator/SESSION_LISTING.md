# Session listing (for the conference website)

## Title

From Style Guide to AI Guardrails: A Hands-On Workshop for Technical Communicators

## Short description (about 40 words, for the schedule grid)

Turn your style guide, review checklist, and terminology list into things an AI follows, checks, and is blocked by. Build skills, agents, hooks, MCP tools, and a plugin in VS Code with free GitHub Copilot. No coding experience needed.

## Synopsis

Your team already has a style guide, a review checklist, and a list of terms to avoid. Today, a person has to remember to apply them. AI tools now offer ways to put those standards to work automatically, but the vocabulary is confusing: skills, agents, hooks, plugins, MCP. What does each one do, and which one fits which problem?

In this two-hour hands-on workshop you work on one realistic task: updating a how-to page after a product change. As you go, you add one layer at a time to build a small documentation quality system. Ready-made files get you running fast, and in each step you read the file and change one thing to see how it works:

- **Instructions** that carry your editorial rules into every AI request.
- A **skill** that checks every claim on a page against its source evidence.
- A read-only **reviewer agent** and a separate **writer agent**, so the AI that writes is not the AI that approves.
- **MCP servers**: the hosted Atlassian server, so the AI reads your real Jira tickets and Confluence pages, and a small local server of style-checking tools.
- **Hooks** that block edits to protected evidence and lint every page the AI saves.
- A **plugin** that packages all of it so a team installs it in one step.

Near the end, a late product change makes a button label wrong. You see which layer catches the error, and which layer keeps it from coming back.

You work in pairs in VS Code with GitHub Copilot Free, so nobody buys tokens. The concepts also apply in Claude Code, Cursor, Gemini, and Microsoft 365 Copilot. A cheat sheet maps each concept to those tools. You leave with working files you can adapt for your own team.

## Learning objectives

After this session, you will be able to:

1. Explain the difference between instructions, skills, agents, MCP, hooks, and plugins, and choose the right one for a documentation problem.
2. Adapt a skill and a custom agent that apply a review checklist.
3. Connect an AI to Jira and Confluence through MCP, and set it up with read-only access.
4. Use a hook to enforce a rule that instructions alone cannot guarantee.
5. Explain how a plugin packages your setup for teammates, and name the security checks to run first.

## Audience level

**Beginner to intermediate.**

- **For you if:** you write, edit, or manage documentation, and you have used an AI chat tool such as ChatGPT, Claude, Gemini, or Microsoft Copilot.
- **Not required:** programming or Git experience. You run one short command per module and edit small text files. The scripts are supplied.
- **Not for you if:** you want a deep dive into building MCP servers or writing production code. The server and hooks are small and readable, but this is not a developer course.

## Format and length

Hands-on workshop, 2 hours, in pairs. Plugins are a facilitator demo; every other layer is hands-on.

## Preparation requirements

Complete these at least 24 hours before the session. Allow about 90 minutes in total. Instructions are in the Setup Guide that you will receive after registering.

1. **Bring a laptop** (Windows, macOS, or Linux) where you can install software. A personal laptop is the safest choice. A work laptop may block installs, so check with IT first. No laptop? Bring a phone or a notebook and pen: you pair with a laptop owner and follow a worksheet.
2. **Bring a phone with a mobile hotspot** and at least 500 MB of data. The venue has no Wi-Fi for participants. Charging points are shared, so arrive charged and bring your chargers.
3. **Install Visual Studio Code**, the latest stable version, from code.visualstudio.com.
4. **Install Python 3** from python.org (Windows: tick "Add python.exe to PATH"). The workshop scripts use it. You write no Python.
5. **Create a free GitHub account** and sign in to **GitHub Copilot Free** inside VS Code. Send at most one test message beforehand. The free plan has a monthly allowance of AI credits, and a pair shares one account's allowance during the session.
6. **Run the setup check.** Download the workshop folder and run `1_prerequisites/check_setup.py`. Fix any `FAIL` line, or tell us where you are stuck.
7. **Create a free Atlassian account** with a personal email (not a work account), connect it to VS Code, and create the workshop's three Confluence pages and four Jira tickets by pasting two prompts into Copilot. Step-by-step guides and the prompts are supplied. Allow 40 minutes. If you cannot, you watch those parts.

Also:

- **Privacy:** the session uses only a fictional company. Do not bring real company documents. Use a personal Atlassian account, never a work login.
- **If your employer blocks Copilot, MCP servers, or preview features:** you can still join. The facilitator demonstrates those parts, and you receive every file.
- **Pairing:** you share one set of AI requests with a partner. Pairs are formed in the room.

## Speaker note for the organizers (not for publication)

- Two hours leaves no slack. Setup must be done beforehand; do not plan to install in the room.
- Venue confirmed: no participant Wi-Fi (own hotspots), shared charging points, presenter connection up to 7 Mbps. Copilot model calls need internet, so every download and sign-in is a prerequisite. Phone and paper participants have a worksheet.
- Bring a spare laptop with everything installed.
- Recommended cap: 40 participants, to keep troubleshooting manageable.
