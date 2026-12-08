# Środowisko laboratoriów: GitHub Codespaces i Docker

Jeden obraz na wszystkie laboratoria L1–L7. Działa jako devcontainer w GitHub Codespaces i lokalnie w Dockerze.

| Składnik | Wersja | Uwagi |
|---|---|---|
| Python | 3.12 | obraz `mcr.microsoft.com/devcontainers/python:1-3.12-bookworm` |
| Java | OpenJDK 17 | PySpark 4 i Delta Lake 4 wymagają Javy 17+ |
| PySpark | 4.2.x | Delta Lake 4.4.x nie obsługuje jeszcze Sparka 4.3 |
| delta-spark | 4.4.1 | biblioteki Maven pobrane do obrazu przy budowie |
| DuckDB | 2.0.x (LTS) | rozszerzenia `delta` i `icu` zainstalowane w obrazie |
| Polars, pandas, pyarrow, psutil | najnowsze zgodne | |
| JupyterLab, MLflow | najnowsze zgodne | MLflow przyda się w L5 |

## Pliki

| Plik | Do czego służy |
|---|---|
| `../../.devcontainer/devcontainer.json` | punkt wejścia dla Codespaces: buduje obraz z tego katalogu, przekierowuje porty 4040 (Spark UI), 5000 (MLflow), 8888 (Jupyter) i wymaga maszyny 4 rdzenie / 16 GB RAM |
| `Dockerfile` | definicja obrazu kursu |
| `requirements.txt` | pakiety Pythona z przypiętymi wersjami |
| `warm_cache.py` | przy budowie obrazu pobiera biblioteki Delta Lake i rozszerzenia DuckDB, żeby na zajęciach nic nie ściągało się z sieci |
| `post_create.sh` | uruchamiany raz po utworzeniu codespace'a: test środowiska i podpowiedzi |
| `check_environment.py` | 30-sekundowy test: wersje, Spark z Delta Lake, ta sama tabela w DuckDB |
| `download_data.py` | pobiera dane na cały kurs do `labs/data` (12 plików TLC i tabelę stref) |

GitHub Codespaces szuka konfiguracji tylko w katalogu `.devcontainer/` w korzeniu repozytorium, dlatego tam leży krótki `devcontainer.json`, a cała reszta jest tutaj.

## Start w GitHub Codespaces

1. Zrób fork repozytorium kursu ([utwórz fork](https://github.com/michalbrys/big-data-nosql-workshop/fork)), a potem na stronie swojego forka: **Code → Codespaces → Create codespace on main**. Fork i cotygodniowe aktualizacje: [labs/README.md](../README.md#własny-fork-i-cotygodniowe-aktualizacje).
   Przy wyborze maszyny weź **4-core**: konfiguracja wymaga 4 rdzeni i 16 GB RAM.
2. Pierwsze uruchomienie buduje obraz (kilka minut). Na koniec terminal pokaże wynik `check_environment.py`, zakończony linią `OK: environment ready for the labs`.
3. Pobierz dane, raz na cały kurs (ok. 700 MB):
   ```bash
   python labs/environment/download_data.py
   ```
4. Spark UI: po starcie sesji Sparka otwórz zakładkę **PORTS** i port **4040**.

**Limit godzin.** Konto GitHub Education daje 180 rdzeniogodzin miesięcznie, czyli ok. 45 godzin na maszynie 4-rdzeniowej. Zatrzymuj codespace po zajęciach (**Codespaces → Stop**); domyślnie zatrzymuje się sam po 30 minutach bezczynności.

## Notatniki Jupyter

Notatniki otwiera się wprost w edytorze codespace'a (rozszerzenie Jupyter jest zainstalowane). Przy pierwszym uruchomieniu komórki VS Code prosi o jądro: **Select Kernel → Python Environments → Python 3.12 (`/usr/local/bin/python`)**. Nie wybieraj „Create Python Environment”: nowe środowisko nie ma pakietów kursu. Katalogiem roboczym notatnika jest katalog, w którym leży plik, dlatego własne notatniki zapisujemy w katalogu `starter/` danego laboratorium, obok modułów pomocniczych. Pierwsza komórka ze Sparkiem wypisuje kilka ostrzeżeń JVM (`WARN Utils`, `NativeCodeLoader`): są niegroźne.

Rozwiązania wzorcowe pojawiają się po zajęciach w katalogach `labs/labN/solution/`, także jako notatniki `LN_solution.ipynb`.

## Start lokalnie w Dockerze

Najprościej: VS Code z rozszerzeniem *Dev Containers* → **Reopen in Container**. Bez VS Code:

```bash
docker build -t bda-kurs labs/environment
docker run -it --rm -p 4040:4040 -p 8888:8888 -v "$PWD":/workspace -w /workspace bda-kurs bash
python labs/environment/check_environment.py
```

Zalecane co najmniej 8 GB RAM dla Dockera.

## Częste problemy

| Objaw | Rozwiązanie |
|---|---|
| `UnsupportedClassVersionError` | Java starsza niż 17; w obrazie kursu nie wystąpi, sprawdź `java -version` |
| Spark UI nie otwiera się | sesja Sparka musi działać; port 4040 w zakładce PORTS, kolejna sesja dostaje 4041 |
| `OutOfMemoryError` w Sparku | zwiększ `spark.driver.memory` przed startem sesji; w notatniku zrestartuj jądro |
| brak miejsca na dysku | `du -sh labs/tables labs/data`; tabele z L2 i ich wersje zajmują kilka GB |
