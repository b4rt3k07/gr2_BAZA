# Zapisujemy plik app.py bezpośrednio w środowisku Colab (aktualizacja importów)
import os
import sys
import importlib

# Ustawienie ścieżki projektu
KATALOG = os.path.dirname(os.path.abspath(__file__))
if KATALOG not in sys.path:
    sys.path.insert(0, KATALOG)

import streamlit as st
import pandas as pd

# Import logiki magazynu
import logika_magazynu as magazyn
importlib.reload(magazyn)

# Konfiguracja aplikacji
st.set_page_config(
    page_title="Magazyn Elektroniki",
    layout="centered"
)

st.title("📦 System Zarządzania Magazynem Elektroniki")
st.write("Etap 1: Praca w pamięci aplikacji (bez bazy danych)")

# Inicjalizacja magazynu
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

# Formularz operacji
with st.form("operacja_form"):

    st.subheader("Wprowadź operację")

    istniejace_nazwy = st.session_state["towary"]["nazwa"].tolist()

    towar_input = st.selectbox(
        "Wybierz istniejący towar:",
        options=[""] + istniejace_nazwy
    )

    nowy_towar_input = st.text_input(
        "Lub wpisz nowy towar (tylko do przyjęcia):"
    )

    ostateczna_nazwa = (
        nowy_towar_input.strip()
        if nowy_towar_input.strip()
        else towar_input
    )

    ilosc_input = st.number_input(
        "Ilość:",
        min_value=1,
        step=1,
        value=1
    )

    rodzaj_operacji = st.radio(
        "Rodzaj operacji:",
        ["Przyjęcie", "Wydanie"]
    )

    submit_button = st.form_submit_button("Zatwierdź")

# Obsługa operacji
if submit_button:

    if not ostateczna_nazwa:
        st.error("Proszę wybrać lub wpisać nazwę towaru.")

    elif rodzaj_operacji == "Wydanie" and nowy_towar_input.strip():
        st.error("Nie można wydawać nowego towaru. Wybierz towar z listy.")

    else:
        try:

            if rodzaj_operacji == "Przyjęcie":

                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"],
                    ostateczna_nazwa,
                    ilosc_input
                )

                st.success(
                    f"Pomyślnie przyjęto {ilosc_input} szt. "
                    f"towaru: '{ostateczna_nazwa}'."
                )

            else:

                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"],
                    ostateczna_nazwa,
                    ilosc_input
                )

                st.success(
                    f"Pomyślnie wydano {ilosc_input} szt. "
                    f"towaru: '{ostateczna_nazwa}'."
                )

        except ValueError as e:
            st.error(str(e))

# Aktualny stan magazynu
st.subheader("📋 Aktualny stan magazynu")

st.dataframe(
    st.session_state["towary"],
    use_container_width=True
)

# Raport niskiego stanu
st.subheader("⚠️ Alert niskiego stanu (< 5 sztuk)")

niski_stan = magazyn.raport_ostrzegawczy(
    st.session_state["towary"],
    prog=5
)

if not niski_stan.empty:

    st.warning(
        "Poniższe towary wymagają pilnego zamówienia:"
    )

    st.dataframe(
        niski_stan,
        use_container_width=True
    )

else:

    st.success(
        "Wszystkie produkty posiadają bezpieczny zapas "
        "(minimum 5 sztuk)."
    )
