# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).


## [1.6.0] - 2026-12-23

### Added

- `src/extract_factions.py` script to report Rebel and Rival factions from templates
- CI: prek

### Changed

- Build: dependencies: upgrade arma3-offline-map-lib to 0.16.1, mkdocs-material to 9.8.2
- CI:
  - upgrade GitHub Action dependencies

### Fixed

- version in `docs/index.md`


## [1.5.1] - 2026-11-25

### Fixed

- `Distrikt 41 - Rügen`, `Fapovo Island` map names


## [1.5.0] - 2026-11-25

### Added

- Update for AU >= v12.4.2, which adds 'District 41 - Rügen', 'Isla Pera', 'Šumava Winter'
  and changes 'Staszow', 'Staszow (Winter)', 'Stubbhult', 'Vidda'
- Improve JSON import
- Improve `mission.sqm` parse error handling
- Improve logging messages
- Improve project version retrieval

### Changed

- Build:
  - dependencies: upgrade arma3-offline-map-lib to 0.14.0
  - upgrade mkdocs-material to 9.8.1 and move to development dependencies
  - indirect dependencies: upgrade certifi, pillow to latest
  - add dependency cooldown
  - upgrade uv_build to 0.13.x
- CI:
  - add Windows
  - replace mypy with pyrefly for type checking
  - upgrade GitHub Action dependencies


## [1.4.0] - 2026-10-04

### Added

- Support carrier markers; not yet used in output
- Package as application - changes commands
- Improve import/export robustness

### Changed

- Docs: README.md update
- Build:
  - dependencies:
    - upgrade arma3-offline-map-lib to 0.12.0, cattrs, cxxheaderparser, msgspec to latest
    - remove redundant matplotlib, pillow
  - indirect dependencies: upgrade urllib3 to 2.8.0 (latest), pillow to 12.3.0 (latest)
- CI: bump GitHub Action dependencies and use exact versions

### Fixed

- UMB Armavir display name


## [1.3.0] - 2026-09-08

### Added

- Update for AU v12.0.3, which adds 'Armavir', 'Bornholm', 'Laghisola'
  and changes 'Saint Kapaulio', 'UMB Colombia'
- Docs: README.md update

### Removed

- Unused map rendering code and dependencies matplotlib, numpy

### Changed

- Simplify log messages for military zone verification
- Build: dependencies: upgrade arma3-offline-map-lib to 0.8.0


## [1.2.0] - 2026-08-17

### Added

- URLs to `pyproject.toml`

### Changed

- Scripts moved to `src/`
- Change config paths, template as `config_dist.toml` and remove `config.toml`
- Improved path handling
- Build:
  - upgrade to Python 3.14 and regenerate lockfile
  - dependencies: add arma3-offline-map-lib 0.4.1, upgrade to numpy 2.5.1 (latest)
  - use locked dependencies in CI and scripts in README.md
- CI: bump GitHub Action dependencies


## [1.1.1] - 2026-04-13

### Changed

- Build: indirect dependencies: bump pygments, requests to latest

### Fixed

- 'Path not found' error always showed `AU_MAPS_DIRPATH` path instead of the actual path


## [1.1.0] - 2026-03-26

### Added

- Update for AU v11.9.7, which adds Drakovac, Green Sea 2023
- New `scripts/analyse_mission.py`: analyse a single mission
- Improve path handling
- Improve handling of new missions in AU source and excluded missions
- 2D positions extracted for military zone markers; not yet used in output
- `scripts/analyse_missions.py`: analyse missions in natural sort order

### Changed

- Build: deps: bump mkdocs-material to latest


## [1.0.1] - 2026-03-21

### Removed

- Support for capitalized grad-meh map paths, as it caused issues


## [1.0.0] - 2026-02-21

### Added

- Support capitalized grad-meh map paths

### Changed

- Build: deps: bump attrs, cattrs, mkdocs-material, msgspec, rich to latest

### Fixed

- `scripts/analyse_missions.py`: logging/error raising when no missions found


## [0.14.0] - 2026-02-08

### Added

- `scripts/analyse_missions.py`: raise error if no missions found
- `scripts/build_docs.py`: log error if missing values
- New parser for `mapInfo.hpp` files
- Military zone kinds stored separately

### Changed

- Build: deps: bump mkdocs-material to latest, replace pyparsing with cxxheaderparser

### Fixed

