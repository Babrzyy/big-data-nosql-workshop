# L1. Pierwszy duży zbiór: pandas, Polars, DuckDB i Spark

*Big Data Analytics · Informatyka i Ekonometria, II stopień · AGH · Laboratorium 1 z 7 · 90 minut*

Instrukcja dla studentów. Moduły pomocnicze leżą w katalogu [starter/](starter/) i tam zapisujemy własne notatniki i skrypty, żeby działały importy. Rozwiązanie wzorcowe pojawi się w repozytorium po zajęciach: omówienie w `SOLUTION.md`, kod w katalogu `solution/`.

## Ciąg dalszy historii z wykładu

Poniedziałek, 2 czerwca 2025, 8:12. Pracujemy w miejskim biurze analiz. Przychodzi wiadomość od Dyrektora:

> TLC właśnie opublikowała dane za marzec. Opłata za wjazd na Manhattan działa <br/> od 5 stycznia. **Do piątku chcę wiedzieć, czy taksówki jeżdżą szybciej.**<br/> 

Mamy dane o przejazdach żółtych taksówek, od kwietnia 2024 do marca 2025.


Pobieramy 12 plików, czyli około 42 mln przejazdów. Na służbowym laptopie z 8 GB RAM wpisujemy `pd.concat([pd.read_parquet(p) for p in pliki])` i po kilku minutach widzimy `MemoryError`.

Na wykładzie padło pytanie: *kupić większy komputer, wziąć próbkę, podzielić dane czy przenieść się na klaster?* Dziś sprawdzimy to pomiarem. Zmierzymy, przy jakiej skali pandas przestaje wystarczać, co ratuje laptop i kiedy Spark zaczyna się opłacać.

## Cel i produkt

| Element | Szczegóły |
|---|---|
| **Efekt uczenia się** | EU1: dobiera narzędzie do skali problemu (jedna maszyna czy klaster) i uzasadnia wybór pomiarem |
| **Dane** | żółte taksówki NYC, IV 2024 – III 2025 (12 plików Parquet), tabela stref TLC (CSV) |
| **Narzędzia** | pandas, Polars, DuckDB, PySpark w trybie `local[*]` |
| **Produkt** | notatnik z tabelą czasów i pamięci dla 1, 3 i 12 miesięcy oraz wniosek w 5 zdaniach |

## Konto GitHub i pakiet GitHub Education

