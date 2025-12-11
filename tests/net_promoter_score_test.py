"""
Import-komennot on tässä moduulissa toteutettu kunkin testin alussa, jotta
testattavan moduulin puuttuminen tai virheellisyys ei estäisi testien latautumista.
"""
import pytest

def test_pelkkia_suosittelijoita(sanity_check):
    from net_promoter_score import net_promoter_score

    assert net_promoter_score([9, 10, 9, 10, 9]) == 100

def test_pelkkia_arvostelijoita(sanity_check):
    from net_promoter_score import net_promoter_score

    assert net_promoter_score([1, 2, 3, 4, 5, 6]) == -100

def test_pelkkia_passiivisia(sanity_check):
    from net_promoter_score import net_promoter_score

    assert net_promoter_score([7, 8, 8, 7, 7]) == 0

def test_passiiviset_vaikuttavat_prosenttiin(sanity_check):
    from net_promoter_score import net_promoter_score

    assert net_promoter_score([10, 9, 7, 8]) == 50
    assert net_promoter_score([1, 2, 7, 8]) == -50

def test_sekoitus_kaikkia(sanity_check):
    from net_promoter_score import net_promoter_score

    assert net_promoter_score([
            10, 9, # suosittelijat
            8, 7,  # passiiviset
            6, 5, 4, 3, 2, 1 # arvostelijat
        ]) == -40

    assert net_promoter_score([
        10, 9, 9, 10, 10, 9, # suosittelijat
        8, 7,  # passiiviset
        2, 1 # arvostelijat
    ]) == 40


@pytest.fixture
def sanity_check():
    """
    Tarkastaa, että eri arvoilla saadaan ylipäänsä eri vastauksia.
    Tällä vältetään tilanne, jossa kovakoodattu vastaus tuottaisi
    testien läpipääsyn.
    """
    from net_promoter_score import net_promoter_score

    assert net_promoter_score([0]) != net_promoter_score([10])


