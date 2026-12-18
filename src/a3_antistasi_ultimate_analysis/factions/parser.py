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

    log_msg = f"Parsed `{filepath}`."
    LOGGER.info(log_msg)
    if "Riv" in filepath.stem:
        return _parse(str_=data, extract_name_leader=True)

    return _parse(str_=data)


def _parse(*, str_: str, extract_name_leader: bool = False) -> dict[str, Any]:
    """Parse relevant contents of a `mapInfo.hpp` file."""
    parse_result = _KEY_VALUE_PAIR.search_string(str_)
    if not parse_result:
        err_msg = f"Failed to parse `{str_}`."
        raise ValueError(err_msg)

    result = {"name": parse_result[0][1]}
    if extract_name_leader:
        result["nameLeader"] = parse_result[1][1]

    return result
