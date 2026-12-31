# Security

## Report a problem

Use **Report a vulnerability** on this repository's Security tab. Please do not open a public issue.

## What the plugin sends to KAOP

Nothing about your sessions is sent until a KAOP address and account are set on the laptop, normally in your company's managed settings, and the developer signs in. The plugin ignores a KAOP address or account that a repository's own settings bring along, unless the developer already signed in to it.

After that, for each session, including one that is still open or began before the sign-in:

- the developer's KAOP sign-in, an id for the laptop, the versions of the plugin and of Claude Code, how Claude Code is paid for (with the plan's name), and when a plan limit was reached
- the ids of the session, and of the one it was continued from
- start and end times, active time, the repository's address and the branch
- for each model request: its id, the model, the token counts, why it stopped, the service tier, the speed and the region
- for each tool or subagent used: its id, name and MCP server, its times and result (worked, failed or blocked), and the rule that blocked it
- when the conversation was compacted
- for a developer on a Claude plan: whether extra usage is on, its monthly limit, the amount used this month and the currency, read from Claude Code's own usage report when a session starts and ends

Starting a sign-in also sends the id of the Claude account, not its login. While Claude Code is used, the plugin also tells KAOP that the laptop is active, with the versions of the plugin and of Claude Code, how it is paid for and the latest extra usage reading.

This version does not send prompts, replies, commands, file contents or what a tool was given and answered.

This covers the plugin's session reports. KAOP's own tools, and the optional gateway route, send KAOP what you use them for.

## How it protects the connection

- Session reports and the sign-in go over HTTPS only, or to a KAOP that runs on the same laptop. KAOP's tools use the address in your settings, so give an HTTPS one.
- The KAOP sign-in is kept in the macOS Keychain or the Linux Secret Service, not in a file.
- The macOS programs are signed by Komodor and checked by Apple.
- User names and passwords (`user:password@`) in a repository's address are removed before it is sent. A secret written as part of the path is not, so do not keep one there.

## What it is not

The plugin applies your account's KAOP rules to MCP tools. It is built never to stop Claude Code: when it fails, is too slow or has not read the rules yet, the tool runs. Someone who controls their laptop can also turn the plugin off, for example by changing its files. A repository that the developer trusts can also run its own hooks and settings in Claude Code. Do not use it as your only protection for a sensitive system.
