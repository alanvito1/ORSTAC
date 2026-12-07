---
name: Contribute a bot
about: Add or document a Deriv Bot XML file
title: "Bot: "
labels: ""
assignees: ""
---

## File

- Path (must be `Bots_XML/<first character of the filename>/...xml`):
- New file, or an update to an existing file?

## What a reader needs

- Timeframe (for example 1 tick, 1 minute, 5 minutes):
- Market and symbol (for example Volatility 100 Index, R_100):
- Contract type:
- Variables a person can change (stake, stop, take-profit, and any others):
- Strategy, in a few sentences (what the blocks do before a purchase):

## Checks

- [ ] The XML is in the folder that matches the first character of the filename
- [ ] I did not paste tokens, API keys, or someone else's contact details
- [ ] The filename, comments, and this issue do not promise profit
- [ ] I am not asking anyone to deposit or to raise a stake after a loss
- [ ] Demo account: I tested it / I have not tested it yet (say which)
- [ ] If this adds or renames a file, `docs/ROBOTS_INDEX.md` should be updated in the same pull request

## Notes

Grade context, if you already ran `orstac-agent audit` (optional):
