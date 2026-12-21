# Zapisujemy plik app.py bezpośrednio w środowisku Colab (aktualizacja importów)
app_code = """# -*- coding: utf-8 -*-
import sys
import os

# Wymuszenie szukania modułów w bieżącym katalogu roboczym (zapobiega błędom importu w Streamlit Cloud)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) if '__file__' in locals() else os.getcwd())

import streamlit as st
import pandas as pd
import logika_magazynu as magazyn

st.set_page_config(page_title="Magazyn Elektroniki", layout="centered")

st.title("📦 System Zarządzania Magazynem Elektroniki")
st.write("Etap 1: Praca w pamięci aplikacji (bez bazy danych)")

# Inicjalizacja danych w st.session_state (generowana tylko raz na sesję)
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

# Formularz obsługi operacji magazynowych
with st.form("operacja_form"):
    st.subheader("Wprowadź operację")

    # Pobieramy unikalne nazwy do podpowiedzi w polu wyboru, lub pozwalamy wpisać własną
    istniejace_nazwy = st.session_state["towary"]["nazwa"].tolist()

    towar_input = st.selectbox("Wybierz istniejący towar:", options=[""] + istniejace_nazwy)
    nowy_towar_input = st.text_input("Lub wpisz nowy towar (tylko do przyjęcia):")

    # Ostateczna nazwa towaru wykazuje priorytet dla ręcznie wpisanej nazwy
    ostateczna_nazwa = nowy_towar_input.strip() if nowy_towar_input.strip() else towar_input

    ilosc_input = st.number_input("Ilość:", min_value=1, step=1, value=1)
    rodzaj_operacji = st.radio("Rodzaj operacji:", ["Przyjęcie", "Wydanie"])

    submit_button = st.form_submit_button("Zatwierdź")

# Obsługa przesłania formularza
if submit_button:
    if not ostateczna_nazwa:
        st.error("Proszę wybrać lub wpisać nazwę towaru.")
    else:
        try:
            if rodzaj_operacji == "Przyjęcie":
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"], ostateczna_nazwa, ilosc_input
                )
                st.success(f"Pomyślnie przyjęto {ilosc_input} szt. towaru: '{ostateczna_nazwa}'.")
            elif rodzaj_operacji == "Wydanie":
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"], ostateczna_nazwa, ilosc_input
                )
                st.success(f"Pomyślnie wydano {ilosc_input} szt. towaru: '{ostateczna_nazwa}'.")
        except ValueError as e:
            st.error(str(e))

# Wyświetlanie aktualnego stanu magazynu
st.subheader("📋 Aktualny stan magazynu")
st.dataframe(st.session_state["towary"], use_container_width=True)

# Sekcja dodatkowa: Raport braków / ostrzeżenia o niskim stanie (< 5 sztuk)
st.subheader("⚠️ Alert niskiego stanu (< 5 sztuk)")
niski_stan = magazyn.raport_ostrzegawczy(st.session_state["towary"], prog=5)
if not niski_stan.empty:
    st.warning("Poniższe towary wymagają pilnego zamówienia:")
    st.dataframe(niski_stan, use_container_width=True)
else:
    st.success("Wszystkie produkty posiadają bezpieczny zapas (minimum 5 sztuk).")
"""

with open("app.py", "w", encoding="utf-8") as f:
    f.write(app_code)
print("Plik app.py został pomyślnie zapisany z unikalnym importem logiki.")