Laboratoria uruchamiamy w GitHub Codespaces, więc potrzebujemy kont na GitHubie. Jako studenci możemy za darmo dostać **GitHub Pro** w ramach [GitHub Student Developer Pack](https://education.github.com/pack), a z nim Codespaces na poziomie Pro i GitHub Copilot.

**1. Załóż konto** (pomiń, jeśli już masz):

1. Wejdź na [github.com/signup](https://github.com/signup) i podaj adres e-mail, hasło i nazwę użytkownika. Nazwa będzie widoczna publicznie, np. w adresach Twoich repozytoriów, więc wybierz taką, której użyjesz też zawodowo.
2. Potwierdź adres e-mail kodem, który przyjdzie na skrzynkę.
3. W [ustawieniach adresów e-mail](https://github.com/settings/emails) dodaj i potwierdź swój **adres uczelniany AGH**. Weryfikacja studencka idzie najszybciej, gdy konto ma potwierdzony adres szkoły ([instrukcja](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/adding-an-email-address-to-your-github-account)).

Szczegóły: [Creating an account on GitHub](https://docs.github.com/en/account-and-profile/how-tos/account-management/creating-an-account-on-github).

**2. Złóż wniosek o GitHub Education:**

1. Wejdź w [Settings → Education benefits](https://github.com/settings/education/benefits).
2. W sekcji „GitHub Education” kliknij **Start an application**.
3. Wybierz AGH jako szkołę i dołącz dowód, że studiujesz: zdjęcie legitymacji z aktualną datą ważności, plan zajęć albo zaświadczenie o studiowaniu.
4. Kliknij **Submit application** i poczekaj na decyzję. Weryfikacja może chwilę potrwać, dlatego złóż wniosek od razu, a nie w dniu zajęć.

Wymagania i rozwiązywanie problemów: [Apply to GitHub Education as a student](https://docs.github.com/en/education/about-github-education/github-education-for-students/apply-to-github-education-as-a-student) · [kłopoty z dostępem](https://docs.github.com/en/education/about-github-education/github-education-for-students/solving-problems-with-your-github-education-access) · [pomoc GitHub Education](https://support.github.com/contact/education).

**3. Co zyskujemy w Codespaces:**

| Plan | Czas obliczeń miesięcznie | Na maszynie 4-core, której używamy | Miejsce na dysku |
|---|---|---|---|
| GitHub Free | 120 h | ok. 30 h | 15 GB-miesiąc |
| GitHub Pro (GitHub Education) | 180 h | ok. 45 h | 20 GB-miesiąc |

Maszyna 4-rdzeniowa zużywa limit dwa razy szybciej niż najmniejsza, 2-rdzeniowa. Zatrzymuj codespace po zajęciach (**github.com/codespaces → … → Stop codespace**); domyślnie zatrzymuje się sam po 30 minutach bezczynności. Źródło: [GitHub Codespaces billing](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces).

**4. Zrób fork repozytorium kursu:** na stronie [michalbrys/big-data-nosql-workshop](https://github.com/michalbrys/big-data-nosql-workshop) kliknij **Fork → Create fork** ([bezpośredni link](https://github.com/michalbrys/big-data-nosql-workshop/fork)), a codespace uruchamiaj zawsze w swoim forku (**Code → Codespaces → Create codespace on main**). Tylko tam zapiszesz swoją pracę (`git push`). Nowe laboratoria i rozwiązania pobierzesz co tydzień przyciskiem **Sync fork → Update branch**, a w codespace poleceniem `git pull`: [szczegóły](../README.md#własny-fork-i-cotygodniowe-aktualizacje).

## Przed zajęciami

1. Uruchom obraz kursu w GitHub Codespaces na swoim forku (maszyna 4-core) albo lokalnie w Dockerze. Instrukcja: [labs/environment](../environment/README.md). Po starcie terminal powinien pokazać `OK: environment ready for the labs`.
2. Pobierz dane, najlepiej w domu, bo to 12 plików po kilkadziesiąt MB. Trafią do `labs/data/`:
   ```bash
   python labs/environment/download_data.py
   ```
3. Sprawdź, czy `java -version` pokazuje Javę 17 lub nowszą. PySpark 4 nie ruszy na starszej. W obrazie kursu jest Java 17.

## Plan zajęć

| Minuty | Zadanie | Co robimy |
|---|---|---|
| 0–15 | Zadanie 0. Start | uruchamiamy sesję Sparka i otwieramy Spark UI (port 4040, w Codespaces zakładka **PORTS**) |
| 15–40 | Zadanie 1. Rozpoznanie w pandas | badamy jeden miesiąc: schemat, pamięć, anomalie, napiwki |
| 40–70 | Zadanie 2. Ten sam wynik czterema narzędziami | liczymy to samo zapytanie dla 1, 3 i 12 miesięcy i mierzymy |
| 70–85 | Zadanie 3. Dyskusja | odpowiadamy na pytania o skalę i wybór narzędzia |
| 85–90 | Oddanie | zapisujemy tabelę i wniosek |

## Zadanie 0. Start (15 min)

Uruchom w notatniku sesję Sparka w trybie lokalnym. Otwórz Spark UI i znajdź zakładkę **Environment**. Ile rdzeni widzi Spark? Gdzie jest ustawiona pamięć drivera?

## Zadanie 1. Rozpoznanie w pandas (25 min)

Wczytaj **jeden** miesiąc (`yellow_tripdata_2024-04.parquet`) w całości i odpowiedz:

1. Ile wierszy i kolumn ma ramka? Ile pamięci zajmuje według `memory_usage(deep=True)`?
2. Ile jest przejazdów z ujemną opłatą, z zerowym dystansem, z odbiorem poza kwietniem i z końcem przed początkiem?
3. Jak średni napiwek zależy od sposobu płatności (`payment_type`)? Dlaczego przy gotówce wychodzi niemal zero?
4. Oszacuj z jednego miesiąca, ile pamięci zająłby cały rok. Zmieści się na laptopie z 8 GB RAM?

## Zadanie 2. Ten sam wynik czterema narzędziami (30 min)

Policz w pandas, Polars, DuckDB i PySpark **dokładnie to samo**:

- **Dane:** 1, 3 i 12 pierwszych miesięcy okna kursu.
- **Kolumny:** `tpep_pickup_datetime`, `PULocationID`, `fare_amount`, `trip_distance`.
- **Filtr:** `fare_amount > 0`, `trip_distance > 0`, odbiór w przedziale [początek pierwszego miesiąca, początek miesiąca po ostatnim).
- **Złączenie:** `PULocationID` z `LocationID` w tabeli stref, z niej kolumna `Borough`.
- **Wynik:** dla każdej pary (dzielnica, godzina odbioru): liczba przejazdów i średnia `fare_amount`, posortowane po dzielnicy i godzinie.

Mierz **czas zapytania**, **czas całkowity** (ze startem narzędzia) i **szczytową pamięć**. Każdy pomiar uruchamiaj w osobnym procesie, bo awaria pandas nie może zabić naszego notatnika. Na koniec sprawdź, czy wszystkie narzędzia dały identyczny wynik.

Pomiary i porównanie mamy gotowe w katalogu [starter/](starter/): `bench.py` uruchamia każde narzędzie w osobnym procesie (przez `run.py`) i mierzy czas oraz pamięć, a `compare.py` sprawdza zgodność wyników. Ścieżki, listę miesięcy, kolumny i przedział dat daje moduł [`common.py`](starter/common.py) (`files(n)`, `date_range(n)`, `ZONES`). Naszym zadaniem są cztery moduły w tym samym katalogu: `l1_pandas.py`, `l1_polars.py`, `l1_duckdb.py` i `l1_spark.py`. Każdy ma funkcję `query(n)`, która zwraca ramkę pandas z kolumnami `Borough`, `hour`, `trips`, `avg_fare`. Moduł może też mieć funkcję `prepare()`, np. ze startem sesji Sparka: `run.py` wywoła ją przed zapytaniem i nie wliczy do czasu zapytania.

## Zadanie 3. Dyskusja (15 min)

1. Przy jakiej skali pandas pada i dlaczego właśnie tam?
2. Dlaczego Polars i DuckDB są szybsze na tym samym laptopie?
3. Ile kosztuje start Sparka i kiedy ten koszt się zwraca?
4. Czym różni się `local[*]` od prawdziwego klastra?
5. Czy 42 mln przejazdów to Big Data?

## Oddanie

Do końca tygodnia oddajemy notatnik z tabelą pomiarów (1, 3, 12 miesięcy × 4 narzędzia), wynikiem `compare.py` i wnioskiem w 5 zdaniach: *które narzędzie przy jakiej skali i dlaczego*. Każde twierdzenie poprzyj liczbą z tabeli.

## Uwaga o pomiarach w Codespaces

Codespace 4-core ma 16 GB RAM, czyli dwa razy więcej niż laptop z historii. Pandas z 4 kolumnami zwykle zmieści tu cały rok, więc w dyskusji porównuj przede wszystkim **szczytową pamięć** z tabeli pomiarów z limitem 8 GB laptopa, a nie samo to, czy proces się skończył.

Pomiary uruchamiamy z katalogu z kodem:

```bash
cd labs/lab1/starter
python bench.py                  # 12 pomiarów: 4 narzędzia x (1, 3, 12 miesięcy)
python compare.py 1 && python compare.py 3 && python compare.py 12
```
