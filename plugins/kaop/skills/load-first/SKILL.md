---
name: load-first
description: Load this first, before any other KAOP tool call and before asking the user anything, whenever a request concerns their agents or KAOP, the Komodor agent platform (also called AgentOps) - for example "improve my agent", "why did my agent's last run fail", "which guardrails do we have". Covers agents and their runs, workflows, automations, guardrails, budgets, credentials, MCP servers, knowledge base, memory and Slack channels. It finds KAOP's own guide for the task. Not for creating a new agent, setting up the AI SRE or its alerts, connecting Claude Code or the admin menu: use setup for those. Not for "Is KAOP working?" (status) or RSI experiment reports (rsi-progress).
---

KAOP's MCP server carries a guide for every area it covers. The tool descriptions leave out argument shapes and pitfalls, so read the guide before using the tools.

In Claude Code, to create a new agent, set up the AI SRE or its alerts, connect Claude Code or open the admin menu, stop here and use this plugin's `setup` skill instead.

1. Call `list_agentops_skills` on the KAOP MCP server with `query` set to the task in your own words, for example "improve an agent's quality".
2. Call `load_agentops_skill` with the `name` of the best match and follow it. If nothing matches, say so and go on with the tool descriptions.
3. Only then call the tools it names. Load another guide when the task moves to another area.

If these tools are missing, KAOP is not connected or not signed in. Ask the user to run `/mcp` and sign in to the `kaop` server in Claude Code, or `codex mcp login kaop` in a terminal for Codex. Never ask for a key, token or password in chat.

When the user asks which account they are in, call `whoami`. A tool call cannot switch accounts: that takes a connection to an address ending in `/internal/mcp?account=<account>`.
