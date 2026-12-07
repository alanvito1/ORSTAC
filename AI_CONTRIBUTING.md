# Using an AI assistant on ORSTAC

An assistant can help you read a Deriv Bot XML file, describe its blocks, and draft the notes a pull request needs. It cannot tell you that a bot will make money.

## Before you trust an answer

1. Run the plain-language check and read the grade yourself:

   ```bash
   cd orstac-agent
   pip install -e .
   orstac-agent explain "../path/to/bot.xml"
   ```

   See [orstac-agent/USAGE.md](orstac-agent/USAGE.md). Grade A is the calmer pattern this check looks for: the stake does not grow after a loss, and a session loss limit is present. It is still not a promise of profit.

2. If you use the local MCP server (`orstac-mcp`), ask "Is this bot safe?" and keep the report it returns. Do not ask the assistant to soften a grade D.

3. ORSTAC does not recommend raising the stake after a loss. Do not ask an assistant to find a martingale multiplier, a "perfect" stake progression, or a setup that promises profit.

## What to put in the pull request

- The assistant you used, in one line.
- The grade from `orstac-agent explain`, if you ran it.
- Timeframe, market, the variables a person can change, and what the blocks do before a purchase.
- Whether you tested on a demo account. Say so if you have not.

Do not paste API tokens, and do not paste someone else's tokens out of an existing bot.

## Where to test

Read the grade first. Then test on a demo account. Do not deposit in order to try a file.

- [ORSTAC Runner](https://bot.orstac.com/?utm_source=github&utm_medium=agent&utm_campaign=orstac&utm_content=explain) opens in the browser and starts on a demo account.
- [Open a free Deriv demo account](https://t.deriv.link?t=HBNVQ55CN68H&utm_source=github&utm_medium=agent&utm_campaign=orstac&utm_content=demo) (affiliate link; ORSTAC may earn a commission at no extra cost to you). A demo account with virtual funds is included.

> **Risk warning.** Trading involves risk and you can lose your stake. Nothing here is financial advice or a promise of profit. ORSTAC does not hold funds and does not trade for you.
