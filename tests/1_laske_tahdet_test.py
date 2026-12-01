def test_palauttaa_kokonaisluvun_eika_tulosta(capsys):
    from laske_tahdet import laske_tahdet

    result = laske_tahdet("⭐ ⭐")

    assert type(result) is int
    assert result == 2
    assert capsys.readouterr().out == ''


def test_perakkaiset_tahdet():
    from laske_tahdet import laske_tahdet

    assert laske_tahdet("Hyvä kurssi ⭐⭐⭐⭐⭐") == 5


def test_erillaan_olevat_tahdet():
    from laske_tahdet import laske_tahdet

    assert laske_tahdet("Hyvä kurssi ⭐ + ⭐ + ⭐!") == 3


def test_arvostelussa_ei_ole_tahtea():
    from laske_tahdet import laske_tahdet

    assert laske_tahdet("Nolla tähteä 💩.") == 0


def test_suuri_maara_tahtia():
    from laske_tahdet import laske_tahdet

    assert laske_tahdet("x⭐" * 1_000) == 1_000
