from pathlib import Path

import pytest

from orstac_agent.cli import main
from orstac_agent.explain import DEMO_URL, RUNNER_URL, explain_audit, explain_file
from orstac_agent.xml_audit import audit_xml

REPO = Path(__file__).resolve().parents[2]
CHAMPIONS = REPO / "champions"


def _bot(after_purchase: str) -> str:
    return f"""<xml xmlns="http://www.w3.org/1999/xhtml">
  <variables><variable id="a">Initial Amount</variable><variable id="b">Stop Loss</variable></variables>
  <block type="trade" id="t">
    <field name="MARKET_LIST">synthetic_index</field>
    <field name="SYMBOL_LIST">R_100</field>
    <field name="TRADETYPECAT_LIST">callput</field>
    <field name="TRADETYPE_LIST">risefall</field>
    <statement name="SUBMARKET">
      <block type="tradeOptions" id="o">
        <field name="DURATIONTYPE_LIST">t</field>
        <value name="DURATION"><block type="math_number"><field name="NUM">5</field></block></value>
        <value name="AMOUNT"><block type="math_number"><field name="NUM">1</field></block></value>
      </block>
    </statement>
  </block>
  <block type="after_purchase" id="ap"><statement name="AFTERPURCHASE_STACK">{after_purchase}</statement></block>
</xml>"""


STOP = """
<block type="logic_compare"><field name="OP">LTE</field>
  <value name="A"><block type="total_profit"></block></value>
  <value name="B"><block type="math_single"><field name="OP">NEG</field>
    <value name="NUM"><block type="variables_get"><field name="VAR" id="b">Stop Loss</field></block></value></block></value>
</block>"""

DOUBLE = """
<block type="variables_set"><field name="VAR" id="a">Initial Amount</field>
  <value name="VALUE"><block type="math_arithmetic"><field name="OP">MULTIPLY</field>
    <value name="A"><block type="variables_get"><field name="VAR" id="a">Initial Amount</field></block></value>
    <value name="B"><block type="math_number"><field name="NUM">2</field></block></value>
  </block></value>
</block>"""


def _assert_common_boundaries(text: str) -> None:
    lowered = text.lower()
    assert "is this bot safe?" in lowered
    assert "not a safety certificate" in lowered
    assert "do not deposit" in lowered
    assert "demo account" in lowered
    assert RUNNER_URL in text
    assert DEMO_URL in text
    assert "promise of profit" in lowered
    assert "guaranteed" not in lowered
    assert "you will profit" not in lowered
    assert "you will win" not in lowered
    assert "safe to trade" not in lowered
    assert "safe to run" not in lowered
    for banned in ("localhost", "/agent/", "/home/", "sao_paulo", "brazil"):
        assert banned not in lowered


def test_grade_a_is_plain_and_does_not_promise_profit():
    text = explain_audit(audit_xml(_bot(STOP), file="flat.xml"))
    _assert_common_boundaries(text)
    assert "Grade A." in text
    assert "File: flat.xml" in text
    assert "Volatility 100 Index (R_100)" in text
    assert "5 ticks" in text
    assert "Starting stake found in the file: 1." in text


def test_grade_d_names_growth_and_missing_stop():
    text = explain_audit(audit_xml(_bot(DOUBLE)))
    _assert_common_boundaries(text)
    assert "Grade D." in text
    assert "about 2" in text
    assert "No session loss limit was found." in text
    assert "ORSTAC does not recommend this." in text


def test_unreadable_file_is_not_a_pass():
    text = explain_audit(audit_xml("<xml><block"))
    _assert_common_boundaries(text)
    assert "could not be read" in text.lower()
    assert "missing grade is not a pass" in text.lower()
    assert "Grade A" not in text
    assert "Grade D" not in text


@pytest.mark.skipif(not CHAMPIONS.exists(), reason="repository champions not available")
def test_champions_reports_match_known_grades():
    rise = explain_file(CHAMPIONS / "Rise-Fall - Consistent - Trends.xml")
    assert "Grade D." in rise
    assert "about 2.071" in rise
    assert "No session loss limit was found." in rise
    safe = explain_file(CHAMPIONS / "safe profit pro.xml")
    assert "Grade C." in safe
    assert "about 2.203" in safe
    assert "A session loss limit was found." in safe
    assert "ORSTAC does not recommend this pattern." in safe
    candle = explain_file(CHAMPIONS / "Candlestick v2.xml")
    assert "Grade B." in candle
    assert "Soros" in candle
    assert "A session loss limit was found." in candle
    assert "Volatility 10 Index (R_10)" in candle
    assert "1 minute" in candle


def test_cli_explain_prints_the_grade(capsys, tmp_path):
    path = tmp_path / "flat.xml"
    path.write_text(_bot(STOP), encoding="utf-8")
    main(["explain", str(path)])
    out = capsys.readouterr().out
    assert "Grade A." in out
    assert "bot.orstac.com" in out
    assert "{" not in out.split("What to do next")[0]
