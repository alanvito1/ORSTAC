# Contributing to ORSTAC

We are excited that you want to contribute to the ORSTAC community! Our mission is to build the most comprehensive and transparent collection of open-source trading bots.

## How to Contribute

When contributing new XML bots or modifying existing ones, please follow these guidelines to ensure the community can understand and use your contribution effectively.

### Bot Documentation Requirements

For every bot you submit or update, please provide the following information:

1.  **Operation Timeframe**: What is the recommended timeframe for this bot? (e.g., 1-tick, 1-minute, 5-minutes).
2.  **Market Configuration**: Which market is this bot configured for? (e.g., Volatility 100 (1s) Index, Forex EUR/USD, etc.).
3.  **Configurable Variables**: List the variables that a person can change (for example stake, stop loss, and take profit).
4.  **Strategy Details**: A brief explanation of the logic behind the bot.
5.  **What you tested**: The settings you tried on a demo account, and how large the sample was. Do not describe them as a best or profitable setup.

### Reading a bot with an assistant

An assistant can help you describe the blocks. It cannot promise a result. Run `orstac-agent explain` on the file and paste the grade in the pull request. See the [AI contributing guide](AI_CONTRIBUTING.md). ORSTAC does not recommend raising the stake after a loss.

## Submission Process

1.  **Fork** the repository.
2.  **Create a branch** for your feature or fix.
3.  **Add your bot** to the appropriate folder in `Bots_XML/`.
4.  **Update the documentation** (if applicable).
5.  **Submit a Pull Request** with a clear description of your changes.

Thank you for being part of the future of trading!
