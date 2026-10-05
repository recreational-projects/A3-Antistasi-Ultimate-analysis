"""Load all `Mission`s from JSON and generate the Markdown doc."""

from __future__ import annotations

import importlib.metadata
from operator import attrgetter
from pathlib import Path
from typing import TYPE_CHECKING

import attrs

from .mission.mission import Mission
from .mission.utils import pretty_iterable_of_str
from .output_processing.data_table import mission_table_md
from .output_processing.docs_includes import INTRO_MARKDOWN, OUTRO_MARKDOWN
from .static_data.map_index import MAP_INDEX
from .utils import (
    DATA_DIRPATH,
    DOC_DIRPATH,
    LOGGER,
    configure_logging,
    require_dir,
)

if TYPE_CHECKING:
    from collections.abc import Iterable, Sized

_OPTIONAL_FIELDS = {"disabled_towns", "waterports", "land_area"}
"""`Mission` fields that may be `None` without raising error."""


def main() -> None:
    """
    Script entry point.

    Generate the Markdown doc representing site content.
    """
    configure_logging()
    require_dir(DATA_DIRPATH)
    DOC_DIRPATH.mkdir(parents=True, exist_ok=True)
    project_version_ = _project_version()
    log_msg = f"Project version {project_version_}"
    LOGGER.info(log_msg)

    missions = _missions_from_json(DATA_DIRPATH)
    markdown_content = [
        INTRO_MARKDOWN,
        _total_missions_md(missions),
        mission_table_md(missions),
        OUTRO_MARKDOWN,
        _project_version_md(project_version_),
        _map_authors_md(missions),
    ]
    LOGGER.info("Generated Markdown.")

    doc_filepath = DOC_DIRPATH / "index.md"
    with Path.open(doc_filepath, "w", encoding="utf-8") as fp:
        fp.write("".join(markdown_content))

    log_msg = f"Markdown saved to {doc_filepath}."
    LOGGER.info(log_msg)


def _missions_from_json(path: Path) -> list[Mission]:
    """Load previously-exported `Missions` from `path`."""
    json_files = [p for p in list(path.iterdir()) if p.suffix == ".json"]
    log_msg = f"Found {len(json_files)} files in {path}."
    LOGGER.info(log_msg)

    missions = []
    for fp in json_files:
        map_name = fp.stem
        if MAP_INDEX[map_name].get("exclude"):
            log_msg = f"Excluded `{map_name}`."
            LOGGER.info(log_msg)
            continue

        missions.append(Mission.from_json_file(fp))

    log_msg = f"Loaded data for {len(missions)} missions."
    LOGGER.info(log_msg)

    required_fields = {
        field.name
        for field in attrs.fields(Mission)
        if field.name not in _OPTIONAL_FIELDS
    }
    for mission in missions:
        empty_fields = {f for f in required_fields if not getattr(mission, f)}
        if empty_fields:
            log_msg = f"{mission.map_name}: "
            log_msg += f"no {pretty_iterable_of_str(empty_fields)} value."
            LOGGER.error(log_msg)

    return sorted(missions, key=attrgetter("map_name"))


def _project_version() -> str:
    """Get project version."""
    return importlib.metadata.version("a3-antistasi-ultimate-analysis")


def _total_missions_md(missions: Sized) -> str:
    """Create Markdown total missions line."""
    return f"- {len(missions)} maps total, including season variants\n"


def _project_version_md(v: str) -> str:
    """Create Markdown project version line."""
    return f"\n- Version {v}\n\n"


def _map_authors_md(missions: Iterable[Mission]) -> str:
    texts = []
    for mission in sorted(missions, key=attrgetter("map.display_name")):
        map_name = mission.map.display_name or mission.map_name
        map_display_name = map_name.replace(" ", "&nbsp;")
        author = mission.map.author or "UNKNOWN AUTHOR"
        author_display_name = author.replace(" ", "&nbsp;")
        texts.append(f"***{map_display_name}***:&nbsp;{author_display_name}")

    return f"## Map authors\n\n {'. '.join(texts)} \n"


if __name__ == "__main__":
    main()
