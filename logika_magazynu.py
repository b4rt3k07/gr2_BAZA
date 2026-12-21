# Zapisujemy plik logika_magazynu.py bezpośrednio w środowisku Colab (zmieniona nazwa w celu uniknięcia konfliktów)
logika_code = """# -*- coding: utf-8 -*-
import pandas as pd
import random

def generuj_towary(seed=42) -> pd.DataFrame:
    \"\"\"Generuje początkową listę 6-8 towarów dla Magazynu Elektroniki przy użyciu określonego ziarna (seed).\"\"\"
    przykładowe_nazwy = [
        "Laptop ASUS ZenBook",
        "Smartfon Samsung Galaxy",
        "Klawiatura Mechaniczna Keychron",
        "Mysz Bezprzewodowa Logitech",
        "Monitor 27 IPS Dell",
        "Słuchawki ANC Sony",
        "Karta Graficzna RTX 4060",
        "Dysk SSD 1TB Kingston"
    ]

    # Inicjalizacja generatora liczb pseudolosowych z seedem
    rng = random.Random(seed)

    # Tworzenie listy słowników z losowymi stanami początkowymi od 5 do 50 sztuk
    dane = []
    for nazwa in przykładowe_nazwy:
        dane.append({
            "nazwa": nazwa,
            "liczba": rng.randint(5, 50)
        })

    return pd.DataFrame(dane)

def przyjecie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    \"\"\"Przyjmuje towar do magazynu. Zwraca nowy DataFrame.\"\"\"
    # Praca na kopii, aby nie mutować oryginalnego obiektu
    nowy_df = df.copy()

    # Usunięcie zbędnych spacji z nazwy towaru
    nazwa = nazwa.strip()

    # Sprawdzenie czy towar już istnieje w tabeli (ignorujemy wielkość liter)
    maska = nowy_df["nazwa"].str.lower() == nazwa.lower()

    if maska.any():
        # Jeśli towar istnieje, zwiększamy jego ilość
        idx = nowy_df[maska].index[0]
        nowy_df.loc[idx, "liczba"] += n
    else:
        # Jeśli towaru nie ma, dopisujemy nowy wiersz używając pd.concat
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa, "liczba": n}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)

    return nowy_df

def wydanie(df: pd.DataFrame, nazwa: str, n: int) -> pd.DataFrame:
    \"\"\"Wydaje towar z magazynu. Zgłasza ValueError, jeśli towaru brak lub jest go za mało.\"\"\"
    nowy_df = df.copy()
    nazwa = nazwa.strip()

    maska = nowy_df["nazwa"].str.lower() == nazwa.lower()

    if not maska.any():
        raise ValueError(f"Błąd: Towaru '{nazwa}' nie ma w magazynie.")

    idx = nowy_df[maska].index[0]
    aktualna_ilosc = nowy_df.loc[idx, "liczba"]

    if aktualna_ilosc < n:
        raise ValueError(f"Błąd: Brak wystarczającej ilości towaru '{nazwa}'. Dostępne: {aktualna_ilosc}, żądane: {n}.")

    # Zmniejszenie ilości towaru
    nowy_df.loc[idx, "liczba"] -= n
    return nowy_df

def raport_ostrzegawczy(df: pd.DataFrame, prog: int = 5) -> pd.DataFrame:
    \"\"\"Dodatkowa funkcja: Zwraca towary, których stan wynosi poniżej zdefiniowanego progu.\"\"\"
    return df[df["liczba"] < prog].copy()
"""

with open("logika_magazynu.py", "w", encoding="utf-8") as f:
    f.write(logika_code)
print("Plik logika_magazynu.py został pomyślnie zapisany.")
