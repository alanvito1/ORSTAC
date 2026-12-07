# ORSTAC

Free Deriv Bot strategies you can read, grade, and test. About 3,350 community XML files, three hand-audited examples, and a read-only toolkit that shows how a bot changes its stake after a loss.

[![Stars](https://img.shields.io/github/stars/alanvito1/ORSTAC?style=social)](https://github.com/alanvito1/ORSTAC/stargazers)
[![License: MIT](https://img.shields.io/github/license/alanvito1/ORSTAC)](LICENSE)
[![ORSTAC Runner](https://img.shields.io/badge/ORSTAC%20Runner-test%20in%20the%20browser-6f42c1?style=for-the-badge)](https://bot.orstac.com/?utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=hero)

Nothing here promises profit. Synthetic indices have a house edge. Test on a demo account.

**Test a strategy in the browser** with [ORSTAC Runner](https://bot.orstac.com/?utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=hero). The Runner home is the stable start: you log in on Deriv's own page, ORSTAC never sees your password, and the first contracts run on a demo account.

**Need an account to load a bot?** [Open a free Deriv account](https://t.deriv.link?t=HBNVQ55CN68H&utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=demo) (a demo account with virtual funds is included). This is an affiliate link. ORSTAC may earn a commission at no extra cost to you.

**If this helps you study a strategy, [star the repo](https://github.com/alanvito1/ORSTAC/stargazers).** Stars help other people find it from GitHub search.

> **Risk warning.** Trading involves risk and you can lose your stake. Synthetic indices and other derivatives are not suitable for everyone. Nothing here is financial advice or a promise of profit. Test on a demo account. ORSTAC does not hold funds and does not trade for you. Trading services are provided by Deriv. Payouts on ORSTAC Runner include a 1% fee that supports the project.

## Find a strategy

Do not pick a file because it sits at the top of a folder. Folders in [`Bots_XML/`](Bots_XML/) are buckets by the first character of the filename.

1. Read the risk grade before the filename. The open-source auditor grades stake progression and whether the bot stops on its own.
2. Start with the [hand-audited examples](champions/README.md). Their grades are B, C, and D. None is grade A.
3. Use the [file index](docs/ROBOTS_INDEX.md) to look up a name. It is an index, not a ranking.
4. Grade a file yourself with the [ORSTAC Agent](orstac-agent/README.md) before you load it.

Grades:

| Grade | What the auditor found |
|---|---|
| **A** | No stake progression, and a session loss limit |
| **B** | Soft progression, or Soros (stake increases after a win) |
| **C** | Martingale-style progression, or no session loss limit |
| **D** | Martingale-style progression and no session loss limit |

ORSTAC does not recommend martingale. A grade describes the file. It is not a forecast.

## Test in the browser

[ORSTAC Runner](https://bot.orstac.com/?utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=runner) runs a strategy on your own Deriv account. Your password stays on Deriv. Your funds stay on Deriv. Start on a demo account.

The Runner home is always a valid start. On the same site:

- **Lab catalog.** Strategies that passed a fixed check: flat stake, a session stop, and a lower house edge, each with its Lab score. The catalog can be opened without logging in.
- **Lab check.** A read of the session before you start: how often a run hits the stop, and what the stake path costs. The check does not promise a result.
- **[Connect your AI](https://bot.orstac.com/connect?utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=connect).** An MCP server so your own assistant can draft a strategy and open it in the Runner.

If the logged-out catalog, the Lab check, or `/connect` is not published yet, use the [Runner home](https://bot.orstac.com/?utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=runner) and a demo account. The same links open those pages once they are up.

To load a file in Deriv Bot instead: download the XML, import it, check the stake and whether the bot stops by itself, and run it on a demo account. A Deriv account is required for that. [Open a free demo account](https://t.deriv.link?t=HBNVQ55CN68H&utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=demo) only when you are ready to load a file.

No strategy removes the house edge on synthetic indices. The Runner is there to show that cost.

## Audit a bot

The [ORSTAC Agent](orstac-agent/README.md) is read-only. It reports the market, the contract, how the stake changes after a loss, whether a session loss limit is present, and a grade from A to D. It also computes break-even win rate, position size, and the probability of a losing streak. It never places a trade and never asks for an API token.

Use it from the terminal, as a Python library, or as a local MCP server (`orstac-mcp`) for your own assistant. That local server audits and calculates. It is separate from [Connect your AI](https://bot.orstac.com/connect?utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=connect) on the Runner, which is how a drafted strategy is opened in the browser.

## What is in this repository

| Folder | Contents |
|---|---|
| [`Bots_XML/`](Bots_XML/) | Community Deriv Bot strategies in Blockly XML, grouped by the first character of the filename |
| [`champions/`](champions/) | Three hand-audited bots with strategy notes and grades B, C, and D |
| [`docs/`](docs/) | [File index](docs/ROBOTS_INDEX.md), plus PDFs and spreadsheets for study |
| [`orstac-agent/`](orstac-agent/) | Read-only Python toolkit and local MCP server |

Every strategy is readable Blockly logic. Read it before you run it.

## Contributing

Contributions are welcome: fixes, documentation, and new bots. See [CONTRIBUTING.md](CONTRIBUTING.md).

A new bot belongs in `Bots_XML/<first character>/`. In the pull request, name the timeframe, the market, the variables a person can change, and the strategy logic. Do not include third-party tokens. Do not claim a profit. Say whether you tested on a demo account. Open a [bot contribution issue](https://github.com/alanvito1/ORSTAC/issues/new/choose) if you want a checklist first.

## Links

- [ORSTAC Runner](https://bot.orstac.com/?utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=links) — test in the browser
- [Connect your AI](https://bot.orstac.com/connect?utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=connect) — MCP on the Runner
- [orstac.com](https://orstac.com/?utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=site)
- [File index](docs/ROBOTS_INDEX.md)
- [Telegram community](https://t.me/superbinarybots)
- [Open a free Deriv demo account](https://t.deriv.link?t=HBNVQ55CN68H&utm_source=github&utm_medium=readme&utm_campaign=orstac&utm_content=links) (affiliate link)
- [License](LICENSE)
