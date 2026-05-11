"""
Import-komennot on tässä moduulissa toteutettu kunkin testin alussa, jotta
testattavan moduulin puuttuminen tai virheellisyys ei estäisi testien latautumista.
"""

AANET = {
    "Finland": {
        "Sweden": 12,
        "Estonia": 10,
        "Italy": 8
    },
    "Sweden": {
        "Finland": 12,
        "Italy": 10,
        "Sweden": 8   # self-vote, must be ignored
    },
    "Italy": {
        "Finland": 10,
        "Sweden": 8,
        "Estonia": 12
    },
    "Estonia": {
        "Finland": 8,
        "Sweden": 12,
        "Italy": 10
    },
    "San Marino": {
        "Finland": 12,
        "Sweden": 10,
        "Italy": 8
    }
}

def test_kaikki_maat_mukana_tuloksissa():
    from pistelaskuri import pistelaskuri

    aanestys = {
        "Voter": {"Alpha": 12, "Beta": 10, "Gamma": 8},
        "Alpha": {},
        "Beta": {},
        "Gamma": {}
    }

    pisteet = pistelaskuri(aanestys)

    assert set(pisteet.keys()) == {"Alpha", "Beta", "Gamma", "Voter"}

def test_maat_joilla_ei_aania_saivat_nolla_pistetta():
    from pistelaskuri import pistelaskuri
    pisteet = pistelaskuri(AANET)
    assert pisteet["San Marino"] == 0

def test_maat_joilla_yksi_aani_saavat_oikeat_pisteet():
    from pistelaskuri import pistelaskuri
    aanestys = {
        "Voter": {"Alpha": 12, "Beta": 10, "Gamma": 8},
        "Alpha": {},
        "Beta": {},
        "Gamma": {}
    }
    pisteet = pistelaskuri(aanestys)
    assert pisteet["Alpha"] == 12
    assert pisteet["Beta"] == 10
    assert pisteet["Gamma"] == 8


def test_maat_joilla_monta_aanta_saivat_oikeat_pisteet():
    from pistelaskuri import pistelaskuri
    pisteet = pistelaskuri(AANET)

    assert pisteet["Finland"] == 42
    assert pisteet["Italy"] == 36
    assert pisteet["Estonia"] == 22


def test_maa_ei_saa_aanestaa_itseaan():
    from pistelaskuri import pistelaskuri
    aanestys = {
        "A": {"A": 12, "B": 8},
        "B": {"A": 10}
    }

    pisteet = pistelaskuri(aanestys)
    assert pisteet["A"] == 10
    assert pisteet["B"] == 8
