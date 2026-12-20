"""WIP."""

from loguru import logger

from a3_antistasi_ultimate_analysis.factions.faction import (
    Faction,
    is_ai_file,
    is_rebels_file,
    is_rivals_file,
    sqf_files_in_dir,
    summarise_factions,
)
from a3_antistasi_ultimate_analysis.factions.templates_hpp_parser import FactionData
from a3_antistasi_ultimate_analysis.utils import AU_SOURCE_DIRPATH

_TEMPLATES_PATH = AU_SOURCE_DIRPATH / "A3A/addons/core/Templates/Templates"
_FACTION_KINDS: dict[str, list[Faction]] = {
    "rebel factions": [],
    "rival factions": [],
    "ai factions": [],
}


def main() -> None:
    """Script entry point."""
    for template_dir in _TEMPLATES_PATH.iterdir():
        template = template_dir.stem
        if template.startswith("#") or template in {
            "FactionDefaults",
            "vehicleAnimations",
            "vehicleVariants",
        }:
            # Exclude examples and non-factions
            logger.warning(f"`{template}` dir ignored.")
            continue

        factions_in_template = 0
        logger.info(f"Template: '{template}'")
        sqf_files = sqf_files_in_dir(template_dir)
        if not sqf_files:
            logger.warning("  [no relevant files]")
            continue

        for path in sqf_files:
            if is_rivals_file(path):
                target = _FACTION_KINDS["rival factions"]

            elif is_rebels_file(path):
                target = _FACTION_KINDS["rebel factions"]

            elif is_ai_file(path):
                target = _FACTION_KINDS["ai factions"]

            else:
                logger.warning(f"  '{path.stem}' ignored")
                continue

            target.append(Faction.from_file(path=path, template=template))
            logger.debug(f"  + {path.stem}")
            factions_in_template += 1

        logger.info(f"  {factions_in_template} factions from files.")
        faction_infos = FactionData.from_file(template_dir / "templates.hpp")
        logger.info(f"  {len(faction_infos)} factions from `templates.hpp`.")

    for faction_kind, factions in _FACTION_KINDS.items():
        print("\n".join(summarise_factions(kind=faction_kind, factions=factions)))


if __name__ == "__main__":
    main()
