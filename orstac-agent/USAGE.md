# Is this bot safe?

The ORSTAC Agent reads a Deriv Bot XML file and answers in plain language. The answer is a grade from A to D. The grade describes two things: whether the stake grows after a loss, and whether the bot can stop itself on a session loss.

A grade is not a safety certificate. You can still lose the stake. It is not a forecast, and it is not a promise of profit.

The check does not run the bot, does not place a trade, and does not ask for an API token.

## Install

You need Python 3.10 or newer.

```bash
cd orstac-agent
pip install -e ".[mcp]"
```

## Ask the question

From the `orstac-agent` folder, point the command at an XML file. Quote the path when the name has spaces.

```bash
orstac-agent explain "../champions/Rise-Fall - Consistent - Trends.xml"
```

You can pass more than one file. Each file gets its own report.

`orstac-agent audit` is the same check as JSON, for scripts. Use `explain` when a person will read the answer.

## What the grades mean

| Grade | What the check found |
|---|---|
| A | The stake does not grow after a loss, and a session loss limit is present |
| B | The stake changes after a result (a small increase after a loss, or Soros), and a session loss limit is present |
| C | The stake grows after a loss and a session loss limit is present, or no session loss limit was found and the growth is not martingale-style |
| D | The stake grows after a loss, and no session loss limit was found |

ORSTAC does not recommend raising the stake after a loss. A grade describes the file. Most files in this repository are C or D.

The check can miss a stop written in an unusual way, and it can flag growth that a later block cancels. Read the blocks before you trust a grade.

## Example

This is the real report for `champions/Rise-Fall - Consistent - Trends.xml`, run on 7 December 2026:

```text
Is this bot safe?

A grade is not a safety certificate. You can still lose the stake.

File: ../champions/Rise-Fall - Consistent - Trends.xml

Short answer
Grade D. The stake grows after a loss, and no session loss limit was found. A short run of losses can use a large part of the balance, and the bot may not stop by itself. ORSTAC does not recommend this pattern. This is not a forecast.

What it trades
It is set up for Rise/Fall on Volatility 50 Index (R_50), in synthetic indices, for 30 seconds.
The purchase block is set to Rise (CALL).
Starting stake found in the file: 0.7.

How the stake changes
After a loss the stake is multiplied by about 2.071. A short run of losses can use a large part of the balance. ORSTAC does not recommend this.

Does it stop by itself?
No session loss limit was found. The bot may keep going after losses. A limit that only looks at the last contract does not count as a session stop.
A profit target was found. A target is not a session stop, and it is not a forecast.

What the grade means
This file is grade D.
A: the stake does not grow after a loss, and a session loss limit is present.
B: the stake changes after a result (a small increase after a loss, or Soros), and a session loss limit is present.
C: the stake grows after a loss and a session loss limit is present, or no session loss limit was found and the growth is not martingale-style.
D: the stake grows after a loss, and no session loss limit was found.
The grade describes the file. It is not a score for profit.

What this check cannot see
It reads the XML. It does not run the bot, it does not place a trade, and it does not ask for an API token. It can miss a stop written in an unusual way. It can flag growth that a later block cancels. Read the blocks before you trust the grade.

What to do next
Test on a demo account before any real stake. Do not deposit in order to try this file. The demo account is enough to see how the stake moves.

Open the strategy in the browser with ORSTAC Runner. The first contracts stay on a demo account, and you sign in on Deriv's own page. ORSTAC never sees your password:
https://bot.orstac.com/?utm_source=github&utm_medium=agent&utm_campaign=orstac&utm_content=explain

Need an account to load a bot? A free Deriv account includes a demo account with virtual funds:
https://t.deriv.link?t=HBNVQ55CN68H&utm_source=github&utm_medium=agent&utm_campaign=orstac&utm_content=demo
ORSTAC may earn a commission if you open an account through this link, at no extra cost to you. Trading services are provided by Deriv.

Nothing here is financial advice or a promise of profit. You can lose the stake.
```

## From an AI assistant

`orstac-mcp` speaks the same check over MCP, on your own computer. It does not trade.

```json
{
  "mcpServers": {
    "orstac": { "command": "orstac-mcp" }
  }
}
```

Ask the assistant: "Is this bot safe?" and give it the file. The tools are `explain_repository_bot` (a path inside this repository) and `explain_bot_xml` (the XML text). The assistant should repeat the report, including a grade D, and should not promise profit.

## What this is not

There is no hosted chat agent in this repository. An earlier n8n project was removed because the workflow files do not run. Notes in `knowledge/` are reference notes, not a live assistant.

A Telegram command is not part of this tool. Paste a report into a chat yourself if you want to share it.

## Try the file on a demo account

After you have read the grade, test in the browser. Do not deposit in order to try a file.

- [ORSTAC Runner](https://bot.orstac.com/?utm_source=github&utm_medium=agent&utm_campaign=orstac&utm_content=explain) starts on a demo account. You sign in on Deriv's own page.
- [Open a free Deriv account](https://t.deriv.link?t=HBNVQ55CN68H&utm_source=github&utm_medium=agent&utm_campaign=orstac&utm_content=demo) if you need one. A demo account with virtual funds is included. This is an affiliate link. ORSTAC may earn a commission at no extra cost to you.

> **Risk warning.** Trading involves risk and you can lose your stake. Nothing here is financial advice or a promise of profit. ORSTAC does not hold funds and does not trade for you. Services are provided by Deriv.
