"""
Import-komennot on tässä moduulissa toteutettu kunkin testin alussa, jotta
testattavan moduulin puuttuminen tai virheellisyys ei estäisi testien latautumista.
"""
import pytest

@pytest.fixture
def viikonpaiva():
    from viikonpaiva import viikonpaiva
    return viikonpaiva

def test_funktio_on_olemassa(viikonpaiva):
    assert callable(viikonpaiva)


def test_funktion_parametri_oikein(viikonpaiva):

    # tämä testi menee läpi, kunhan import ei heitä poikkeusta:
    viikonpaiva(1)


def test_funktio_palauttaa_arvon_eika_tulosta(capsys, viikonpaiva):

    result = viikonpaiva(1)

    # funktion pitää palauttaa, se ei saa tulostaa
    assert type(result) == str
    assert '' == capsys.readouterr().out


def test_oikeat_viikonpaivat(viikonpaiva):

    assert viikonpaiva(1).lower() == 'maanantai'
    assert viikonpaiva(2).lower() == 'tiistai'
    assert viikonpaiva(3).lower() == 'keskiviikko'
    assert viikonpaiva(4).lower() == 'torstai'
    assert viikonpaiva(5).lower() == 'perjantai'
    assert viikonpaiva(6).lower() == 'lauantai'
    assert viikonpaiva(7).lower() == 'sunnuntai'


def test_tuntematon_numero(viikonpaiva):


    assert viikonpaiva(-1) == ''
    assert viikonpaiva(-2) == ''
    assert viikonpaiva(-3) == ''
    assert viikonpaiva(-4) == ''
    assert viikonpaiva(-5) == ''
    assert viikonpaiva(-6) == ''
    assert viikonpaiva(-7) == ''
