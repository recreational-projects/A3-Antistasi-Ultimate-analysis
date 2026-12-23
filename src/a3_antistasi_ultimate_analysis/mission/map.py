"""Implements `Map`."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Self

from arma3_offline_map_lib.grad_meh import Metadata
from attrs import define, field
from attrs.validators import instance_of

if TYPE_CHECKING:
    from pathlib import Path

    from a3_antistasi_ultimate_analysis.mission.types_ import MappingNode

LOGGER = logging.getLogger(__name__)


@define(kw_only=True)
class Map:
    """Information about a map."""

    display_name: str | None = field(validator=instance_of(str | None))
    """
    Full name of map, generally as it appears in Steam app/workshop titles/text.

    From static reference data. `None` if not available."""
    url: str | None = field(validator=instance_of(str | None))
    """
    URL at which the map can be downloaded.

    From static reference data. `None` if not available."""
    author: str | None = field(validator=instance_of(str | None))
    """From grad_meh metadata data. `None` if not available."""

    @classmethod
    def from_data(
        cls, *, map_name: str, map_index: MappingNode, metadata_file: Path
    ) -> Self:
        """Create a `Map`."""
        try:
            index_lookup = map_index[map_name]
        except KeyError as err:
            err_msg = f"'{map_name}' missing from map index."
            raise ValueError(err_msg) from err

        try:
            metadata = Metadata.from_file(metadata_file)
            _author = metadata.author
        except FileNotFoundError:
            err_msg = f"No metadata for '{map_name}'."
            LOGGER.warning(err_msg)
            _author = None

        return cls(
            display_name=index_lookup.get("display_name"),
            url=index_lookup.get("url"),
            author=_author,
        )
