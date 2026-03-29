# Model pro sledování fitness a stravování (Gym Diary & Nutrition Tracker)

**Python**

## Cíl projektu

Cílem projektu je vývoj interaktivní webové aplikace, která na základě uživatelských vstupů a definovaných matematických modelů (výpočet tonáže, BMI, kalorického příjmu a makroživin) umožňuje komplexní sledování tréninků, stravovacích návyků a osobních fyzických ukazatelů.

## Moduly systému

- **app.py** - hlavní uživatelské rozhraní a interakce s databází
- **main.py** - jádro projektu obsahující definice tříd a logiku výpočtů
- **test_main.py** - sada automatických testů pro validaci logiky
- **fitness_tracker.db** - lokální databáze (vytváří se automaticky při spuštění)

## Architektura aplikace

- Třídy: **Workout**, **Meal** a **User** v souboru **main.py**
- Objektově orientovaný návrh s využitím typových anotací (Type Hints) a dokumentace (Docstrings dle PEP 257)
- **Workout**: výpočet celkového objemu tréninku (tonáže) na základě zvednuté váhy, opakování a sérií
- **Meal**: dynamický výpočet kalorií a absolutních hodnot makroživin (bílkoviny, tuky, sacharidy) přepočtených na reálnou gramáž porce
- **User**: správa profilu a výpočet Body Mass Indexu (BMI)
- Datová vrstva: relační databáze **SQLite3** pro perzistentní ukládání historie
- Analytická vrstva: využití **Pandas** pro agregaci, filtrování (vyhledávání osobních rekordů) a přípravu dat pro vizualizaci

## Zpracování dat a Workflow

- Generování uživatelských vstupů (tréninky, jídlo, profil) přes interaktivní formuláře v **app.py**
- Aplikace provádí CRUD operace (Create, Read, Update, Delete) pro bezpečný zápis a aktualizaci dat v SQLite
- Historie tréninků je vizualizována pomocí lineárních grafů pro sledování progresu u konkrétních cviků
- Výpočet denního kalorického příjmu na základě sumarizace dat z vybraného dne
- Dynamická aktualizace uživatelského profilu s barevnou indikací BMI dle standardů WHO

## Testování a validace

- Testovací sada je implementována odděleně v souboru **test_main.py**
- Základní unit testy (knihovna **PyTest**) ověřují správnost matematických výpočtů (kalorie, objem, přesnost BMI) na známých hodnotách
- Property-based testování (knihovna **Hypothesis**) se používá pro kontrolu mezních stavů
- Hypothesis generuje stovky náhodných vstupů (např. extrémní váhy, obrovský počet opakování), čímž prokazuje stabilitu aplikace a ošetření chybových stavů
- Výsledky testování zaručují, že modely nevrací negativní hodnoty u objemu či kalorií při jakýchkoliv platných vstupech

## Použité knihovny

- Streamlit
- Pandas
- PyTest
- Hypothesis
- SQLite3 (vestavěná)

---
**Autor:** Yevhenii Bondar