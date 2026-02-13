import pytest

from system_model import SystemModel


def test_p_success_values_match_model_definition():
    model = SystemModel(a=0.3, delta=0.6)

    assert model.p_success(1, 1) == pytest.approx(0.7)
    assert model.p_success(2, 1) == pytest.approx(0.7)
    assert model.p_success(1, 2) == pytest.approx(0.3)
    assert model.p_success(2, 2) == pytest.approx(0.6)


def test_p_success_rejects_invalid_inputs():
    model = SystemModel(a=0.3, delta=0.6)

    with pytest.raises(ValueError):
        model.p_success(3, 1)


def test_psi_matches_manual_computation():
    model = SystemModel(a=0.3, delta=0.6)
    zc1 = 0.4

    expected = zc1 * (1 - model.p_success(1, 1)) + (1 - zc1) * (1 - model.p_success(1, 2))
    assert model.psi(1, zc1) == pytest.approx(expected)


def test_phi_returns_valid_distribution_and_expected_values():
    model = SystemModel(a=0.3, delta=0.6)

    z1_new, z2_new = model.phi(1, 0.4)

    assert z1_new + z2_new == pytest.approx(1.0)
    assert z1_new == pytest.approx(0.2222222222)
    assert z2_new == pytest.approx(0.7777777778)
