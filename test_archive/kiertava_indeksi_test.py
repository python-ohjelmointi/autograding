"""
Import-komennot on tässä moduulissa toteutettu kunkin testin alussa, jotta
testattavan moduulin puuttuminen tai virheellisyys ei estäisi testien latautumista.
"""

def test_palauttaa_arvon_eika_tulosta(capsys):
    from kiertava_indeksi import kiertava_indeksi

    lista = list("ABCDE")
    result = kiertava_indeksi(lista, 0)

    assert type(result) == str
    assert result in lista
    assert "" == capsys.readouterr().out


def test_positiiviset_indeksit_kiertyvat_oikein():
    from kiertava_indeksi import kiertava_indeksi

    lista = list("ABCDE")

    assert kiertava_indeksi(lista, 0) == "A"
    assert kiertava_indeksi(lista, 1) == "B"
    assert kiertava_indeksi(lista, 2) == "C"
    assert kiertava_indeksi(lista, 3) == "D"
    assert kiertava_indeksi(lista, 4) == "E"

    assert kiertava_indeksi(lista, 5) == "A"
    assert kiertava_indeksi(lista, 6) == "B"
    assert kiertava_indeksi(lista, 7) == "C"
    assert kiertava_indeksi(lista, 8) == "D"
    assert kiertava_indeksi(lista, 9) == "E"

def test_suuri_positiivinen_indeksi():
    from kiertava_indeksi import kiertava_indeksi

    lista = list("ABCDE")

    assert kiertava_indeksi(lista, 1_000_000_000) == "A"
    assert kiertava_indeksi(lista, 1_000_000_001) == "B"
    assert kiertava_indeksi(lista, 1_000_000_002) == "C"
    assert kiertava_indeksi(lista, 1_000_000_003) == "D"

def test_negatiiviset_indeksit_kiertyvat_oikein():
    from kiertava_indeksi import kiertava_indeksi

    lista = list("ABCDE")

    assert kiertava_indeksi(lista, -1) == "E"
    assert kiertava_indeksi(lista, -5) == "A"
    assert kiertava_indeksi(lista, -6) == "E"


def test_toimii_eripituisella_listalla():
    from kiertava_indeksi import kiertava_indeksi

    lista = list("ABCDEFGHIJKL")
    assert kiertava_indeksi(lista, 15) == "D"

    lista = ["A"]
    assert kiertava_indeksi(lista, 0) == "A"
    assert kiertava_indeksi(lista, -1) == "A"
