# Odbiór pakietu MSC-RVI-P01 v1.3.0

**Werdykt: NO-GO dla zgłoszenia, REVISE dla odbioru technicznego.** Zakończono korektę merytoryczną i redakcyjną, zachowując istniejące dowody. Brak zgody na zgłoszenie.

## Rewizja i zakres

- Recenzowana rewizja: `4eb3b1a2252f03a0d5834aa83291152928609619`; recenzja zarchiwizowana w `c8f062658e7588ff681f74d6109d831331f0b7a8`.
- Źródło v1.3.0: commit `a3e1284868c4b09524026cb66463ed6434bd0e3f`, blob `65669034c01197225f728609d0daf5a6d1c04c65`. Weryfikator i utrwalona projekcja A0/Af: commit `b3b61e85d2ce7d0a6683525ba66e3f007da47baa`.
- Zachowano v1.1.0, v1.2.0, protokół 1.4.1 oraz oryginalne R05/R06. Nie wykonano nowych symulacji, prób sprzętowych ani kontrfaktycznych przebiegów polityk.
- Edycja źródła odbyła się na wskazanej gałęzi na podstawie aktualnego polecenia autora; main bez zmian.

## Rozliczenie 16 uwag

| ID | Ważność | Status | Realizacja i dowód |
|---|---|---|---|
| SCI-01 | MAJOR | naprawiono | Related Work: dokładne DP/ILP Mizutani et al., zamknięte trasy i powroty w przeciwieństwie do otwartych sekwencji R06. Zweryfikowany pełny tekst arXiv v2, sekcje 2-3, oraz wydana wersja 2025, DOI 10.1007/978-3-032-09967-9_6. |
| SCI-02 | MAJOR | naprawiono | Abstract, Introduction, Results i Limitations: 42/64 bazowych, 84/192 po konstrukcji budżetu; 0/64, 42/64 i 42/64. Charakterystyka zaprojektowanego zbioru. |
| SCI-03 | MAJOR | naprawiono | Methods: seed 20261125, kolejność losowań, rozkłady, geometria, permutacja kandydatów, widoczność, tolerancje i kompletne rankingi historyczne. Sprawdzono z kodem `src/rvi/decision_population.py` na ac0e5bc9 oraz historycznymi audytami R05/R06. |
| SCI-04 | MINOR | naprawiono | Jawny predykat 8 ULP dla prefiksów i definicja Af przez istnienie legalnej pełnej kontynuacji. Znika powtórne ścisłe ograniczenie. |
| SCI-05 | MINOR | naprawiono | Abstract, Methods, Conclusion: nielegalna próba i brak pierwszej akcji są odrębnymi kategoriami. Tabela 1 zachowuje 20 i 14 nielegalnych prób; brak pierwszych prób = 0. |
| SCI-06 | MINOR | naprawiono | Deklaracja nakładu dotyczy liczników sprawdzeń, z odrębnym pojęciem modelowanego limitu czasu, bez obietnicy tabeli czasu wykonania. |
| SCI-07 | MINOR | naprawiono | Related Work: Singh et al. (2009), §4 i ryc. 3, nieoptymalne pierwsze wybory, różnica celu informacyjnego i binarnego pokrycia. |
| SCI-08 | MAJOR | otwarta, częściowo wykonana | Utrwalono 192 etykiety A0/Af (SHA-256 niżej), dodano pełny weryfikator i generator lokalnego pakietu wewnętrznego. Anonimowy kanał przekazania oraz jego odbiór pozostają otwarte. |
| ED-01 | MINOR | naprawiono | Usunięto termin avoidable failure; użyto failed oracle-feasible case. |
| ED-02 | MINOR | naprawiono | Rycina 2: trzy wyrównane kolumny słupków, liczby poza słupkami, jedna skala 0-84 i czytelna skala szarości. Obejrzano render strony 10. |
| ED-03 | MINOR | naprawiono | Tabela 2: Q1-Q3; jawna interpolacja liniowa, zachowane wartości. |
| ED-04 | MINOR | naprawiono | Usunięto oznaczenia roboczej wersji i afiliacji z treści i metadanych. Wersja pozostaje w nazwie źródła i rejestrze wewnętrznym. PDF: author=Anonymous, subject=Robotic visual inspection. |
| TECH-01 | BLOCKER | otwarta, częściowo wykonana | Czysta kompilacja dokładnych blobów źródła, klasy i ryciny 1 w odizolowanym katalogu: PASS. PDF 13 stron, kontrola wizualna i log PASS. CI 47714812864: pełna kompilacja i kontrola identyfikatorów PASS. Zapis PDF zatrzymała wyłącznie kontrola końcowych spacji w generowanym raporcie pdfinfo; poprawiono generator raportu. Odbiór pliku PDF na gałęzi pozostaje do potwierdzenia. |
| TECH-02 | BLOCKER | naprawiono | CI 47714812864, krok Verify raw archives and build PDF: PASS w Pythonie 3.12.3 dla obu oryginalnych archiwów, wszystkich agregatów referencyjnych, 192 etykiet, tabel 1-3, ryciny 2 i 8 kluczy bibliograficznych. |
| TECH-03 | BLOCKER | otwarta | Publiczna historia zawiera tytuł i treść. Usunięcie roboczych identyfikatorów z PDF nie zapewnia anonimowości zewnętrznej. Potrzebna udokumentowana decyzja autora o zgodności i akceptowalnym ryzyku przed zgłoszeniem. |
| TECH-04 | MAJOR | otwarta | Nie ustalono potwierdzonego zestawu autorów, afiliacji, deklaracji i prywatnego kanału przekazania. Nie publikowano identyfikujących źródeł. |

