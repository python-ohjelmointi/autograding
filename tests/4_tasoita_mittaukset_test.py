from pytest import fixture

@fixture
def sanity_check():
    # this fixture checks that the function at least does something, so just declaring
    # the function won't pass tests that check either empty list or single item.
    # It does not verify any correctness, just that a change was made to the list.

    from tasoita_mittaukset import tasoita_mittaukset
    mittaukset = [1, 2, 3]
    tasoita_mittaukset(mittaukset)

    assert mittaukset != [1, 2, 3]


def test_tyhja_lista_ja_ei_paluuarvoa(sanity_check):
    from tasoita_mittaukset import tasoita_mittaukset

    mittaukset = []

    tulos = tasoita_mittaukset(mittaukset)

    assert mittaukset == []
    assert tulos is None


def test_yhden_mittauksen_lista_pysyy_muuttumattomana(sanity_check):
    from tasoita_mittaukset import tasoita_mittaukset

    mittaukset = [67]

    tasoita_mittaukset(mittaukset)

    assert mittaukset == [67]



def test_kahden_mittauksen_lista(sanity_check):
    from tasoita_mittaukset import tasoita_mittaukset

    mittaukset = [5.0, 10.0]

    tasoita_mittaukset(mittaukset)

    assert mittaukset == [7.5, 7.5]


def test_ensimmainen_ja_viimeinen_arvo_kayttavat_yhta_naapuria(sanity_check):
    from tasoita_mittaukset import tasoita_mittaukset

    mittaukset = [4, 10, 16]

    tasoita_mittaukset(mittaukset)

    assert mittaukset == [7, 10, 13]


def test_keskiarvot_lasketaan_alkuperaisista_arvoista(sanity_check):
    from tasoita_mittaukset import tasoita_mittaukset

    mittaukset = [2, 8, 2, 8]

    tasoita_mittaukset(mittaukset)

    assert mittaukset == [5, 4, 6, 5]



