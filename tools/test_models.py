import numpy as np
import pytest

import check_models as c

ROWS = {r["model"]: r for r in c.table()}


@pytest.mark.parametrize("name", ROWS)
def test_surface_is_closed(name):
    assert ROWS[name]["open_edges"] == 0
    assert ROWS[name]["volume_cm3"] > 0


@pytest.mark.parametrize("name", ["Ball_Valve_DN50", "Gate_Valve_DN50"])
def test_a_section_model_is_half_of_the_valve(name):
    assert ROWS[name + "_Section"]["volume_cm3"] == pytest.approx(ROWS[name]["volume_cm3"] / 2, rel=0.01)


def test_the_valve_pack_holds_all_three_valves():
    single = sum(ROWS[n]["volume_cm3"] for n in ("Ball_Valve_DN50", "Gate_Valve_DN50", "Butterfly_Valve_DN50"))
    assert ROWS["Industrial_Valve_Pack_DN50"]["volume_cm3"] == pytest.approx(single, rel=0.001)


def test_the_radiator_has_the_same_parts_closed_and_open():
    closed, opened = ROWS["Fan_Radiator_Stowed"], ROWS["Fan_Radiator_Deployed"]
    assert closed["solid_bodies"] == opened["solid_bodies"] == 14
    assert closed["volume_cm3"] == pytest.approx(opened["volume_cm3"], rel=0.002)
    assert opened["width_mm"] > 1.5 * closed["width_mm"]


def test_quadcopter_arms_and_propellers_are_symmetric():
    r = ROWS["Quadcopter_Kit_450_Assembly"]
    assert r["length_mm"] == pytest.approx(r["width_mm"], abs=0.5)


def test_volume_of_a_unit_cube():
    corner = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]], float) * 10
    faces = [(0, 2, 1), (0, 1, 3), (0, 3, 2), (1, 2, 3)]
    tri = np.array([[corner[i] for i in f] for f in faces])
    assert c.volume(tri) == pytest.approx(1 / 6)
    assert c.open_edges(tri) == 0
    assert c.open_edges(tri[:3]) == 3