Bilans: 12 naprawionych uwag, 4 pozostają otwarte, w tym 2 częściowo wykonane. W szczególności nie zamykamy bramek zgłoszeniowych przez samą redakcję.

## Odbiór wyników

Wszystkie liczby z niezależnej recenzji zachowano: 192 przypadki, 84 wykonalne, 8 rodzin, 1728 rekordów, 756 wykonalnych prób polityk, 63 przypadki eksponowane i 21 bez ekspozycji. GPC 70/84, H3 56/84; legalne pułapki odpowiednio 4 i 24, porażki po wykonalnym pierwszym ruchu 10 i 4. Średnie sprawdzeń 24,57 i 452,11. Nie wprowadzano nowych obserwacji ani wnioskowania potwierdzającego.

Przy ponownym odczycie pełnego R06 i zamrożonych etykiet A0/Af zgodność flag wykonalności i ekspozycji, relacji podzbiorów, wszystkich dziewięciu rozkładów oraz sukcesów z Af: PASS. Etykiety wyekstrahowano z oryginalnego ZIP R05 w lokalnym Pythonie. To pochodna istniejących danych, nie nowy zbiór ani zamiennik pełnego testu.

## Budowa i pliki

Lokalne pliki wejściowe w czystym katalogu porównano przez `git hash-object` z blobami GitHub; zgodne źródło v1.3.0, llncs.cls oraz wektorowa rycina 1. Komenda: `latexmk -pdflua -interaction=nonstopmode -halt-on-error MSC-RVI-P01_draft_v1.3.0.tex`. Wynik PASS, LuaTeX 1.18.0, 13 stron, brak przepełnień i nierozwiązanych cytowań/odsyłaczy. Nieszkodliwe ostrzeżenia: amsmath dotyczące vec i pojedyncze underfull hbox bibliografii. Obejrzano montaż wszystkich 13 stron oraz szczegółowo stronę 10 (rycina 2 i tabela 3). PDF nie zawiera bezpośrednich identyfikatorów autora ani osadzonych załączników. Objętość 13 stron jest bliska preferowanym około 12 stronom.

| Plik | SHA-256 lub Git blob |
|---|---|
| MSC-RVI-P01_draft_v1.3.0.tex | SHA-256 `4903378de6f5625042cc025fcb3a64eb8e98d3abc2d08085eaaeaac6a83fcc67` |
| MSC-RVI-P01_draft_v1.3.0.pdf, lokalna zweryfikowana budowa | SHA-256 `e67f425bf7ce748195ee6dab31f2b11599944abe4e0875f251900d0c17c8ab76` |
| llncs.cls | SHA-256 `e9894c92191fcd195eef3120a36d2f75b52030eadcbdc3ce1463179746526e6a` |
| figures/planning-effort-v1.2.0.pdf | SHA-256 `a4427b4a6d627d64acb3fa1ef0e19eda266936b53dae1b132202c03708990e6e` |
| oracle-first-action-labels-v1.3.0.tsv | SHA-256 `5f92006f883777f8f50b6920bbe4aee1126cf0d508c20866d83d7cb5b9d27e0c` |
| verify_v1.3.0.py | Git blob `10ae474e7d1de297934fc13c4f144391ad0c8502` |

Oryginalny R06: commit f2278a3d98b3788772fde7071f3ad6ccd873a060, blob cb03c57cdde885c9e0d53ad9c55819e5b4d41383. R05: ZIP SHA-256 3b3c9d4f5da790be44748d28eeee915561d6480996ae25027396618e15adb8c7; populacja e8cffba110dd20e81f90fd2df7d8f3eb037092663ae4f4ac604eafd790a723c3. Wewnętrzny pakiet pełnych danych może być zbudowany przez `verify_v1.3.0.py --pack`, zgodnie z REPRODUKCJA-v1.3.0.md. Pełna weryfikacja surowych danych: PASS (CI 47714812864, Python 3.12.3). Zapis binarny PDF wymaga ponownego przebiegu po korekcie raportu. Walidatory całego repozytorium: NOT_RUN.

## Wymagania konferencji i decyzja

Sprawdzono oficjalną stronę https://icaisc.eu/ oraz https://www.springer.com/gp/computer-science/lncs/forthcoming-proceedings. Termin 22 grudnia 2026, preferencyjnie około 12 stron, Springer LNAI/LNCS, podwójnie anonimowa recenzja, anonimowy PDF oraz nieanonimowe źródła. Nie stwierdzono jednoznacznego rozstrzygnięcia dopuszczalności wcześniejszego publicznego szkicu. Sam PDF bez jawnych identyfikatorów nie rozwiązuje tego problemu.

Rekomendacja dla autora: utrzymać wąską eksploracyjną tezę, zachować potwierdzoną pełną reprodukcję na niezmienionych danych i przygotować osobny prywatny pakiet nieanonimowy dopiero po potwierdzeniu autorstwa i zasad dystrybucji. Nie wysyłać zgłoszenia przy otwartych bramkach. Werdykt NO-GO dotyczy obecnego stanu odbioru, a nie poprawności wyników ilościowych.
