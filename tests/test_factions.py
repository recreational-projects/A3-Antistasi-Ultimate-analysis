"""Test parsing a mission's `mapInfo.hpp` file."""

from a3_antistasi_ultimate_analysis.factions.parser import _parse

# Cut down/edited version of `.../Vanilla/Vanilla_Riv_Remnants.sqf`
RIVALS_SQF = r"""
private _hasWs = "ws" in A3A_enabledDLC;
private _hasMarksman = "mark" in A3A_enabledDLC;
private _hasLawsOfWar = "orange" in A3A_enabledDLC;
private _hasTanks = "tank" in A3A_enabledDLC;
private _hasApex = "expansion" in A3A_enabledDLC;
private _hasHelicopters = "heli" in A3A_enabledDLC;
private _hasContact = "enoch" in A3A_enabledDLC;
private _hasJets = "jets" in A3A_enabledDLC;
private _hasArtOfWar = "aow" in A3A_enabledDLC;
private _hasKart = "kart" in A3A_enabledDLC;
private _hasGM = "gm" in A3A_enabledDLC;
private _hasCSLA = "csla" in A3A_enabledDLC;
private _hasRF = "rf" in A3A_enabledDLC;
private _hasSOG = "vn" in A3A_enabledDLC;
private _hasSPE = "spe" in A3A_enabledDLC;
private _hasEF = "ef" in A3A_enabledDLC;

////////////////////////////
//   Rivals Information   //
///////////////////////////

["name", "Remnants"] call _fnc_saveToTemplate;
["nameLeader", "Georgious Akhanteros"] call _fnc_saveToTemplate;
"""


def test_parse() -> None:
    """WIP."""
    # arrange
    # act
    parse_result = _parse(str_=RIVALS_SQF, extract_name_leader=True)
    # assert
    assert parse_result["name"] == "Remnants"
    assert parse_result["nameLeader"] == "Georgious Akhanteros"
