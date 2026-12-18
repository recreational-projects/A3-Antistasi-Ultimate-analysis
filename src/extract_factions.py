"""WIP."""

from pathlib import Path
from typing import TYPE_CHECKING

from a3_antistasi_ultimate_analysis.factions.faction import Faction

if TYPE_CHECKING:
    from collections.abc import Collection


def main() -> None:
    """Script entry point."""
    templates_path = Path(
        "../../../code-rp/A3-Antistasi-Ultimate/A3A/addons/core/Templates/Templates"
    )
    rebels_factions: list[Faction] = []
    rivals_factions: list[Faction] = []

    for path_ in templates_path.iterdir():
        if path_.is_dir() and not path_.name.startswith("#"):
            template_dir = path_
            print(f"{template_dir.stem}")
            for path in template_dir.iterdir():
                if _is_rivals_file(path):
                    target = rivals_factions

                elif _is_rebels_file(path):
                    target = rebels_factions

                else:
                    continue

                target.append(Faction.from_file(path=path, template=template_dir.name))
                print(f"+ {path.stem}")

    print("\n".join(_summarise_factions(kind="rebels", factions=rebels_factions)))
    print("\n".join(_summarise_factions(kind="rivals", factions=rivals_factions)))


def _is_rebels_file(path: Path) -> bool:
    return (
        _is_faction_file(path)
        and "_Reb_" in path.name
        and "Vehicle_Attributes" not in path.name
    )


def _is_rivals_file(path: Path) -> bool:
    return _is_faction_file(path) and "_Riv_" in path.name


def _is_faction_file(path: Path) -> bool:
    return path.is_file() and path.name.endswith(".sqf")


def _summarise_factions(*, kind: str, factions: Collection[Faction]) -> list[str]:
    kind_label = kind.capitalize()
    strs = [f"\n{kind_label} factions:"]
    for i, faction in enumerate(sorted(factions, key=lambda f: f.name.casefold())):
        strs.append(
            f"[{i}] "
            f"'{faction.name}': {kind_label}("
            f"template='{faction.template}', "
            f"file_stem='{faction.file_path.stem}', "
            f"name='{faction.name}', "
            f"leader='{faction.nameLeader}')"
        )
    return strs


if __name__ == "__main__":
    main()
