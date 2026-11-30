"""Vienkāršs kalkulators ar 4 pamatdarbībām."""


def saskaitit(a, b):
    """Saskaita divus skaitļus."""
    return a + b


def atnemt(a, b):
    """Atņem otro skaitli no pirmā."""
    return a - b


def reizinat(a, b):
    """Sareizina divus skaitļus."""
    return a * b


def dalit(a, b):
    """Izdala pirmo skaitli ar otro. Ar nulli dalīt nedrīkst."""
    if b == 0:
        raise ValueError("Dalīt ar nulli nedrīkst!")
    return a / b


DARBIBAS = {
    "+": saskaitit,
    "-": atnemt,
    "*": reizinat,
    "/": dalit,
}


def main():
    try:
        a = float(input("Ievadi pirmo skaitli: "))
        zime = input("Ievadi darbību (+, -, *, /): ").strip()
        b = float(input("Ievadi otro skaitli: "))

        if zime not in DARBIBAS:
            raise ValueError(f"Nezināma darbība: {zime}")

        rezultats = DARBIBAS[zime](a, b)
        print(f"Rezultāts: {a} {zime} {b} = {rezultats}")
    except ValueError as kluda:
        print(f"Kļūda: {kluda}")


if __name__ == "__main__":
    main()
