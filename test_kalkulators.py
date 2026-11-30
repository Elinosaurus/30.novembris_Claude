"""Testi kalkulatoram. Palaist ar: uv run pytest"""

import pytest

from kalkulators import atnemt, dalit, main, reizinat, saskaitit


# --- Saskaitīšana ---
def test_saskaitit():
    assert saskaitit(2, 3) == 5


def test_saskaitit_negativi():
    assert saskaitit(-2, -3) == -5


def test_saskaitit_decimalskaitli():
    # Decimālskaitļi datorā nav pilnīgi precīzi, tāpēc lietojam pytest.approx
    assert saskaitit(0.1, 0.2) == pytest.approx(0.3)


# --- Atņemšana ---
def test_atnemt():
    assert atnemt(10, 4) == 6


def test_atnemt_negativs_rezultats():
    assert atnemt(4, 10) == -6


# --- Reizināšana ---
def test_reizinat():
    assert reizinat(3, 5) == 15


def test_reizinat_ar_nulli():
    assert reizinat(7, 0) == 0


# --- Dalīšana ---
def test_dalit():
    assert dalit(10, 4) == 2.5


def test_dalit_ar_nulli_izraisa_kludu():
    # Pārbaudām, ka dalīšana ar nulli "paceļ trauksmi" ValueError
    with pytest.raises(ValueError, match="Dalīt ar nulli nedrīkst"):
        dalit(10, 0)


# --- Visa programma (main) ar ievadi ---
def ievadit(monkeypatch, *atbildes):
    """Palīgfunkcija: 'iebaro' programmai atbildes input() vietā."""
    atbilzu_saraksts = iter(atbildes)
    monkeypatch.setattr("builtins.input", lambda _: next(atbilzu_saraksts))


def test_main_veiksmigi(monkeypatch, capsys):
    ievadit(monkeypatch, "3", "*", "5")
    main()
    assert "Rezultāts: 3.0 * 5.0 = 15.0" in capsys.readouterr().out


def test_main_dalisana_ar_nulli(monkeypatch, capsys):
    ievadit(monkeypatch, "10", "/", "0")
    main()
    assert "Kļūda: Dalīt ar nulli nedrīkst!" in capsys.readouterr().out


def test_main_nezinama_darbiba(monkeypatch, capsys):
    ievadit(monkeypatch, "1", "%", "2")
    main()
    assert "Nezināma darbība: %" in capsys.readouterr().out


def test_main_nav_skaitlis(monkeypatch, capsys):
    ievadit(monkeypatch, "abc", "+", "2")
    main()
    assert "Kļūda:" in capsys.readouterr().out
