# Set up KAOP for your company's Claude Code

For the owner or admin of a KAOP account. You connect your developers' Claude Code to KAOP once, and every covered laptop follows.

You need:

- Local coding agents turned on for your KAOP account. Ask Komodor.
- The owner or admin role in KAOP.
- A way to send managed settings to laptops: Claude's admin console (Claude for Teams or Enterprise, as an Owner), or your device management (MDM) tool.

Codex: developers can use KAOP's tools from Codex, see [Use KAOP from Codex](../README.md#use-kaop-from-codex). KAOP does not see Codex sessions, usage or cost yet.

## 1. Open the admin menu

[Install the plugin](../README.md#install-the-plugin) in your own Claude Code, run `/mcp`, and sign in to the `kaop` server. Then ask “What can I set up in KAOP?” or use `/kaop:setup`. You get four choices, and pick with the arrow keys and Enter:

1. **Connect local coding agents to KAOP**: the steps on this page.
2. **Create a new agent**: start from the catalog, build one from scratch, or connect an agent you already run. It is created as you.
3. **Set up the AI SRE**: the agent that answers questions about production. The menu shows your source code, monitoring and chat tools as a checklist, and you pick the one to connect. Once all three are connected, it deploys the AI SRE and tests it. Alerts can start its investigations too. Komodor turns the AI SRE on for your account.
4. **Is KAOP working?**: who is signed in, whether KAOP answers, and what waits to be sent.

On a laptop where the plugin is signed in to KAOP, owners and admins are shown this command once.

If another admin already connected your company, the menu says so first, with how many developers have joined. All admins share one setup, so you change it and do not connect again.

If you belong to more than one KAOP account, check that the menu names the right one.

## 2. Go through the checklist

Each step shows its current value and its default. Nothing is required: you can keep every default and go to step 3.

| Step | Default | What it decides |
| :- | :- | :- |
| Single sign-on | No domains | Whose email domain lets them join. Others need an invite. Changed in KAOP's settings. |
| Grouping | One agent for the company | Which KAOP agent sessions are recorded under. A change shows the result first and applies to new sessions only. |
| Billing type | Not confirmed | How you pay for Claude Code: API key, usage-billed Enterprise, seats, or a cloud provider. |
| Privacy mode | Metadata only | See [What KAOP records](#what-kaop-records). |
| Session segments | 30 quiet minutes | When one session is split in two. Read only for now. |
| MCP rules | Every server allowed | Which MCP servers Claude Code may load. |
| Gateway route | Off | See [The gateway route](#the-gateway-route). |
| Allowed models | Every model | Which models developers may use. Enforced only with the gateway route on. |
| Rollout | Sign-in not required | Whether prompts are refused until the developer signs in to KAOP. |
| Who has joined | Nobody | The developers who signed in, and when each was last active. |

You never enter a password, key or token in Claude Code. Sign-in happens on KAOP's web page.

## 3. Send the settings to laptops

The admin menu gives you the exact text, with your account filled in. Without the optional parts it looks like this:

```json
{
  "extraKnownMarketplaces": {
    "komodor": {"source": {"source": "github", "repo": "komodorio/kaop-plugin"}, "autoUpdate": true}
  },
  "enabledPlugins": {"kaop@komodor": true},
  "env": {
    "KAOP_URL": "https://kaop.komodor.com",
    "KAOP_ACCOUNT": "<account id>"
  }
}
```

Start with your own laptop or a small group.

**With Claude's admin console.** Open Organization settings > Claude Code > Managed settings and paste the text. It replaces what is there, so merge it with any settings you already have. Claude Enterprise can give one group its own settings. On Claude for Teams they apply to everyone, so use a file to try a small group first.

**With a file.** For a company without that console, or whose developers use API keys, personal plans, Bedrock or Vertex. Save the text as `managed-settings.json` and have your MDM tool put it here:

| System | Path |
| :- | :- |
| macOS | `/Library/Application Support/ClaudeCode/managed-settings.json` |
| Linux and WSL | `/etc/claude-code/managed-settings.json` |
| Windows | `C:\Program Files\ClaudeCode\managed-settings.json` |

Use one way per laptop. When a laptop gets both, Claude Code by default follows the console and not the file. See [Claude's documentation](https://code.claude.com/docs/en/managed-settings).

Claude Code installs the plugin at the developer's next session, and the developer cannot turn it off. Some changes, such as sign-in, MCP servers and the gateway route, reach laptops only after you send the settings again. The menu tells you when.

## 4. What developers see

At the first session the KAOP sign-in page opens in the browser. The developer checks that its code matches the one in Claude Code, and signs in once. After that, one line names who is signed in.

The page opens by itself at most once a day until they sign in, and not again after a refused sign-in. Claude Code shows the link and the code at every new session. In the desktop app, Claude says them in its reply. Over SSH, in CI, in `claude -p` and on Linux with no display, no page opens.

If they skip it, Claude Code keeps working and their sessions are not recorded. If you require sign-in, their prompts are refused until they sign in. Once they have, a KAOP outage does not block them.

On Linux, sign-in needs a Secret Service, such as GNOME Keyring.

## 5. See who has joined

Ask “Who has joined?” in the admin menu. A developer who is silent for a day may just have the laptop off.

## What KAOP records

For each session: the developer and the laptop, the start and end, the repository and branch, the models and tokens, how Claude Code is paid for, and the names, times and results of the tools and subagents used. KAOP works out the cost from the tokens. It also records when each laptop was last active, with its plugin and Claude Code versions. The full list is in [Security](https://github.com/komodorio/kaop-plugin/blob/main/SECURITY.md).

With metadata only, the default, prompts, replies, commands and file contents stay on the laptop.

For a developer on a Claude plan, the plugin also asks Claude Code for its own usage report when a session starts and when it ends, and sends the extra usage part: on or off, the monthly limit, the amount used this month, and the currency. KAOP shows it next to the developer and uses the two readings to estimate what a session added. The read runs in the background, takes a few seconds, uses no tokens and reads no Claude login. Sessions that are open at the same time share one counter, so a session's amount is an estimate. A session on an API key or a cloud provider sends no reading.

## The gateway route

Off by default. With it on, Claude Code's model requests go through KAOP, which adds live token counts, the allowed-models list, and your guardrails that cover every agent. Developers keep their own Claude login.

- **While it is on, a KAOP outage stops Claude Code's model requests on every laptop.** Claude Code has no other way to go.
- Turning it off reaches a laptop only with the new settings. Until then KAOP keeps serving that laptop.
- To close it for good, replace the gateway key after every laptop has the new settings.
- Settings sent from Claude's admin console that change the model address can ask each developer to approve them. Claude Code closes if they refuse, so tell developers first.

## If something is wrong

Ask “Is KAOP working?” or use `/kaop:status`. KAOP being down does not stop Claude Code, except on the gateway route or for a developer who must sign in and has not yet. Unsent sessions wait on the laptop and are sent later.
