"""
Import-komennot on tässä moduulissa toteutettu kunkin testin alussa, jotta
testattavan moduulin puuttuminen tai virheellisyys ei estäisi testien latautumista.
"""


def test_perustapaus():
    from tehomaksu import tehomaksu

    assert tehomaksu([5, 7, 10]) == 10
    assert tehomaksu([6, 7, 10]) == 12


def test_jarjestamaton_lista():
    from tehomaksu import tehomaksu
    assert tehomaksu([10, 5, 7]) == 10
    assert tehomaksu([10, 4, 7]) == 8


def test_paljon_tehoarvoja():
    from tehomaksu import tehomaksu
    assert tehomaksu([7, 8, 9] + [2, 1, 4, 3, 5] * 100) == 14


def test_duplikaattiarvoja():
    from tehomaksu import tehomaksu
    assert tehomaksu([25, 25, 25, 25, 40, 40, 5]) == 50


def test_kulutus_nolla():
    from tehomaksu import tehomaksu
    assert tehomaksu([0] * 100) == 0
    assert tehomaksu([0] * 100 + [100, 100]) == 0

    # sanity check
    assert tehomaksu([1] * 100) != tehomaksu([0] * 100)
