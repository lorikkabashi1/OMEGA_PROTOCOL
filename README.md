# OMEGA PROTOCOL
## Sistem autonom me shumë robotë në një megastrukturë aliene të panjohur

OMEGA PROTOCOL është projekt edukativ në Python që modelon një mjedis si graf të ponderuar. Tre robotë me role të ndryshme eksplorojnë dhoma, planifikojnë rrugë, ndajnë detyra, menaxhojnë kapacitetin e bartjes dhe reagojnë ndaj një armiku dhe ngjarjeve dinamike.

**Lënda:** Dizajni dhe Analiza e Algoritmeve  
**Profesori:** Avni Rexhepi  
**Asistenti:** Adrian Ymeri

## Përmbajtja e repository-t

- `algorithms/` – Dijkstra, A*, caktimi Greedy i detyrave, koordinimi me rezervime, Knapsack, Minimax dhe Alpha-Beta.
- `environment/` – grafiku, ngjarjet dinamike, njohuritë e pjesshme dhe vendimet e pakthyeshme.
- `robots/` – modeli i robotëve dhe rolet.
- `enemies/` – sjellja e armikut.
- `simulation/` – misioni demonstrues dhe vizualizimi Pygame.
- `tests/` – testet automatike.
- `results/` – rezultatet CSV, tabelat dhe grafikët e benchmark-ut.
- `docs/` – raporti teknik.
- `demo/` – demonstrimi në një hartë të re.

## Kërkesat paraprake

- Python 3.10 ose më i ri (rekomandohet versioni që është përdorur në zhvillim).
- pip.
- Windows, Linux ose macOS.
- Për vizualizim kërkohet Pygame CE.

## Instalimi në Windows PowerShell

Hap PowerShell në folderin kryesor të repository-t dhe ekzekuto:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Nëse PowerShell e bllokon aktivizimin e ambientit virtual, mund të ekzekutosh drejtpërdrejt Python-in e ambientit:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Ekzekutimi

Nis simulimin kryesor:

```powershell
python main.py
```

Nis benchmark-un e navigimit:

```powershell
python benchmark.py
```

Nis krahasimin Minimax / Alpha-Beta:

```powershell
python minimax_benchmark.py
```

Nis demonstrimin në hartën e re:

```powershell
python demo/unseen_environment.py
```

## Testet automatike

Nga folderi kryesor:

```powershell
python -m unittest discover -s tests -v
```

Në ekzekutimin e fundit të raportuar gjatë zhvillimit, 14 teste përfunduan me sukses (`Ran 14 tests ... OK`). Ekzekutoji sërish në kompjuterin ku dorëzohet projekti për të verifikuar versionin përfundimtar.

## Kontrollet e simulimit Pygame

- `1`, `2`, `3` – zgjedh robotin.
- `A`, `B`, `C`, `D`, `E`, `F` – kërkon lëvizjen drejt dhomës përkatëse në hartën bazë.
- `M` – aktivizon vendimmarrjen Minimax/Alpha-Beta.
- `ESC` – mbyll simulimin.

Kontrollet e sakta varen nga versioni i `simulation/visualization.py`.

## Rezultatet eksperimentale

`results/benchmark_results.csv` përmban kohën, memorien kulmore, nyjet e zgjeruara dhe koston e rrugës për Dijkstra dhe A* në harta 10x10, 32x32 dhe 100x100.

`results/minimax_results.csv` përmban kohën dhe nyjet e eksploruara për Minimax dhe Alpha-Beta në thellësitë 2–5.

Grafikët janë te `results/performance_graphs/`, ndërsa tabelat dhe shpjegimet te `results/result_tables/`.

**Shënim metodologjik:** matjet e ruajtura janë matje të një ekzekutimi të vetëm dhe jo mesatare të shumë përsëritjeve. Koha ndikohet nga kompjuteri dhe ngarkesa e sistemit. Nuk janë regjistruar ende matje numerike të cilësisë së misionit; kjo mungesë dokumentohet te `results/mission_quality_metrics.csv`.

## Kufizime të njohura

- Benchmark-et e dokumentuara nuk mbulojnë të gjitha madhësitë ekstreme të kërkuara në specifikim.
- Rezervimet e koordinimit prodhojnë orar, por demonstrimi i integruar nuk i ekzekuton automatikisht të gjitha lëvizjet e atij orari.
- Përzgjedhja Knapsack kthen artefaktet optimale, por nuk i shton automatikisht në inventarin e robotit.
- Sjellja e armikut dhe Minimax janë modele të thjeshtuara për demonstrim.
- Metrikat e cilësisë së misionit duhet të maten në eksperimente të dedikuara.

## Struktura e pritshme

```text
OMEGA-PROTOCOL/
├── algorithms/
├── environment/
├── robots/
├── enemies/
├── simulation/
├── tests/
├── results/
├── docs/
├── demo/
├── main.py
├── benchmark.py
├── minimax_benchmark.py
├── README.md
├── requirements.txt
└── .gitignore
```
