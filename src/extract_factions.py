"""WIP."""

from pathlib import Path

from a3_antistasi_ultimate_analysis.factions.faction import (
    Faction,
    is_rebels_file,
    is_rivals_file,
    summarise_factions,
)
from a3_antistasi_ultimate_analysis.utils import AU_SOURCE_DIRPATH

_TEMPLATES_PATH = Path("..") / AU_SOURCE_DIRPATH / "A3A/addons/core/Templates/Templates"


def main() -> None:
    """Script entry point."""
    rebels_factions: list[Faction] = []
    rivals_factions: list[Faction] = []
    for path_ in _TEMPLATES_PATH.iterdir():
        if path_.is_dir() and not path_.name.startswith("#"):  # Exclude examples
            template_dir = path_
            print(f"{template_dir.stem}")
            for path in template_dir.iterdir():
                if is_rivals_file(path):
                    target = rivals_factions

                elif is_rebels_file(path):
                    target = rebels_factions

                else:
                    continue

                target.append(Faction.from_file(path=path, template=template_dir.name))
                print(f"+ {path.stem}")

    print("\n".join(summarise_factions(kind="rebels", factions=rebels_factions)))
    print("\n".join(summarise_factions(kind="rivals", factions=rivals_factions)))


if __name__ == "__main__":
    main()
