"""
Import-komennot on tässä moduulissa toteutettu kunkin testin alussa, jotta
testattavan moduulin puuttuminen tai virheellisyys ei estäisi testien latautumista.
"""
from pytest import fixture

def test_funktio_palauttaa_arvon_eika_tulosta(capsys):
    from joululaskuri import joululaskuri

    result = joululaskuri("13.12.2026")

    # funktion pitää palauttaa, se ei saa tulostaa
    assert type(result) == str
    assert '' == capsys.readouterr().out


def test_joulukuu_ennen_aattoa(sanity_check):
    from joululaskuri import joululaskuri

    result = joululaskuri("13.12.2026")
    vertaa(result, '11 yötä jouluun')

    result = joululaskuri("19.12.2026")
    vertaa(result, '5 yötä jouluun')

    result = joululaskuri("23.12.2026")
    vertaa(result, 'yksi yö jouluun')


def test_jouluaatto(sanity_check):
    from joululaskuri import joululaskuri

    result = joululaskuri("24.12.2026")
    vertaa(result, 'hyvää joulua!')


def test_joulu_meni_jo(sanity_check):
    from joululaskuri import joululaskuri

    result = joululaskuri("29.12.2026")
    vertaa(result, 'joulu meni jo')


def test_jouluun_pitka_aika_tai_eri_vuosi(sanity_check):
    from joululaskuri import joululaskuri

    result = joululaskuri("15.06.2026")
    vertaa(result, 'jouluun on vielä aikaa')

    result = joululaskuri("13.12.2060")
    vertaa(result, '11 yötä jouluun')

@fixture
def sanity_check():
    """
    Tarkastaa, että eri päivämäärillä saadaan ylipäänsä eri vastauksia.
    Tällä vältetään tilanne, jossa kovakoodattu vastaus tuottaisi
    testien läpipääsyn.
    """
    from joululaskuri import joululaskuri

    assert joululaskuri("01.01.2026") != joululaskuri("31.12.2026")


def vertaa(a: str, b: str):
    assert a.lower() == b.lower()
