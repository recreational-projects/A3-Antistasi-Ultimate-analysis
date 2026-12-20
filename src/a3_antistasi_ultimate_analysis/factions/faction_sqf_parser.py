"""
Parse a Rebels or Rivals `*.sqf` file.

Simple `pyparsing` custom parser.
"""

import logging
from pathlib import Path
from typing import Any

import pyparsing as pp

LOGGER = logging.getLogger(__name__)

_LBRACKET, _RBRACKET, _SEMICOLON, _COMMA, _EQ = map(pp.Suppress, "[];,=")
_QUOTED_STRING = pp.dblQuotedString().set_parse_action(pp.remove_quotes)
_KEY_VALUE_PAIR = _QUOTED_STRING + _COMMA + _QUOTED_STRING


def get_faction_info(filepath: Path) -> dict[str, Any]:
    """Parse a Rebels or Rivals `*.sqf` file."""
    with Path.open(filepath, encoding="utf8") as fp:
        data = fp.read()

    try:
        result = _parse(str_=data)
    except ValueError as err:
        err_msg = f"Failed to parse `{filepath}`."
        raise ValueError(err_msg) from err

    log_msg = f"Parsed {filepath}."
    LOGGER.info(log_msg)

    return result


def _parse(*, str_: str) -> dict[str, Any]:
    """Parse relevant contents of a `*.sqf` file."""
    parse_result = _KEY_VALUE_PAIR.search_string(str_)
    if not parse_result:
        err_msg = f"Failed to parse `{str_}`."
        raise ValueError(err_msg)

    return {pr[0]: pr[1] for pr in parse_result}
