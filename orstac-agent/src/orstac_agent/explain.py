"""Plain-language safety report for one Deriv Bot XML file.

The grade describes the file. It is not a forecast and not a certificate that money is safe.
"""

from __future__ import annotations

import re
from pathlib import Path

from .xml_audit import BotAudit, audit_file, audit_xml

RUNNER_URL = (
    "https://bot.orstac.com/?utm_source=github&utm_medium=agent&utm_campaign=orstac&utm_content=explain"
)
DEMO_URL = (
    "https://t.deriv.link?t=HBNVQ55CN68H&utm_source=github&utm_medium=agent"
    "&utm_campaign=orstac&utm_content=demo"
)

_TRADE_TYPES = {
    "risefall": "Rise/Fall",
    "higherlower": "Higher/Lower",
    "overunder": "Over/Under",
    "matchesdiffers": "Matches/Differs",
    "evenodd": "Even/Odd",
    "callput": "Rise/Fall",
    "touchnotouch": "Touch/No Touch",
    "staysinout": "Stays In/Goes Out",
    "asians": "Asians",
    "reset": "Reset Call/Put",
}
_MARKETS = {
    "synthetic_index": "synthetic indices",
    "volidx": "synthetic indices",
    "forex": "forex",
    "cryptocurrency": "cryptocurrencies",
    "indices": "stock indices",
    "commodities": "commodities",
}
_SYMBOLS = {
    "R_10": "Volatility 10 Index",
    "R_25": "Volatility 25 Index",
    "R_50": "Volatility 50 Index",
    "R_75": "Volatility 75 Index",
    "R_100": "Volatility 100 Index",
    "frxEURUSD": "EUR/USD",
}
_DURATION = {
    "t": ("tick", "ticks"),
    "s": ("second", "seconds"),
    "m": ("minute", "minutes"),
    "h": ("hour", "hours"),
    "d": ("day", "days"),
}
_SIDES = {
    "CALL": "Rise (CALL)",
    "PUT": "Fall (PUT)",
}


def explain_xml(xml_text: str, file: str = "") -> str:
    return explain_audit(audit_xml(xml_text, file=file))


def explain_file(path: str | Path) -> str:
    return explain_audit(audit_file(path))


def explain_audit(audit: BotAudit) -> str:
    if not audit.parsed:
        sections = [_header(audit), _unreadable(audit), _next_steps()]
    else:
        sections = [
            _header(audit),
            _short_answer(audit),
            _what_it_trades(audit),
            _stake(audit),
            _stops(audit),
            _grade_key(audit),
            _limits(),
            _next_steps(),
        ]
    return "\n\n".join(sections) + "\n"


def _header(audit: BotAudit) -> str:
    name = audit.file.strip() if audit.file else "(pasted XML, no file name)"
    return "\n".join([
        "Is this bot safe?",
        "",
        "A grade is not a safety certificate. You can still lose the stake.",
        "",
        f"File: {name}",
    ])


def _unreadable(audit: BotAudit) -> str:
    reason = audit.error or "The file is not a Deriv Bot XML."
    return "\n".join([
        "Short answer",
        "This file could not be read as a Deriv Bot, so it has no grade. A missing grade is not a pass.",
        "",
        f"Reason: {reason}",
    ])


def _short_answer(audit: BotAudit) -> str:
    grade = audit.risk_grade
    if grade == "A":
        body = (
            "Grade A. In the blocks this check could read, the stake does not grow after a loss, "
            "and a session loss limit is present. That is the calmer pattern this check looks for. "
            "It is not a forecast, and it is not a promise of profit."
        )
    elif grade == "B" and audit.progression == "soros":
        body = (
            "Grade B. After a win, winnings are added back into the stake, and a session loss limit "
            "is present. ORSTAC does not recommend raising the stake after a loss. "
            "This is not a forecast."
        )
    elif grade == "B":
        body = (
            "Grade B. After a loss the stake grows by a small factor, and a session loss limit is present. "
            "ORSTAC does not recommend raising the stake after a loss. This is not a forecast."
        )
    elif grade == "D":
        body = (
            "Grade D. The stake grows after a loss, and no session loss limit was found. "
            "A short run of losses can use a large part of the balance, and the bot may not stop by itself. "
            "ORSTAC does not recommend this pattern. This is not a forecast."
        )
    elif audit.progression == "martingale":
        body = (
            "Grade C. The stake grows after a loss, and a session loss limit was found. "
            "The stop can end a session. It does not remove the growth. "
            "ORSTAC does not recommend this pattern. This is not a forecast."
        )
    else:
        body = (
            "Grade C. No martingale-style growth was found, but no session loss limit was found either. "
            "The bot may keep running after losses. This is not a forecast."
        )
    return "Short answer\n" + body


def _what_it_trades(audit: BotAudit) -> str:
    lines = ["What it trades"]
    trade = _TRADE_TYPES.get(audit.trade_type or "", audit.trade_type)
    symbol = _symbol_name(audit.symbol)
    market = _MARKETS.get(audit.market or "", None)
    if market is None and audit.market:
        market = audit.market.replace("_", " ")
    duration = _duration_phrase(audit.duration, audit.duration_unit)
    if not any((trade, symbol, market, duration)):
        lines.append("The market and the contract were not found in the file.")
    else:
        sentence = "It is set up for"
        sentence += f" {trade}" if trade else " a contract"
        if symbol:
            sentence += f" on {symbol}"
        if market:
            sentence += f", in {market}"
        if duration:
            sentence += f", for {duration}"
        lines.append(sentence + ".")
    side = _SIDES.get(audit.contract_side or "", None)
    if side:
        lines.append(f"The purchase block is set to {side}.")
    elif audit.contract_side:
        lines.append(f"The purchase block is set to {audit.contract_side}.")
    if audit.indicators:
        lines.append("Indicators named in the blocks: " + ", ".join(audit.indicators) + ".")
        if _is_synthetic(audit):
            lines.append(
                "On a synthetic index the price comes from a random number generator. "
                "An indicator does not change the chance that the contract wins. The payout still has a house edge."
            )
    if audit.initial_stake is not None:
        lines.append(f"Starting stake found in the file: {audit.initial_stake:g}.")
    else:
        lines.append("A starting stake was not found in the file. It may be typed when the bot starts.")
    if audit.asks_user_input:
        lines.append(
            "The file asks for values when it starts. The grade describes the blocks, not the numbers you type."
        )
    return "\n".join(lines)


