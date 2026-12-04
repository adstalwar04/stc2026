# Concept cheat sheet: the same ideas in other AI tools

Most of these ideas are portable. The file names and menus are not. Learn the concept once; look up the folder per tool.

> Compiled October 2026. Tools change monthly. Treat every cell as "check the current docs" before you rely on it. Cells marked **(?)** are the ones I would verify first.

## Plain-language definitions

| Concept | It is... | Technical communicator's analogy |
|---|---|---|
| Instructions | Rules the AI always reads | The style guide on the wall |
| Skill | A procedure the AI loads when a task matches | A checklist in the team wiki |
| Agent | A saved role with limits on tools | A job description with access rights |
| MCP | A standard plug to tools and data | A universal connector to your systems |
| Hook | A script that runs automatically at set moments | A CI check or a pre-publish gate |
| Plugin | One installable bundle of the rest | A style-guide starter kit for new hires |

**Suggest, constrain, enable, enforce, ship:** instructions and skills suggest; agents constrain; MCP enables; hooks enforce; plugins ship.

## Where each lives, by tool

| Concept | Copilot in VS Code | Claude Code | Cursor | Gemini CLI | Microsoft 365 Copilot |
|---|---|---|---|---|---|
| Instructions | `.github/copilot-instructions.md`, `AGENTS.md`, `*.instructions.md` | `CLAUDE.md` | `.cursor/rules`, `AGENTS.md` | `GEMINI.md` | Instructions field on an agent |
| Skills | `.github/skills/<name>/SKILL.md` (also reads `.claude/skills`) | `.claude/skills/<name>/SKILL.md` | Agent Skills **(?)** | Agent Skills **(?)** | No direct equivalent |
| Agents | `.github/agents/*.agent.md` | `.claude/agents/*.md` | Custom modes / subagents **(?)** | Subagents **(?)** | Agents built in Copilot Studio or Agent Builder |
| MCP | `.vscode/mcp.json` (key `servers`) | `.mcp.json` (key `mcpServers`) | `.cursor/mcp.json` | `settings.json` `mcpServers` | MCP connections in Copilot Studio **(?)** |
| Hooks | `.github/hooks/*.json` (Preview) | `settings.json` `hooks` | `.cursor/hooks.json` **(?)** | Hooks **(?)** | None |
| Plugins | Agent plugins (`@agentPlugins`, `chat.pluginLocations`) | `/plugin` marketplace | Plugins / Directory **(?)** | Extensions | Apps and agents shared via admin center |

## Atlassian MCP in other tools

The hosted Atlassian server uses the same URL everywhere. Only the config file differs: `.vscode/mcp.json` in VS Code, `.mcp.json` or `claude mcp add` in Claude Code, `.cursor/mcp.json` in Cursor. Sign-in is a browser OAuth flow in each. The same least-privilege rule applies: read-only tools for reviewers.

## What transfers unchanged

- **The content of your instructions and skills.** Plain Markdown. Move it between tools.
- **MCP servers.** The server code is identical. Only the config file name and wrapper key differ (`servers` vs `mcpServers`).
- **Hook scripts.** The logic is yours. Each tool sends slightly different JSON, which is why the workshop scripts search for file paths instead of assuming a field name.

## What does not transfer

- Folder names and front-matter fields for agents.
- Hook event names, matcher support, and exit-code behavior.
- Plugin manifests, though VS Code reads the Claude format.

## The `.claude` bridge

VS Code reads several Claude Code locations: `.claude/skills`, `.claude/agents`, `.claude/settings.json` hooks (turn on `chat.useClaudeHooks`), and Claude-format plugins. If your colleagues use Claude Code, one set of files can serve both. Test it; do not assume it.

## Microsoft Copilot: two different products

| | GitHub Copilot (VS Code) | Microsoft 365 Copilot |
|---|---|---|
| Where | VS Code, GitHub, terminals | Word, Teams, Outlook, copilot.microsoft.com |
| Work with | Files in a folder | Documents, mail, chats, SharePoint |
| Customize with | Instructions, skills, agents, MCP, hooks, plugins | Agents (Agent Builder, Copilot Studio), connectors |
| Free tier | Yes, with monthly limits | Consumer chat free; work version needs a license |

Workshop framing: do the hands-on in GitHub Copilot. Explain that the *concepts* (standing instructions, role, connection to data, approvals, packaging) reappear in Microsoft 365 Copilot's agent builders under different names.

## Safe-use rules for all six

1. Read before you install: MCP servers, hooks, and plugins run code on your machine.
2. No secrets in config files. Use input variables or environment files.
3. Keep evidence read-only. Let people, not the AI, change the facts.
4. Never paste company content into a free AI tool unless your employer allows it.
5. Verify claims. Instructions reduce errors; they do not remove them.
