"""Implements Rebel/Rival Faction."""

from dataclasses import dataclass
from typing import TYPE_CHECKING, Self

from .parser import get_faction_info

if TYPE_CHECKING:
    from pathlib import Path


@dataclass(kw_only=True)
class Faction:
    """Rebel/Rival faction."""

    template: str
    file_path: Path
    name: str
    nameLeader: str = ""  # noqa: N815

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
