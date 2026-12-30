# KAOP plugin

KAOP is Komodor's platform for running and governing AI agents. This plugin connects Claude Code and Codex to it.

This repository holds the released plugin only. Komodor publishes every version here, and Claude Code installs and updates it from here.

## Set it up for your company

For the owner or admin of a KAOP account: follow [the setup guide](docs/setup.md). You send one text to your developers' laptops, and Claude Code installs the plugin on each of them. Each developer then signs in to KAOP once, in the browser.

macOS and Linux are supported. On Windows, sessions are not reported yet.

## Install the plugin

For one laptop, in a terminal:

```sh
claude plugin marketplace add komodorio/kaop-plugin
claude plugin install kaop@komodor
```

Start a new session, run `/mcp` and sign in to the `kaop` server. Then ask “What can I set up in KAOP?” or “Improve my agent”.

## Use KAOP from Codex

```sh
codex plugin marketplace add komodorio/kaop-plugin
codex plugin add kaop@komodor
codex mcp login kaop
```

Codex gets KAOP's tools and skills. KAOP does not see Codex sessions, usage or cost.

## What it sends

See [Security](SECURITY.md).

## Licence

[Apache 2.0](LICENSE). The licences of the libraries inside the programs are in [THIRD_PARTY_NOTICES.txt](plugins/kaop/program/THIRD_PARTY_NOTICES.txt).
