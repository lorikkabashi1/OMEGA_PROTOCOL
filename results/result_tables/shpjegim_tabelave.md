# Si të lexohen tabelat

## Tabela e navigimit
- **Harta**: dimensionet e rrjetit të testuar. Për shembull 10x10 ka 100 nyje.
- **Algoritmi**: Dijkstra ose A*.
- **Koha (ms)**: koha e matur për ekzekutimin e algoritmit në atë provë.
- **Memoria (KB)**: memoria kulmore e matur gjatë provës me `tracemalloc`.
- **Nyje të zgjeruara**: sa nyje u hoqën/zgjeruan gjatë kërkimit sipas numëruesit të benchmark-ut.
- **Kostoja**: kostoja totale e rrugës së gjetur. Për secilën hartë të testuar të dy algoritmet gjetën të njëjtën kosto.

## Tabela Minimax kundrejt Alpha-Beta
- **Thellësia**: sa gjysmë-lëvizje shqyrtohen në pemën e vendimeve.
- **Nyje**: sa gjendje u vizituan nga algoritmi.
- **Reduktimi**: përqindja e nyjeve më pak të vizituara nga Alpha-Beta krahasuar me Minimax.
- Koha është matje e një ekzekutimi të vetëm; ndryshon sipas kompjuterit, gjendjes dhe renditjes së lëvizjeve.

## Kufizim i rëndësishëm
Në rezultatet e ruajtura deri tani nuk ka vlera të matjes së cilësisë së misionit (p.sh. përqindja e misioneve të përfunduara, energjia përfundimtare ose artefaktet e mbledhura). Për këtë arsye `mission_quality_metrics.csv` i shënon si “Nuk është matur”. Mos i paraqit si zero dhe mos i plotëso me vlera të supozuara.
