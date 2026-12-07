# Bot files

About 3,350 Deriv Bot XML files. Each folder is the first character of the filename (`0-9`, `A`–`Z`, and a few other characters). The folder order is not a ranking.

Read the risk grade before you download a file. Test on a demo account. Nothing in this folder promises profit.

[Test in ORSTAC Runner](https://bot.orstac.com/?utm_source=github&utm_medium=folder&utm_campaign=orstac&utm_content=bots-folder) · [Open a free Deriv demo account](https://t.deriv.link?t=HBNVQ55CN68H&utm_source=github&utm_medium=folder&utm_campaign=orstac&utm_content=demo) · [Hand-audited examples](../champions/README.md) · [File index](../docs/ROBOTS_INDEX.md)

The [Runner](https://bot.orstac.com/?utm_source=github&utm_medium=folder&utm_campaign=orstac&utm_content=bots-folder) is the browser place to test a strategy on your own Deriv account. The home page is the stable start (demo first; ORSTAC never sees your password). The same site includes a Lab catalog you can open without logging in, a Lab check you can read before a session, and [Connect your AI](https://bot.orstac.com/connect?utm_source=github&utm_medium=folder&utm_campaign=orstac&utm_content=connect) (an MCP server so your own assistant can draft a strategy and open it in the Runner). If one of those paths is not published yet, use the Runner home.

## Risk grades

The [ORSTAC Agent](../orstac-agent/README.md) grades a file from its blocks. It does not run the bot.

| Grade | What it means |
|---|---|
| **A** | No stake progression, and a session loss limit |
| **B** | Soft progression, or Soros (the stake increases after a win) |
| **C** | Martingale-style progression, or no session loss limit |
| **D** | Martingale-style progression and no session loss limit |

ORSTAC does not recommend martingale. A grade is a description of the file, not a forecast. Most files in this tree raise the stake after a loss. Start from grade and from the [hand-audited examples](../champions/README.md) (grades B, C, and D — none is grade A), not from the first name in a folder.

## Test on a demo account

1. [Open a free Deriv account](https://t.deriv.link?t=HBNVQ55CN68H&utm_source=github&utm_medium=folder&utm_campaign=orstac&utm_content=demo) if you do not have one. A demo account with virtual funds is included. This is an affiliate link; ORSTAC may earn a commission at no extra cost to you.
2. In Deriv Bot, import the XML, then check the stake, the stop, and the take-profit before you press Run.
3. Run on the **demo** account. Watch the stake after a loss and whether the bot stops by itself.
4. Or open the file in [ORSTAC Runner](https://bot.orstac.com/?utm_source=github&utm_medium=folder&utm_campaign=orstac&utm_content=bots-folder) and read the Lab check before a session. Stay on the demo account.

Do not deposit in order to try a file. The demo account is enough to see how the stake moves.

> **Risk warning.** Trading involves risk and you can lose your stake. Nothing here is financial advice or a promise of profit. ORSTAC does not hold funds and does not trade for you. Services are provided by Deriv. Payouts on ORSTAC Runner include a 1% fee that supports the project.
