# Audyt nowości naukowej MSC-RVI-P01 dla ICAISC 2027

**Wersja raportu:** 1.0.0 | **Data:** 2026-12-06 | **Decyzja dla zadania 1:** REVISE

## 1. Werdykt i teza

**REVISE.** Diagnostyka faktycznie wybranego pierwszego ruchu względem dokładnego orakla wnosi informację ponad ranking polityk. Nie ustalono jednak nowości samej koncepcji stanów bez wykonalnej kontynuacji ani nowości algorytmu. Wkład należy ograniczyć do eksploracyjnej, reprodukowalnej diagnozy porażek w konkretnym skończonym benchmarku inspekcji. To nie jest zgoda na zgłoszenie artykułu.

**Teza w jednym zdaniu:** W archiwalnym benchmarku inspekcji o znanej geometrii dokładny orakl i zapis pierwszego ruchu pozwalają rozdzielić niewykonalność zadania, wybór legalnego ruchu uniemożliwiającego pełne pokrycie oraz porażkę mimo zachowania wykonalnej kontynuacji, ujawniając różne profile porażek polityk o odmiennym nakładzie planowania.

Najmocniejszy argument przeciw tezie o nowości metodologicznej: rozpoznawanie stanów bez drogi do celu oraz porównywanie heurystyk pod względem struktury przestrzeni stanów są od dawna znane w planowaniu klasycznym. Szczególnie bliskie są Hoffmann (2001), §4, oraz Seipp et al. (2016), §4, definicja 5. Singh et al. (2009), §4, ryc. 3, pokazują ponadto wpływ wyboru pierwszej lokalizacji na osiągalny zysk w zadaniu budżetowanym. Wniosek o wartości diagnostycznej R06 nie wymaga twierdzenia, że którekolwiek z tych pojęć jest nowe.

Warunek zmiany decyzji na PASS: niezależna weryfikacja przedstawionego niżej połączenia rekordów R05/R06 oraz wykazanie w ukierunkowanym przeglądzie najbliższych benchmarków inspekcji, że jawna dekompozycja zaobserwowanych porażek na kategorie pierwszego ruchu stanowi konkretny, odróżnialny wkład aplikacyjny. Nowe symulacje nie są potrzebne do sformułowania wąskiej tezy. Jeżeli odnajdzie się benchmark o tej samej diagnostyce, należy ograniczyć wkład do udokumentowanego studium porównawczego lub replikacji, bez deklaracji oryginalności metody.

## 2. Stan źródeł i proweniencja

