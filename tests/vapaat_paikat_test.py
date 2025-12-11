"""
Import-komennot on tässä moduulissa toteutettu kunkin testin alussa, jotta
testattavan moduulin puuttuminen tai virheellisyys ei estäisi testien latautumista.
"""
import pytest

@pytest.fixture
def funktio_ok(capsys):
    from vapaat_paikat import vapaat_paikat

    result = vapaat_paikat('X X X')

    # funktion pitää palauttaa, se ei saa tulostaa
    assert type(result) == int
    assert '' == capsys.readouterr().out


def test_yksi_rivi_perustapaukset(funktio_ok):
    from vapaat_paikat import vapaat_paikat
    
    assert vapaat_paikat('X X X') == 0
    assert vapaat_paikat('X X X X X') == 0

    assert vapaat_paikat('_ _') == 2
    assert vapaat_paikat('_ _ _') == 3


def test_yksi_rivi_osa_vapaana(funktio_ok):
    from vapaat_paikat import vapaat_paikat

    assert vapaat_paikat('X _ X _') == 2
    assert vapaat_paikat('X _ X _ X _') == 3


def test_monta_rivia_osa_vapaana(funktio_ok):
    from vapaat_paikat import vapaat_paikat

    assert vapaat_paikat('_ X _ _\n_ _ _ X') == 6
    assert vapaat_paikat('_ X _ _\n_ _ _ X\n_ _ _ X') == 9


def test_epasymmetrinen_katsomo(funktio_ok):
    from vapaat_paikat import vapaat_paikat

    assert vapaat_paikat('_ \n _ _ \n _ _ _') == 6
    assert vapaat_paikat('X \n X X \n _ _ _') == 3


def test_valtava_katsomo(funktio_ok):
    from vapaat_paikat import vapaat_paikat

    assert vapaat_paikat('_ _ _\n' * 100) == 300
