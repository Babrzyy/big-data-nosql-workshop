# Laboratoria

Siedem laboratoriów po 90 minut buduje jeden potok na danych NYC TLC (żółte taksówki, IV 2024 – III 2025). Laboratorium N korzysta z tabel zbudowanych na laboratorium N−1.

| Laboratorium | Temat | Produkt | Materiały |
|---|---|---|---|
| L1 | Pierwszy duży zbiór: pandas, Polars, DuckDB i Spark | porównanie czasu i pamięci dla 1, 3 i 12 miesięcy | [lab1](lab1/) |
| L2 | Parquet, partycje i Delta Lake | tabele bronze i silver | [lab2](lab2/) |
| L3 | ETL w PySpark i optymalizacja zapytań | tabele gold i raport z dwóch optymalizacji | [lab3](lab3/) |
| L4 | Strumień i architektura Lambda | warstwa szybka w Delta i widok w DuckDB | [lab4](lab4/) |
| L5 | MLlib i MLflow: model czasu przejazdu | model w MLflow i krzywa uczenia | [lab5](lab5/) |
| L6 | MNK w rozproszeniu i różnica w różnicach | oszacowanie efektu opłaty za wjazd | [lab6](lab6/) |
| L7 | HyperLogLog, Count-Min i próbkowanie | tabela błąd–czas–pamięć i dzienne szkice HLL | [lab7](lab7/) |

## Struktura

```
labs/
├── environment/     obraz kursu: Dockerfile, pakiety, test środowiska, pobieranie danych (devcontainer dla Codespaces)
├── data/            pliki TLC, pobierane skryptem environment/download_data.py (poza repozytorium)
├── tables/          tabele Delta tworzone od L2 (poza repozytorium)
├── lab1/
│   ├── README.md        instrukcja dla studentów
│   ├── starter/         moduły pomocnicze; tu zapisujemy własne notatniki i skrypty
│   ├── SOLUTION.md      rozwiązanie wzorcowe, kryteria oceny, odpowiedzi do pytań z W1 (po zajęciach)
│   └── solution/        kod rozwiązania (po zajęciach)
├── lab2/ (ta sama struktura)
└── lab3/ … lab7/ (ta sama struktura)
```

## Szybki start

1. Zrób fork repozytorium kursu i otwórz swój fork w GitHub Codespaces (szczegóły niżej) albo w Dockerze: [environment/README.md](environment/README.md).
2. Pobierz dane: `python labs/environment/download_data.py`.
3. Przejdź do instrukcji [L1](lab1/README.md).

## Własny fork i cotygodniowe aktualizacje

Pracujemy we własnym forku repozytorium kursu. Tylko do niego możemy wysyłać zmiany (`git push`): codespace uruchomiony wprost na repozytorium kursu nie zapisze naszej pracy na GitHubie.

1. Na stronie repozytorium kursu [michalbrys/big-data-nosql-workshop](https://github.com/michalbrys/big-data-nosql-workshop) kliknij **Fork → Create fork** (albo od razu: [utwórz fork](https://github.com/michalbrys/big-data-nosql-workshop/fork)). Zostaw zaznaczone **Copy the main branch only**.
2. W swoim forku kliknij **Code → Codespaces → Create codespace on main** i wybierz maszynę **4-core**.
3. Własne notatniki i skrypty zapisuj w katalogu `labs/labN/starter/` danego laboratorium i wysyłaj je do forka: panel **Source Control** w VS Code albo `git add`, `git commit`, `git push`. Dane i tabele (`labs/data/`, `labs/tables/`) są w `.gitignore`, więc nie trafią do forka.

Co tydzień przed zajęciami w repozytorium kursu pojawia się instrukcja kolejnego laboratorium, a po zajęciach rozwiązanie wzorcowe. Żeby je dostać:

1. Na stronie swojego forka kliknij **Sync fork → Update branch**.
2. W codespace pobierz zmiany: **Source Control → … → Pull** albo `git pull`.

Aktualizacje tylko dodają nowe pliki. Konfliktów nie będzie, jeśli nie zmieniamy plików z repozytorium kursu, np. modułów pomocniczych w `starter/`: własny kod zapisujemy w nowych plikach. Fork repozytorium publicznego jest publiczny, więc nie zapisuj w nim haseł ani tokenów. Więcej: [Syncing a fork](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork).
