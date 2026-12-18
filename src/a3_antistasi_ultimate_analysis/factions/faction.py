"""Implements Rebel/Rival Faction."""

from dataclasses import dataclass
from typing import TYPE_CHECKING, Self

from .parser import get_faction_info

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
    """Return True if `path` is a Rebels faction SQF file."""
    return (
        _is_faction_file(path)
        and "_Reb_" in path.name
        and "Vehicle_Attributes" not in path.name
    )


def is_rivals_file(path: Path) -> bool:
    """Return True if `path` is a Rivals faction SQF file."""
    return _is_faction_file(path) and "_Riv_" in path.name


def summarise_factions(*, kind: str, factions: Collection[Faction]) -> list[str]:
    """Return a list of strings summarizing `factions`."""
    kind_label = kind.capitalize()
    strs = [f"\n{kind_label} factions:"]
    for i, faction in enumerate(sorted(factions, key=lambda f: f.name.casefold())):
        strs.append(f"[{i}] '{faction.name}': {faction}")

    return strs


def _is_faction_file(path: Path) -> bool:
    return path.is_file() and path.name.endswith(".sqf")
