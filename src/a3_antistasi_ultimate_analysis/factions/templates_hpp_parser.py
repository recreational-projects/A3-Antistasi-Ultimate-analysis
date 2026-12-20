"""Parse a template's `templates.hpp` file with `cxxheaderparser`."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import TYPE_CHECKING, Self

from cxxheaderparser.simple import parse_string

if TYPE_CHECKING:
    from pathlib import Path

    from cxxheaderparser.simple import ClassScope

LOGGER = logging.getLogger(__name__)


@dataclass(kw_only=True)
class FactionData:
    """Data from a template's `templates.hpp` file."""

    file_name: str
    name: str
    side: str

    @classmethod
    def from_file(cls, filepath: Path) -> list[Self]:
        """Parse a `mapInfo.hpp` file."""
        with filepath.open() as fp:
            data = fp.read()

        log_msg = f"Parsing `{filepath}`."
        LOGGER.debug(log_msg)
        return cls._from_str(data)

    @classmethod
    def _from_str(cls, str_: str) -> list[Self]:
        """Parse str of file contents."""
        parsed_data = parse_string(str_)
        return [
            cls(
                file_name=_get_value(class_scope=class_scope, field_name="file"),
                name=_get_value(class_scope=class_scope, field_name="name"),
                side=_get_value(class_scope=class_scope, field_name="side"),
            )
            for class_scope in parsed_data.namespace.classes
        ]


def _get_value(*, class_scope: ClassScope, field_name: str) -> str:
    """Get value."""
    value = _field_lookup(field_name=field_name, class_scope=class_scope)
    return _unquote(str(value))


def _field_lookup(*, field_name: str, class_scope: ClassScope) -> str | None:
    """Get field by name."""
    for field in class_scope.fields:
        t = field.type
        if (
            hasattr(t, "typename")
            and hasattr(t.typename.segments[0], "name")
            and t.typename.segments[0].name == field_name
        ):
            if field.value is None:
                err_msg = f"'{field_name}' field has no value."
                raise ValueError(err_msg)

            return field.value.tokens[0].value

    err_msg = f"Can't find '{field_name}' field."
    raise ValueError(err_msg)


def _unquote(value: str) -> str:
    """Remove double quotes from a string."""
    return value.strip('"')