- `scripts/analyse_missions.py`: broken warning when mission towns contain duplicates
- Military zone count reference values for Yulakia re AU v11.8.5 (doesn't affect output)


## [0.13.0] - 2025-12-23

### Added

- Update for AU v11.8.6, which fixes Chernarus (Autumn) map


## [0.12.0] - 2025-12-22

### Added

- Update for AU v11.8.5, which adds Kingdom of Regero, Korsac, Korsac (Winter) maps,
  changes Yulakia

### Changed

- Refactors and docstring improvements
- CI: bump GitHub Action dependencies

### Fixed

- Docs: fix script invocation commands


## [0.11.0] - 2025-07-18

### Added

- Completed towns counts and therefore all data for all missions
- Log error when mission fails military zone count verification
- `scripts/build_docs.py`: log project version
- Update military zone count reference value for Šumava in AU v11.7.0 (doesn't
  affect output)


### Changed

- Change 'objectives' -> 'military zones' in code, data and output
- `scripts/analyse_missions.py`: fix and improve log messages


## [0.10.0] - 2025-06-22

### Added

- Updated for AU v11.7.0 (adds Kunduz River map, changes Šumava)
- `scripts/analyse_missions.py`: improve logging when map not in indices


## [0.9.2] - 2025-05-03

### Added

- Completed in-game military zones data, so this is now verified for all missions

### Fixed

- URL to AU website was out of date


## [0.9.1] - 2025-04-21

### Fixed

- When towns are not defined in the mission and were pulled from grad_meh data,
  disabled towns were sometimes counted - affected Anizay, Malden 2035, Napf
  Island A3, Napf Island A3 (Winter)


## [0.9.0] - 2025-04-20

### Added

- All remaining towns counts except Sefrou-Ramal, derived from grad_meh
  locations extracts
- Sort by War Level points initially


## [0.8.0] - 2025-04-19

### Added

- [Simple Analytics](https://www.simpleanalytics.com/) (non-tracking)

### Fixed

- Disabled towns were still counted


## [0.7.1] - 2025-04-17

### Fixed

- New Esseker missing


## [0.7.0] - 2025-04-17

### Added

- Exclude Stratis from table
- Replace Total war level points column with ratio
- Reorder table columns, improve headings
- Use footnotes
- Site version
- Auto dark mode
- Auto-hide site header
- Custom site icon
- CI: lint, format, type checking

### Fixed

- Missing friendly map names and links


## [0.6.0] - 2025-04-12

### Added

- Display friendly map names and link to download location
- Display map count

### Improved

- Site text and links; log messages


## [0.5.0] - 2025-04-11

### Added

- Data quality control: total outposts (and a few other data points) are checked against verified values

### Fixed

- Map `vt7` outposts and seaports weren't counted - marker collection and enumeration is now case-insensitive


## [0.4.0] - 2025-04-10

### Added

- Separate column for each objective type
- Outposts column
- Total war level points column
- Custom column headings, right align number columns

### Changed

- Don't show site navigation or TOC


## [0.3.1] - 2025-04-09

### Fixed

- Table Markdown issue

### Removed

- Inclusion of outposts in `objectives_count` - wasn't correctly calculated


## [0.3.0] - 2025-04-09

### Added

- This CHANGELOG
- Outposts included in `objectives_count`
- Update for Antistasi Ultimate v11.6.0 (already included new map, but text had old version number)
- Site text: point out table is sortable, link to CHANGELOG

### Fixed

- Airports weren't included in `objectives_count`
- Text implied bases weren't included in `objectives_count`
- Site text: Heading levels


## [0.2.0] - 2025-04-08

### Added

- `objectives_count` column


## [0.1.0] - 2025-04-08

Initial release

[1.6.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v1.5.1..v1.6.0
[1.5.1]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v1.5.0..v1.5.1
[1.5.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v1.4.0..v1.5.0
[1.4.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v1.3.0..v1.4.0
[1.3.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v1.2.0..v1.3.0
[1.2.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v1.1.1...v1.2.0
[1.1.1]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v1.1.0...v1.1.1
[1.1.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v1.0.1...v1.1.0
[1.0.1]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.14.0...v1.0.0
[0.14.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.13.0...v0.14.0
[0.13.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.12.0...v0.13.0
[0.12.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.11.0...v0.12.0
[0.11.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.9.2...v0.10.0
[0.9.2]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.9.1...v0.9.2
[0.9.1]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.9.0...v0.9.1
[0.9.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.7.1...v0.8.0
[0.7.1]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.3.1...v0.4.0
[0.3.1]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/compare/v0.2.0...v0.1.0
[0.1.0]: https://github.com/recreational-projects/A3-Antistasi-Ultimate-analysis/releases/tag/v0.1.0
