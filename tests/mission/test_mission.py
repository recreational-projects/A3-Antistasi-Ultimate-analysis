"""Tests for the `Mission` class."""

import json

from cattrs import structure

from a3_antistasi_ultimate_analysis.mission.mission import Mission

INTERMEDIATE_DATA_JSON = """{
    "map_name": "stratis",
    "map": {
        "display_name": "Altis",
        "url": "https://store.steampowered.com/app/107410",
        "author": "Bohemia Interactive"
    },
    "climate": "arid",
    "towns": {
        "Camp Tempest": null,
        "Camp Maxwell": null,
        "Stratis Air Base": null,
        "Air Station Mike-26": null,
        "Kamino Firing Range": null,
        "Camp Rogain": null,
        "Girna": null,
        "Agia Marina": null
    },
    "disabled_towns": [],
    "airports": [],
    "factories": [],
    "bases": [],
    "outposts": [],
    "resources": [],
    "waterports": [],
    "blufor_support_corridor": {
        "name": "NATO_carrier",
        "position": {
            "x": 174.23759,
            "y": 8047.5229
        },
        "marker_type": null,
        "type_": "flag_UN"
    },
    "redfor_support_corridor": {
        "name": "CSAT_carrier",
        "position": {
            "x": 7907.2144,
            "y": 297.71777
        },
        "marker_type": null,
        "type_": "flag_CSAT"
    },
    "land_area": 19231072.0
}
"""


def test_from_json_data() -> None:
    """Test that a `Mission` can be loaded from JSON data."""
    # arrange
    mission_dict = json.loads(INTERMEDIATE_DATA_JSON)
    # act
    mission = structure(mission_dict, Mission)
    # assert
    assert mission.map_name == "stratis"