- Repozytorium: `MatPomGit/msc-rvi`; gałąź `manuscript/msc-rvi-p01-icaisc`; [SHA analizy](https://github.com/MatPomGit/msc-rvi/commit/d2bcb607f24d764ede4dd2a30734be147e0de3fc): `d2bcb607f24d764ede4dd2a30734be147e0de3fc`.
- Odczytano `AGENTS.md`, standard języka, dokumentację literaturową, szkic `MSC-RVI-P01_draft_v1.1.0.tex`, `README-ROBOCZY.md`, `r06-report.json`, `test_rvi_r06_v1.0.0.py` oraz `experiments/exp01_benchmark/protocol.md`. W rekurencyjnym drzewie badanej rewizji nie występuje inny `AGENTS.md`. [Katalog szkicu](https://github.com/MatPomGit/msc-rvi/tree/d2bcb607f24d764ede4dd2a30734be147e0de3fc/manuscripts/MSC-RVI-P01/icaisc).
- [Protokół 1.4.1](https://github.com/MatPomGit/msc-rvi/blob/d2bcb607f24d764ede4dd2a30734be147e0de3fc/experiments/exp01_benchmark/protocol.md), blob `20e26c19f959bc0c4825f8a8339db50a695be509`: projekt prospektywny, niezarejestrowany i niezamrożony. Pierwotny estymand to sparowana różnica degradacji skuteczności między warunkiem nominalnym a zrównoważonymi warunkami utrudnionymi, z rodziną geometrii jako jednostką wnioskowania. Nie jest to estymand analizowanego R06.
- [Przypięte archiwum R06](https://github.com/MatPomGit/msc-rvi/blob/f2278a3d98b3788772fde7071f3ad6ccd873a060/research/evidence/p01/rvi-r03-r06/rvi_r06_results.json), commit `f2278a3d98b3788772fde7071f3ad6ccd873a060`, blob `cb03c57cdde885c9e0d53ad9c55819e5b4d41383`, 974504 bajty według drzewa i 974504 znaki pobranego JSON. Zgodność identyfikatora Git potwierdzono przez metadane odczytu i drzewa; nie przeliczano niezależnie SHA-1 pełnego pliku R06. Przeliczono agregaty z odczytanych 1728 rekordów, a nie tylko z raportu zbiorczego.
- [Proweniencja i kod historyczny](https://github.com/MatPomGit/msc-rvi/tree/f2278a3d98b3788772fde7071f3ad6ccd873a060/research/evidence/p01/rvi-r03-r06): `PROVENANCE.txt`, `rvi_r05_audit.py`, `rvi_r05_structural_audit.json`, `rvi_r06_audit.py`. Kod orakla: [`src/rvi/oracle.py`](https://github.com/MatPomGit/msc-rvi/blob/f2278a3d98b3788772fde7071f3ad6ccd873a060/src/rvi/oracle.py), funkcje `exact_oracle` i `diagnose_trials`. R06 archiwizuje porównanie wykonane na niezmiennym artefakcie R05; kanoniczny head R06 `e87f7376a6346db9a0f835b15b2b44cf5302ebcb` według proweniencji, `source_sha` zapisany w danych R06 to checkout R05 `ac0e5bc95bbfcfa2a4743fa8b15a556a004689f4`.
- Odzyskano [artefakt R05 nr 14941045859](https://github.com/MatPomGit/msc-rvi/actions/runs/45434788504) przez GitHub Actions. Samodzielnie obliczony SHA-256 ZIP: `3b3c9d4f5da790be44748d28eeee915561d6480996ae25027396618e15adb8c7`, SHA-256 `decision-population.json`: `e8cffba110dd20e81f90fd2df7d8f3eb037092663ae4f4ac604eafd790a723c3`. Oba zgodne z R06 i `PROVENANCE.txt`. Zweryfikowano 98/98 sum członków ZIP (kompletność nazw i zgodność hashy) oraz 192/192 hashy scen. Schemat populacji 1.0.0, seed 20261125, `stage=exploratory_not_confirmatory`, `partition=development_decision`, `policy_evaluations=0` w populacji R05.

**Zakres modelu:** osiem syntetycznych rodzin, 64 sceny bazowe, po trzy budżety (0,80; 1,05; 1,40), sześć lub osiem pozycji widokowych, dwa poziomy pola widzenia, obecność lub brak przeszkody. Orakl enumeruje legalne prefiksy ciągów różnych kandydatów, dopuszcza ruchy bez przyrostu pokrycia. Nie obejmuje powrotów do pozycji, optymalizacji ciągłego toru, nieznanej geometrii ani fizycznej wykonalności. Budżety skalowano według minimalnego czasu pełnego pokrycia w scenach strukturalnie wykonalnych; w pozostałych stosowano wartość zastępczą. R06 nie jest potwierdzeniem prospektywnej hipotezy o degradacji nominalnej, walidacją sprzętu ani testem rozmytego systemu wnioskowania. Nie zmieniano protokołu.

## 3. Metryka wyszukiwania literatury

Data wyszukiwania: 6 grudnia 2026 r. Przeprowadzono celowany przegląd internetowy z odczytem tekstów artykułów: strony wydawców ScienceDirect (strona bibliograficzna, pełny tekst niedostępny w tym kanale), Springer Nature, SAGE, IJCAI Proceedings, repozytorium Warwick WRAP oraz tekstowe kopie artykułów na ResearchGate, Academia.edu i StudyLib. Wykorzystano również wyniki indeksów bibliograficznych, stron uczelni, arXiv i list cytowań. Nie przeprowadzano niezależnego wyszukiwania w płatnych bazach Scopus i Web of Science; nie jest to przegląd systematyczny ani pełny audyt wszystkich cytowań.

Główne rzeczywiście użyte zapytania (angielski):

- `Glorieux Franciosa Ceglarek 2020 coverage path planning targetted viewpoint sampling full text`; `Bircher 2016 three dimensional coverage path planning viewpoint resampling tour optimization full text`; `Singh Krause Guestrin Kaiser 2009 efficient informative sensing multiple robots full text`; `Scott Roth Rivest 2003 view planning automated three dimensional object reconstruction inspection full text`.
- `robot inspection budgeted viewpoint coverage exact oracle feasible route first action dead ends planning benchmark`; `robotic inspection budget constrained discrete viewpoints coverage orienteering exact optimal inspection path planning benchmark coverage budget`; `inspection planning budgeted coverage graph viewpoints exact optimal solutions sampling robotic inspection coverage budget`; `budgeted coverage path planning robotic inspection discrete viewpoints "orienteering" inspection coverage exact solver`.
- `robot inspection path planning budget constraints set coverage orienteering optimal discrete viewpoints inspection planning graph full text`; `Chakrabarty orienteering submodular orienteering Chekuri Pal recursive greedy 2005 full text`; `planning dead ends unsolvable states benchmark exact dead end detection action viability classical planning`; `Hoffmann 2005 where ignoring delete lists works local search topology planning dead ends full text`; `planning benchmark dead ends policy solvable states action selection exact oracle evaluation dead end planning`.
- `Glorieux Bircher inspection path planning cited by budgeted viewpoint graph inspection planning`; `"Glorieux" "Franciosa" "Ceglarek" "coverage" viewpoint sampling cited 2024 2025 inspection path`; `"Singh" "Krause" "Guestrin" "Kaiser" "informative" orienteering cited budgeted path planning 2023`.

**Śledzenie cytowań:** wstecz: Glorieux, tabela 1 i pozycje [10, 12] (Bircher 2018, 2016); Singh, §5 i algorytm 2 (Chekuri i Pal, 2005); Seipp et al., §4 (Hoffmann, 2005). W przód: Glorieux (2020) cytuje Bircher (2016); Fu et al. (2023), bibliografia, cytują Bircher (2016); [Optimization of image acquisition by automated white-light interferometers](https://doi.org/10.1007/s10845-023-02306-x), część dotycząca pokrycia, cytuje Glorieux (2020); Gospodnetic et al., [Viewpoint placement for inspection planning](https://doi.org/10.1007/s00138-021-01252-z), pozycja 3 bibliografii, cytują Scott (2003). Hoffmann (2001) i późniejsza praca Hoffmann (2005) reprezentują wcześniejsze badania topologii przestrzeni stanów. Dla Singh (2009) przejrzano również wyniki cytowań i prace rozwijające submodular orienteering, m.in. [Nonmyopic Adaptive Informative Path Planning](https://ijcai.org/proceedings/2009/306); nie potwierdzono kompletnej listy bezpośrednich cytowań naprzód tej wersji JAIR. Śledzenie jest selektywne, nie wyczerpujące.

**Kryterium wyboru:** bliskość formalnego zadania, modelu kosztów lub rozpoznawania stanów bez kontynuacji. Z czterech źródeł wyjściowych Scott (2003), [DOI](https://doi.org/10.1145/641865.641868), §2.4 i §3.2, pozostaje zweryfikowanym w tekście [przeglądem tła](https://studylib.net/doc/10509431/view-planning-for-automated-three-dimensional-object-reco...), a nie najbliższym benchmarkiem. W tabeli wybrano sześć prac. Prace o samym doborze punktów widokowych bez kosztu trasy są mniej adekwatne. Dodatkowe potencjalne źródła, m.in. Pěnička et al. (2019), [Physical Orienteering Problem](https://doi.org/10.1109/LRA.2019.2923949), oraz Randomized Anytime Orienteering (2017), [DOI](https://doi.org/10.1109/ICRA.2017.7989582), nie zostały zweryfikowane w pełnym tekście w tym audycie; nie wykorzystano ich do wniosku o braku precedensu. Hoffmann (2005), [DOI](https://doi.org/10.1613/JAIR.1747), rozpoznano jako ważne rozszerzenie prac nad dead ends, lecz nie przeprowadzono pełnej oceny tego artykułu. Nie wyciąga się z niego wniosków negatywnych.

## 4. Porównanie sześciu najbliższych prac

Weryfikacja oznacza dostęp do pełnego tekstu w postaci tekstowej i sprawdzenie wskazanych sekcji, nie tylko abstraktu. „Nie ustalono” oznacza brak podstaw do jednoznacznego ustalenia cechy, a nie dowód jej nieobecności.

| Praca i wskazanie w tekście | Cel | Budżet i przejścia | Potwierdzanie wykonalności i rola dokładnego rozwiązania | Sceny / nakład planowania | Pierwsze ruchy i rozróżnienie porażek |
|---|---|---|---|---|---|
| Glorieux et al. (2020), §2, §4.2, tabele 2 i 3 [DOI](https://doi.org/10.1016/j.rcim.2019.101843), [postprint](https://www.academia.edu/102695064/Coverage_path_planning_with_targetted_viewpoint_sampling_for_robotic_free_form_surface_inspection) | Pełne pokrycie i minimalizacja czasu cyklu | Ograniczenia kinematyczne i kolizyjne; koszt trasy jest celem, a nie stałym budżetem misji R06 | ILP lub zachłanne pokrycie zbioru, następnie weryfikacja kosztu i bezkolizyjności trasy; ILP służy do wyboru widoków, nie stanowi orakla pełnej budżetowanej trasy | Dwie przemysłowe części z blachy, odpowiednio 30 i 50 powtórzeń; liczba ocen widoków oraz koszt trasy, nie liczba sprawdzeń przejść | Nie ustalono analogicznej etykiety pierwszego ruchu ani klasyfikacji porażek polityk względem dokładnej wykonalności całej misji. |
| Bircher et al. (2016), §5.1–5.3, tabele 1–2, ryc. 3–6 [DOI](https://doi.org/10.1007/s10514-015-9517-1), [pełny tekst](https://www.researchgate.net/publication/283477135_Three-dimensional_coverage_path_planning_via_viewpoint_resampling_and_tour_optimization_for_aerial_robots) | Pełne pokrycie struktury, zmniejszanie kosztu trasy | Ograniczenia ruchu rotorcraft/fixed-wing, widoczności i kolizji; iteracyjna optymalizacja kosztu, nie zadany budżet R06 | Iteracyjne próbkowanie i optymalizacja trasy; sprawdzanie pokrycia i ograniczeń; nie ustalono dokładnego orakla niewykonalności zadanego budżetu | Udokumentowane przypadki turbiny, schodów i terenu górskiego; łączna liczba wszystkich wariantów nie ustalona; czas obliczeń, koszt trasy i iteracje | Nie ustalono oceny faktycznie wybranych pierwszych ruchów według ich dalszej wykonalności. |
| Fu et al. (2023), §3, §4.1, §7.1–7.3, ryc. 8–10 [DOI i pełny tekst](https://doi.org/10.1177/02783649231171646) | Maksymalizacja liczby POI, następnie minimalizacja długości trasy | Graf konfiguracji i legalnych ruchów, kolizje; długość jest drugim celem leksykograficznym, nie twardym budżetem misji | IRIS: wyszukiwanie na próbkowanych grafach; ustawienie p=1, epsilon=0 daje wariant optymalny na grafie użyty do porównania jakości planowania, nie do etykietowania porażek pierwszej akcji | Trzy typy: manipulator planarny, most UAV, inspekcja jamy opłucnej; po 10 przebiegów dla mostu i opłucnej; czas obliczeń, pokrycie, długość | Nie ustalono klasyfikacji wybranych pierwszych ruchów ani dekompozycji porażek przy budżecie misji. |
| Singh et al. (2009), §3–5, ryc. 3, algorytm 2, §8.1–8.2 [DOI](https://doi.org/10.1613/JAIR.2674), [pełny tekst](https://www.researchgate.net/publication/220543272_Efficient_Informative_Sensing_using_Multiple_Robots) | Maksymalizacja informacji (submodularny zysk) | Ograniczony koszt trasy/obserwacji, węzły startowe i końcowe | eSIP/eMIP z gwarancjami aproksymacji; w §4 porównanie zachłannego pierwszego wyboru z optymalnym przykładem analitycznym; nie orakl binarnego pełnego pokrycia | Eksperymenty jeziorne i rzeczne oraz symulacje na danych czujników; całkowita liczba scen nie ustalona; nakład obliczeniowy i zysk | Tak, analiza konsekwencji pierwszego wyboru w kontrprzykładzie (§4, ryc. 3). Nie ustalono empirycznego podziału wszystkich porażek na niewykonalne i porażki polityk w wykonalnych przypadkach. |
| Hoffmann (2001), §3–4, definicje 1–7, ryc. 1 [pełny tekst IJCAI](https://ijcai.org/proceedings/2001/63) | Osiągnięcie celu w klasycznych problemach planowania | Skierowana przestrzeń stanów, przejścia wynikające z operatorów; brak odpowiednika budżetu inspekcji | Analiza osiągalności celu i dokładnych/relaksowanych odległości do celu, klasyfikacja dead ends; diagnostyka struktury, nie tylko konkurencyjny planer | Domeny benchmarków AIPS, m.in. Freecell, Mprime i Mystery; liczba instancji nie ustalona; odsetek nierozpoznanych dead ends, odległości i trudność zadania | Rozróżnia stany bez kontynuacji, lecz nie ustalono dekompozycji wyników misji według rzeczywiście podjętej pierwszej akcji. |
| Seipp et al. (2016), §4, definicje 3–5, twierdzenie 1 i algorytm 1 [pełny tekst IJCAI](https://ijcai.org/proceedings/2016/459) | Osiągnięcie celu przez heurystyczne planowanie | Operatory w przestrzeni stanów; nie zadany budżet inspekcji | Własności heurystyk rozpoznających/omijających dead ends, formalne warunki rozwiązania oraz porażki; nie konkurencyjny orakl trasy inspekcyjnej | Klasyczne domeny planowania, łączna liczba instancji nie ustalona; w twierdzeniu 1 liczba rozwinięć stanów | Tak, formalna klasyfikacja następnika stanu wykonalnego jako wykonalnego/niewykonalnego, również przy stanie początkowym. Nie ustalono archiwalnej dekompozycji faktycznych pierwszych ruchów w inspekcji. |

**Najbliższa praca pod względem problemu:** Glorieux et al. (2020) ze względu na jawny cel pełnego pokrycia znanych powierzchni, dyskretny zbiór widoków oraz koszty i ograniczenia ruchu. Fu et al. (2023) są szczególnie bliskim odniesieniem dla grafowego modelu i porównania jakości z nakładem. **Najbliższa diagnostycznie:** Seipp et al. (2016), definicja 5, wprost rozróżnia wykonalne stany i ich niewykonalnych następników. Hoffmann (2001) daje empiryczny precedens badania częstości dead ends w benchmarkach. Singh et al. (2009) jest dodatkowym kontrprzykładem wobec twierdzenia, że analiza konsekwencji pierwszego wyboru w problemie budżetowanym sama stanowi nowość.

## 5. Co rzeczywiście pokazuje R06

### 5.1. Punkty kontrolne z archiwum

| Wskaźnik | Wynik | Status |
|---|---:|---|
| Przypadki scena–budżet / wiersze polityk | 192 / 1728 | zgodny |
| Rodziny / sceny bazowe | 8 / 64 | zgodny |
| Wykonalne / niewykonalne | 84 / 108 | zgodny |
| Wykonalne z pułapką / bez pułapki | 63 / 21 | zgodny |
| Gain per cost: ukończone / średnia sprawdzeń | 70/84 / 24,5714286 | zgodny |
| Horizon 3: ukończone / średnia sprawdzeń | 56/84 / 452,1071429 | zgodny |
| Gain per cost: z pułapką / bez | 49/63 / 21/21 | zgodny |
| Horizon 3: z pułapką / bez | 37/63 / 19/21 | zgodny |

Źródło: odczyt pełnego JSON R06, grupowanie po metodzie i flagach `feasible`, `order_sensitive`, `success`, średnia pola `expanded_transitions` w 84 wykonalnych przypadkach. Różnica skuteczności 16,7 p.p., licznik horizon 3 około 18,4 razy większy. Są to opisy archiwum, nie estymacja efektu przyczynowego ani czas CPU. Szkic i `r06-report.json` zawierają zgodne wartości. Pięć wcześniejszych polityk nie posiada porównywalnego licznika. Różnią się również kryteria oceny: horizon wybiera ciąg maksymalizujący pokrycie z preferencją czasu, gain per cost maksymalizuje lokalny przyrost powierzchni na jednostkę kosztu. W kodzie horizon dopuszcza rozszerzenia bez natychmiastowego zysku, a gain per cost odrzuca takie ruchy. Zatem nie izolowano wpływu samej głębokości planowania.

### 5.2. Trzy poziomy diagnostyki

1. Wykonalność sceny: `oracle.full_feasible` w R05 odpowiada `feasible` w R06. Jest to istnienie co najmniej jednej legalnej pełnej trasy w ograniczonym modelu.
2. Ekspozycja: `immediately_feasible_first_views` (A0) i `completion_feasible_first_views` (Afull) w R05. W scenach wykonalnych `order_sensitive` w R06 odpowiada niepustej różnicy A0 minus Afull. Nie oznacza wybrania ruchu. R05 zapisuje także `first_action_dead_end_fraction` i `oracle.first_full_min_times_s`.
3. Wybór polityki: `route[0]` w R06 jest identyfikatorem pierwszego **podjętego** ruchu (indeks od 1). W `rvi_r06_audit.py`, funkcja `evaluate`, `chosen.append(i+1)` następuje przed obsłużeniem błędu przejścia. Dlatego nie wolno utożsamiać zapisu z ruchem legalnie wykonanym dla wszystkich metod. Osobno klasyfikujemy brak pierwszej akcji, próbę niedopuszczalną, legalną pułapkę oraz ruch pozostawiający wykonalną kontynuację.

### 5.3. Nowe ustalenie z reanalizy istniejących danych, bez nowych przebiegów

Oryginalny artefakt zawiera per-akcyjne etykiety, których nie ma w samym `r06-report.json`. Połączono 84 identyfikatory `scene.scene_id` z odpowiadającymi identyfikatorami `scene_id` w R06. Sprawdzono zgodność uporządkowanych identyfikatorów, długości wektora kandydatów i ekspozycji `order_sensitive`: 0 rozbieżności dla 756 wierszy polityk w wykonalnych scenach. Zbiory A0/Afull odczytano z R05, a pierwsze wybory i wyniki z R06. Żaden przypadek ukończenia nie miał pierwszej akcji niedopuszczalnej, nieodwracalnej lub niezapisanej. Poniższe wartości obliczono przez połączenie odczytanych etykiet R05 z pełnym R06, nie przez ponowne planowanie.

| Polityka | Ukończenie | Porażka po wykonalnym pierwszym ruchu | Porażka po legalnym ruchu bez pełnej kontynuacji | Niedopuszczalna pierwsza próba | Brak pierwszej akcji |
|---|---:|---:|---:|---:|---:|
| fixed_order | 0 | 34 | 30 | 20 | 0 |
| greedy_coverage | 9 | 38 | 23 | 14 | 0 |
| greedy_distance | 62 | 22 | 0 | 0 | 0 |
| fixed_weight | 62 | 18 | 4 | 0 | 0 |
| fuzzy_budget | 62 | 18 | 4 | 0 | 0 |
| feasible_greedy | 17 | 39 | 28 | 0 | 0 |
| gain_per_cost | 70 | 10 | 4 | 0 | 0 |
| receding_horizon_2 | 41 | 21 | 22 | 0 | 0 |
| receding_horizon_3 | 56 | 4 | 24 | 0 | 0 |

Każdy wiersz ma mianownik 84. W grupie 63 scen z ekspozycją gain per cost faktycznie wybiera pułapkę 4/63 (6,3%), horizon 3 24/63 (38,1%). Wśród porażek wynosi to odpowiednio 4/14 (28,6%) oraz 24/28 (85,7%). Polityka `greedy_distance` ma identyczną liczbę ukończeń co `fixed_weight` i `fuzzy_budget` (62), ale nie wybiera żadnej legalnej pułapki, podczas gdy obie pozostałe wybierają po cztery. Jest to konkretny przykład dodatkowej informacji, której ranking nie zawiera.

**Dowód na pojedynczym rekordzie:** `decision_dev_001_n6_f55_o0_r105`: A0 = [1,2,3,4,5,6], Afull = [2]. `gain_per_cost` ma `route=[4,5,1]`, `success=false`, `failure_reason=no_feasible_positive_gain_plan`. Pierwszy wybór 4 jest legalny i uniemożliwia ukończenie. Ta sama scena przy `r140`: A0 = [1,2,3,4,5,6], Afull = [1,2,3,4,5]. Polityka wybiera trasę `[4,5,1,3]` i również nie kończy zadania, ale jej pierwszy ruch nie jest pułapką. Wynik binarny i sama etykieta ekspozycji nie odróżniają tych przypadków. To pokazuje, dlaczego potrzebne jest połączenie śladu polityki z etykietami per-akcyjnymi.

Wybór legalnej pułapki jest w modelu warunkiem wystarczającym niemożności ukończenia z tego prefiksu. Nie dowodzi jednak, że wymuszenie innego ruchu doprowadziłoby tę samą politykę do sukcesu. Porażka po ruchu wykonalnym nie identyfikuje kolejnego momentu utraty wykonalności. Nie przeprowadzano analizy kontrfaktycznej ani pełnej diagnostyki wszystkich kolejnych prefiksów.

### 5.4. Ograniczenie interpretacji ekspozycji

R05: przy budżecie 1,05 wszystkie 42 wykonalne przypadki mają pułapkę; przy 1,40 spośród 42 wykonalnych 21 ma pułapkę i 21 nie ma. Przy 0,80 żaden przypadek nie jest wykonalny. W luźniejszym budżecie gain per cost kończy 20/21 z pułapką oraz 21/21 bez; horizon 3 kończy 21/21 z pułapką oraz 19/21 bez. Zagregowany ujemny związek ekspozycji z ukończeniem nie jest zatem uniwersalny: dla horizon 3 przy stałym budżecie 1,40 kierunek się odwraca. Podział 63/21 częściowo odzwierciedla konstrukcję budżetu oraz geometrię. Nie przedstawiać go jako niezależnego efektu trudności lub przyczynowej miary ryzyka. Rozróżnienie rzeczywiście wybranych akcji jest mocniejszym argumentem opisowym.

## 6. Ocena nowości i twierdzenia

| Poziom | Ocena | Podstawa |
|---|---|---|
| Algorytm | Nie wykazano nowości | Gain per cost, zachłanne wybory, krótkie przeszukiwanie i dokładna enumeracja to znane rodziny metod. R06 nie izoluje pojedynczego mechanizmu. |
| Konstrukcja benchmarku | Ograniczony wkład aplikacyjny | Wspólne przypadki, orakl, jawny budżet, etykiety pierwszych ruchów, licznik przejść; tylko osiem syntetycznych rodzin, budżety kalibrowane oraklem, brak zewnętrznej walidacji. |
| Interpretacja | Wartościowa, ale nie nowa jako ogólna koncepcja | Konkretna dekompozycja porażek z §5.3 ujawnia profile nieodtwarzalne z samego rankingu; odpowiedniki dead ends istnieją w literaturze planowania. |

**Powiązanie twierdzeń z dowodami:** liczebności i nakład: JSON R06 oraz `r06-report.json`; zbiory legalnych i wykonalnych pierwszych ruchów: `decision-population.json` z artefaktu R05; pierwsza akcja: `route[0]` i `evaluate` w R06; kalibracja budżetu i definicja ekspozycji: `rvi_r05_audit.py`, `rvi_r05_structural_audit.json` i `src/rvi/oracle.py`; zakres prospektywny: protokół 1.4.1; precedens diagnostyczny: Hoffmann §4 i Seipp §4; precedens konsekwencji pierwszego wyboru pod budżetem: Singh §4; benchmarki pokrycia i kosztów: Glorieux §4.2, Fu §4 i §7, Bircher §5. Fakt, że zweryfikowane sekcje nie ujawniają analogicznej dekompozycji inspekcji, nie jest dowodem nieistnienia takiej pracy.

**Twierdzenia do usunięcia lub niedopuszczalne rozszerzenia:** nowy algorytm lub pierwszy benchmark tego rodzaju; ogólna przewaga heurystyki nad planowaniem wielokrokowym; czas planowania krótszy 18,4 razy (mierzono liczbę sprawdzonych przejść, nie czas); każda porażka w przypadku trap-positive była skutkiem wyboru pułapki; ekspozycja niezależnie zwiększa ryzyko niepowodzenia; efekt przyczynowy głębokości planowania; potwierdzony efekt rozmytych reguł; odporność na rzeczywiste czynniki środowiska; walidacja prospektywnego protokołu lub niezależna próba potwierdzająca. W aktualnym szkicu część tych granic już jest zapisana; należy je zachować, a nie przypisywać szkicowi twierdzeń, których nie zawiera. W Discussion zdanie o konieczności przyszłego sprawdzenia konkretnego pierwszego ruchu jest już nieaktualne w odniesieniu do samej klasyfikacji, ale pozostaje zasadne w odniesieniu do analizy kontrfaktycznej.

## 7. Proponowane akapity angielskie (wyłącznie do dalszej redakcji)

### Introduction

We report an exploratory diagnostic benchmark for budget-constrained inspection with known geometry and a finite set of candidate viewpoints. An exact finite-model reference identifies whether full coverage is feasible and which legal first actions preserve at least one complete route. By joining these action-level labels with archived policy traces, we distinguish infeasible missions from failures following an unrecoverable first action and failures despite a completion-feasible first action. On 84 feasible scene–budget cases, the gain-per-cost and three-step receding-horizon policies completed 70 and 56 cases, respectively; four and 24 failures followed an unrecoverable first action. The benchmark reports transition checks separately from modeled execution cost and characterizes these differences without claiming a new planning algorithm, a causal effect of planning depth, or generalization beyond the development grid.

### Related Work

Model-based inspection planning typically seeks full surface coverage with short or low-cost routes, using viewpoint selection and tour optimization (Bircher et al., 2016; Glorieux et al., 2020). Graph-based inspection planning also studies the computational trade-off between coverage and path quality (Fu et al., 2023), while informative path planning addresses reward maximization under resource constraints and demonstrates the limitations of greedy first choices (Singh et al., 2009, Sec. 4). Dead-end structure and the solvability of successors are established concepts in classical planning (Hoffmann, 2001; Seipp et al., 2016). Our narrower contribution is an application of these diagnostic ideas to recorded inspection-policy decisions: the exact reference labels the feasibility of the mission and of its first actions rather than acting as an additional competing policy. The resulting decomposition complements completion rates and transition-check counts; it is not a claim that dead-end detection itself is novel.

## 8. Odtworzenie połączenia rekordów (bez symulacji)

Poniższy kod jest samodzielnym przepisem na niezależny odbiór z przypiętego JSON R06 i oryginalnego ZIP R05. Nie generuje scen ani tras. W tym audycie sumy ZIP i etykiety per-akcyjne odczytano w Pythonie, a agregaty i połączenie z rekordami R06 wykonano w środowisku odczytu repozytorium; poniższego bloku jako całości jeszcze nie uruchomiono na lokalnym klonie.

```python
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile

raw = Path('rvi_r06_results.json').read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest() == (
    'cb03c57cdde885c9e0d53ad9c55819e5b4d41383')
d = json.loads(raw)
assert hashlib.sha256(Path('r05.zip').read_bytes()).hexdigest() == d['archive_sha256']
with ZipFile('r05.zip') as z:
    pop = z.read('decision-population.json')
    assert hashlib.sha256(pop).hexdigest() == d['population_sha256']
    checks = dict((line.split()[1].removeprefix('./'), line.split()[0])
                  for line in z.read('SHA256SUMS').decode().splitlines())
    assert set(checks) == set(z.namelist()) - {'SHA256SUMS'}
    assert all(hashlib.sha256(z.read(p)).hexdigest() == h for p, h in checks.items())
    cases = [c for r in json.loads(pop)['rows'] for c in r['cases']]
assert len(cases) == 192
idx = {c['scene']['scene_id']: c for c in cases}
assert len(idx) == len(cases)
assert len(d['rows']) == 1728
assert len({(r['scene_id'], r['method']) for r in d['rows']}) == 1728
assert set(idx) == {r['scene_id'] for r in d['rows']}
counts = defaultdict(Counter)
for r in d['rows']:
    c = idx[r['scene_id']]
    assert r['feasible'] == c['oracle']['full_feasible']
    assert r['ratio'] == c['budget_ratio']
    if not r['feasible']:
        assert not r['success']
        continue
    a0 = set(c['immediately_feasible_first_views'])
    afull = set(c['completion_feasible_first_views'])
    assert afull and afull <= a0
    assert r['order_sensitive'] == bool(a0 - afull)
    a = r['route'][0] if r['route'] else None
    if r['success']:
        assert a in afull
        label = 'completed'
    elif a is None:
        label = 'no_first_action'
    elif a not in a0:
        label = 'illegal_first_attempt'
    elif a not in afull:
        label = 'dead_end_first_action'
    else:
        label = 'failure_after_viable_first_action'
    counts[r['method']][label] += 1
assert len(counts) == 9
assert all(sum(c.values()) == 84 for c in counts.values())
for m, c in counts.items():
    print(m, dict(c))
```

## 9. Bibliografia i odbiór

1. Scott, W. R., Roth, G., & Rivest, J.-F. (2003). View planning for automated three-dimensional object reconstruction and inspection. *ACM Computing Surveys, 35*(1), 64–96. https://doi.org/10.1145/641865.641868
2. Bircher, A., Kamel, M., Alexis, K., Burri, M., Oettershagen, P., Omari, S., Mantel, T., & Siegwart, R. (2016). Three-dimensional coverage path planning via viewpoint resampling and tour optimization for aerial robots. *Autonomous Robots, 40*, 1059–1078. https://doi.org/10.1007/s10514-015-9517-1
3. Glorieux, E., Franciosa, P., & Ceglarek, D. (2020). Coverage path planning with targetted viewpoint sampling for robotic free-form surface inspection. *Robotics and Computer-Integrated Manufacturing, 61*, 101843. https://doi.org/10.1016/j.rcim.2019.101843
4. Singh, A., Krause, A., Guestrin, C., & Kaiser, W. J. (2009). Efficient informative sensing using multiple robots. *Journal of Artificial Intelligence Research, 34*, 707–755. https://doi.org/10.1613/JAIR.2674
5. Fu, M., Kuntz, A., Salzman, O., & Alterovitz, R. (2023). Asymptotically optimal inspection planning via efficient near-optimal search on sampled roadmaps. *The International Journal of Robotics Research*. https://doi.org/10.1177/02783649231171646
6. Hoffmann, J. (2001). Local search topology in planning benchmarks: An empirical analysis. In *Proceedings of the Seventeenth International Joint Conference on Artificial Intelligence* (pp. 453–457). https://ijcai.org/proceedings/2001/63
7. Seipp, J., Pommerening, F., Röger, G., & Helmert, M. (2016). Correlation complexity of classical planning domains. In *Proceedings of the Twenty-Fifth International Joint Conference on Artificial Intelligence* (pp. 3242–3249). https://ijcai.org/proceedings/2016/459

Wszystkie źródła tabeli i proponowanych akapitów mają identyfikowalne rekordy i dostępne podczas audytu teksty. Wyszukiwanie nie jest kompletne; nie dowodzi braku precedensu. Weryfikacja danych: zgodność punktów kontrolnych, sum ZIP i hashy scen: pozytywna. Reanaliza połączenia pierwszych akcji: wykonana, niezależny odbiór podanego bloku Python pozostaje do wykonania. Walidatory repozytorium i CI: NOT_RUN (brak lokalnego klonu; brak zmian w kodzie lub symulacjach).

**Następny krok:** zadanie 2, odbiór manuskryptu, z użyciem tabeli dekompozycji z §5.3 jako głównego wyniku diagnostycznego, aktualizacją tezy i dodaniem odpowiednich odniesień. Przed zmianą manuskryptu niezależnie odtworzyć połączenie R05/R06 i potwierdzić zakres wnioskowania. Nie uruchamiać nowych symulacji dla tego kroku.

**Dostarczenie:** docelowa ścieżka `manuscripts/MSC-RVI-P01/icaisc/AUDYT-NOWOSCI.md`. Raport utworzono jako lokalny plik do umieszczenia w tej ścieżce na wskazanej gałęzi. Nie istnieje dostępny lokalny klon repozytorium; zapis przez GitHub API oznaczałby bezpośrednią publikację commitu na zdalnej gałęzi i naruszałby zakaz push. Nie wykonano żadnych zdalnych modyfikacji, merge, publikacji, zgłoszeń, zakupów ani nowych symulacji. SHA analizy pozostaje `d2bcb607f24d764ede4dd2a30734be147e0de3fc`.
