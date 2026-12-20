"""Implements Rebel/Rival Faction."""

from dataclasses import dataclass
from typing import TYPE_CHECKING, Self

from .faction_sqf_parser import get_faction_info

if TYPE_CHECKING:
    from collections.abc import Collection
    from pathlib import Path


@dataclass(kw_only=True)
class Faction:
    """Rebel/Rival faction."""

    template: str
    file_path: Path
    name: str
    nameLeader: str = ""  # noqa: N815

    def __str__(self) -> str:
        return (
            f"{self.__class__.__name__}["
            f"template='{self.template}', "
            f"file_stem='{self.file_path.stem}', "
            f"name='{self.name}', "
            f"leader='{self.nameLeader}'"
            f"]"
        )

    @property
    def full_name(self) -> str:
        """
        Attempt to derive the name as shown in Factions dialog.

        TODO: read  from `templates.hpp`.
        """
        if self.template == "Vanilla":
            return f"[VANILLA] {self.name}"

        return f"{self.template} {self.name}"

    @classmethod
    def from_file(cls, *, path: Path, template: str) -> Self:
        """Return a Faction instance from `path`."""
        faction_info = get_faction_info(path)
        return cls(
            template=template,
            file_path=path,
            name=faction_info["name"],
            nameLeader=faction_info.get("nameLeader", ""),
        )


def is_rebels_file(path: Path) -> bool:
    """Return True if `path` is a Rebels faction file."""
    if "Vehicle_Attributes" in path.name:
        return False

    split = path.name.split("_")
    return _is_faction_file(path) and split[1].lower() in {"reb", "fia"}


def is_rivals_file(path: Path) -> bool:
    """Return True if `path` is a Rivals faction file."""
    split = path.name.split("_")
    return _is_faction_file(path) and split[1].lower() in {"riv", "sdk"}


def is_ai_file(path: Path) -> bool:
    """Return True if `path` is an AI faction file."""
    split = path.name.split("_")
    return _is_faction_file(path) and split[1].lower() in {"ai", "inv", "occ"}


def _is_faction_file(path: Path) -> bool:
    """Return True if `path` is a faction file."""
    return len(path.name.split("_")) >= 2  # noqa: PLR2004


def summarise_factions(*, kind: str, factions: Collection[Faction]) -> list[str]:
    """Return a list of strings summarizing `factions`."""
    kind_label = kind.capitalize()
    strs = [f"\n{kind_label} factions:"]
    for i, faction in enumerate(sorted(factions, key=lambda f: f.name.casefold())):
        strs.append(f"[{i}] '{faction.name}': {faction}")

    return strs


def sqf_files_in_dir(path: Path) -> list[Path]:
    """Return a list of relevant files in `path`."""
    return [p for p in path.iterdir() if p.is_file() and p.name.endswith(".sqf")]
