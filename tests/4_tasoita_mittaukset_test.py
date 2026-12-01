def test_tyhja_lista_ja_ei_paluuarvoa():
    from tasoita_mittaukset import tasoita_mittaukset

    mittaukset = []

    tulos = tasoita_mittaukset(mittaukset)

    assert mittaukset == []
    assert tulos is None


def test_yhden_mittauksen_lista_pysyy_muuttumattomana():
    from tasoita_mittaukset import tasoita_mittaukset

    mittaukset = [67]

    tasoita_mittaukset(mittaukset)

    assert mittaukset == [67]


def test_kahden_mittauksen_lista():
    from tasoita_mittaukset import tasoita_mittaukset

    mittaukset = [5.0, 10.0]

    tasoita_mittaukset(mittaukset)

    assert mittaukset == [7.5, 7.5]


def test_ensimmainen_ja_viimeinen_arvo_kayttavat_yhta_naapuria():
    from tasoita_mittaukset import tasoita_mittaukset

    mittaukset = [4, 10, 16]

    tasoita_mittaukset(mittaukset)

    assert mittaukset == [7, 10, 13]


def test_keskiarvot_lasketaan_alkuperaisista_arvoista(capsys):
    from tasoita_mittaukset import tasoita_mittaukset

    mittaukset = [2, 8, 2, 8]

    tasoita_mittaukset(mittaukset)

    assert mittaukset == [5, 4, 6, 5]



