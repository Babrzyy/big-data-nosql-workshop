# Big Data and NoSQL / Big Data Analytics

Materiały kursu dla studiów II stopnia na kierunku Informatyka i Ekonometria (AGH): 7 wykładów i 7 laboratoriów po 90 minut. Laboratoria budują jeden potok na danych NYC TLC (żółte taksówki, IV 2024 – III 2025): od pandas, Polars, DuckDB i Sparka, przez Delta Lake, strumienie i MLlib, po ekonometrię na pełnych danych.

```
labs/                laboratoria
├── environment/     obraz kursu dla GitHub Codespaces i Dockera (PySpark 4.2, Delta Lake 4.4.1, DuckDB 2.0), pobieranie danych
├── lab1/            L1. pandas, Polars, DuckDB i Spark
├── lab2/            L2. Parquet, partycje i Delta Lake
├── lab3/            L3. ETL w PySpark i optymalizacja zapytań
├── lab4/            L4. Strumień i architektura Lambda
├── lab5/            L5. MLlib i MLflow: model czasu przejazdu
├── lab6/            L6. MNK w rozproszeniu i różnica w różnicach
└── lab7/            L7. HyperLogLog, Count-Min i próbkowanie
.devcontainer/       punkt wejścia dla Codespaces (buduje obraz z labs/environment)
```

## Start

1. [Utwórz fork](https://github.com/michalbrys/big-data-nosql-workshop/fork) repozytorium (https://github.com/michalbrys/big-data-nosql-workshop), a potem w swoim forku **Code → Codespaces → Create codespace on main**, maszyna 4-core. Jak pobierać co tydzień nowe laboratoria: [labs/README.md](labs/README.md#własny-fork-i-cotygodniowe-aktualizacje). Praca lokalna w Dockerze: [labs/environment](labs/environment/README.md).
2. `python labs/environment/download_data.py`, czyli dane na cały kurs (ok. 700 MB).
3. Instrukcje i harmonogram: [labs/README.md](labs/README.md). Instrukcja kolejnego laboratorium pojawia się przed zajęciami, a rozwiązanie wzorcowe po zajęciach.