def _stake(audit: BotAudit) -> str:
    lines = ["How the stake changes"]
    factor = _fmt_factor(audit.progression_multiplier)
    if audit.progression == "none":
        lines.append("The blocks this check could read do not raise the stake after a loss.")
    elif audit.progression == "soft":
        amount = f"about {factor}" if factor else "a factor below 1.5"
        lines.append(
            f"After a loss the stake is multiplied by {amount}. "
            "The next stake is still larger, so losses compound. "
            "ORSTAC does not recommend raising the stake after a loss."
        )
    elif audit.progression == "martingale":
        if factor:
            growth = f"After a loss the stake is multiplied by about {factor}."
        else:
            growth = (
                "After a loss the stake is multiplied by a factor that is chosen when the bot starts. "
                "This check treats that as martingale-style growth."
            )
        lines.append(
            growth + " A short run of losses can use a large part of the balance. "
            "ORSTAC does not recommend this."
        )
    elif audit.progression == "soros":
        lines.append(
            "After a win, the file adds winnings back into the stake. That pattern is called Soros. "
            "It is not martingale. ORSTAC does not recommend raising the stake after a loss. "
            "Keep a cap on how much of a win goes into the next stake."
        )
    else:
        lines.append(f"Stake pattern found: {audit.progression}.")
    return "\n".join(lines)


def _stops(audit: BotAudit) -> str:
    lines = ["Does it stop by itself?"]
    if audit.has_loss_limit:
        lines.append(
            "A session loss limit was found. The file compares the session result with a loss value "
            "and can stop itself. Check that number before you run anything. "
            "A limit that only looks at the last contract would not count as this."
        )
    else:
        lines.append(
            "No session loss limit was found. The bot may keep going after losses. "
            "A limit that only looks at the last contract does not count as a session stop."
        )
    if audit.has_profit_target:
        lines.append("A profit target was found. A target is not a session stop, and it is not a forecast.")
    else:
        lines.append("No profit target was found.")
    return "\n".join(lines)


def _grade_key(audit: BotAudit) -> str:
    return "\n".join([
        "What the grade means",
        f"This file is grade {audit.risk_grade}.",
        "A: the stake does not grow after a loss, and a session loss limit is present.",
        "B: the stake changes after a result (a small increase after a loss, or Soros), and a session loss limit is present.",
        "C: the stake grows after a loss and a session loss limit is present, or no session loss limit was found and the growth is not martingale-style.",
        "D: the stake grows after a loss, and no session loss limit was found.",
        "The grade describes the file. It is not a score for profit.",
    ])


def _limits() -> str:
    return "\n".join([
        "What this check cannot see",
        "It reads the XML. It does not run the bot, it does not place a trade, and it does not ask for an API token. "
        "It can miss a stop written in an unusual way. It can flag growth that a later block cancels. "
        "Read the blocks before you trust the grade.",
    ])


def _next_steps() -> str:
    return "\n".join([
        "What to do next",
        "Test on a demo account before any real stake. Do not deposit in order to try this file. "
        "The demo account is enough to see how the stake moves.",
        "",
        "Open the strategy in the browser with ORSTAC Runner. The first contracts stay on a demo account, "
        "and you sign in on Deriv's own page. ORSTAC never sees your password:",
        RUNNER_URL,
        "",
        "Need an account to load a bot? A free Deriv account includes a demo account with virtual funds:",
        DEMO_URL,
        "ORSTAC may earn a commission if you open an account through this link, at no extra cost to you. "
        "Trading services are provided by Deriv.",
        "",
        "Nothing here is financial advice or a promise of profit. You can lose the stake.",
    ])


def _fmt_factor(value: float | None) -> str | None:
    if value is None:
        return None
    rounded = round(float(value), 3)
    return f"{rounded:.3f}".rstrip("0").rstrip(".")


def _duration_phrase(value: float | None, unit: str | None) -> str | None:
    if value is None:
        return None
    shown = f"{value:g}"
    pair = _DURATION.get(unit or "")
    if pair is None:
        suffix = unit or "units"
        return f"{shown} {suffix}"
    word = pair[0] if value == 1 else pair[1]
    return f"{shown} {word}"


def _symbol_name(symbol: str | None) -> str | None:
    if not symbol:
        return None
    if symbol in _SYMBOLS:
        return f"{_SYMBOLS[symbol]} ({symbol})"
    one_second = re.fullmatch(r"1HZ(\d+)V", symbol)
    if one_second:
        return f"Volatility {one_second.group(1)} (1s) Index ({symbol})"
    volatility = re.fullmatch(r"R_(\d+)", symbol)
    if volatility:
        return f"Volatility {volatility.group(1)} Index ({symbol})"
    return symbol


def _is_synthetic(audit: BotAudit) -> bool:
    if audit.market in {"synthetic_index", "volidx"}:
        return True
    symbol = audit.symbol or ""
    return symbol.startswith("R_") or symbol.startswith("1HZ")
