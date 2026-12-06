# Odbiór pakietu MSC-RVI-P01 v1.3.1

**Data:** 2026-12-07 (Europe/Warsaw). **Werdykt dla decyzji autora: REVISE. Werdykt dla zgłoszenia: NO-GO.** Materiały przekazuje się wyłącznie autorowi do decyzji; nie stanowią gotowego zgłoszenia. Pełny odbiór naukowy i techniczny wersji 1.3.0 uzyskano na gałęzi artykułu. Wersja 1.3.1 koryguje opis metody, bez zmiany wyników. Autor następnie polecił przeniesienie aktualizacji na gałąź artykułu; odbiór zdalnej budowy opisano w sekcji 7. Otwarta pozostaje bramka anonimowości zewnętrznej i kontrolowanej dystrybucji oraz ostatecznej aprobaty autorstwa i deklaracji.

## 1. Rewizja i zakres

Repozytorium: `MatPomGit/msc-rvi`; gałąź: `manuscript/msc-rvi-p01-icaisc`. Odczytany head: [`18179fbc3e22270abb241a56a7ea47dfdd419207`](https://github.com/MatPomGit/msc-rvi/commit/18179fbc3e22270abb241a56a7ea47dfdd419207). Drzewo kompletne. AGENTS.md: blob `34fa9fcce6c500ac30c7f26bfacf4705ccfd884d`; nie znaleziono lokalnych AGENTS.md w ścieżce artykułu. Odczytano AUDYT-NOWOSCI.md (`d7f8607e7ab7838f0abe054b52170b3c6f7ec7d4`), ODBIOR-MANUSKRYPTU.md (`e42a5902f3eebf3bebc62b365c12464cd2dd53f0`), RECENZJA-NIEZALEZNA.md (`2847ffe7003083c054fc6f37830b851138891a3a`), recenzowane źródło 1.2.0 (`92edbdaa1cd65a53d5b3d64fd534627d67effd12`), źródło 1.3.0 (`65669034c01197225f728609d0daf5a6d1c04c65`), wcześniejszy ODBIOR-PAKIETU.md (`c254f2b2d8d6c5540da7fcc58907416bc6aeb64e`) i potwierdzenie CI (`d9e8288c49acc24c5b4b7bc340af0a20ac04311f`). Recenzja dotyczy rewizji `4eb3b1a2252f03a0d5834aa83291152928609619`; jej uwagi są podstawą udokumentowanej redakcji 1.3.0, a nie innym badaniem. Odczytano właściwe standardy językowe i reprodukowalności.

Zachowano wszystkie wcześniejsze wersje, archiwa R05/R06 i protokół 1.4.1. Podczas poprzedniego odbioru lokalnego nie wykonano zdalnych zapisów, push, merge, publikacji, zgłoszenia, kontaktu z organizatorami, płatności ani nowych symulacji. Aktualizacja zdalna na tej gałęzi została następnie autoryzowana przez autora. Zakaz scalania z main i zgłoszenia pozostaje w mocy. Próba git ls-remote zakończyła się błędem DNS; praca na lokalnym zestawie źródeł o sumach zgodnych z odczytem API. Nie ma lokalnego klonu ani lokalnego commitu 1.3.1. Lokalna aktualizacja zawiera wyłącznie pliki dopuszczalne do repozytorium; prywatne produkty są rozłączne i pozostają poza aktualizacją.

## 2. Rozliczenie uwag recenzji

| ID | Ważność | Status | Plik/sekcja i dowód odbioru |
|---|---|---|---|
| SCI-01 | MAJOR | naprawiono | Related Work: dokładne DP/ILP Mizutani et al. i odmienny model zamkniętego przejścia z powrotami. DOI 10.1007/978-3-032-09967-9_6 potwierdzony na stronie wydawcy. |
| SCI-02 | MAJOR | naprawiono | Abstract, Methods, Results, Limitations: 42/64 bazowych, 84/192 po konstrukcji budżetu; 0/64, 42/64, 42/64. Wykonalność opisana jako cecha projektu, nie częstość populacyjna. |
| SCI-03 | MAJOR | naprawiono | Methods 1.3.1: seed 20261125, kolejność losowań, rozkłady, geometria, rankingi i tolerancje. Dodatkowo skorygowano opis permutacji: generator z ac0e5bc9 wybiera indeksy j<n w kolejności po permutacji, a nie pierwszych n pozycji. Kontrola 32/32 par sześciu i ośmiu widoków z R05 potwierdza właściwą kolejność i ujawnia różnicę w 32/32 parach wobec poprzedniego opisu. |
| SCI-04 | MINOR | naprawiono | Methods: predykat 8 ULP i Af zdefiniowany przez istnienie legalnej pełnej kontynuacji. |
| SCI-05 | MINOR | naprawiono | Abstract, Methods, Conclusion: nielegalna próba i brak pierwszej akcji oddzielone; 20 i 14 nielegalnych prób, zero brakujących w zbiorze wykonalnym. |
| SCI-06 | MINOR | naprawiono | Nakład określa licznik sprawdzeń przejść, a nie czas CPU ani modelowany czas wykonania. |
| SCI-07 | MINOR | naprawiono | Related Work: Singh et al., ograniczenia pierwszego wyboru oraz odmienny cel informacyjny. |
| SCI-08 | MAJOR | pozostaje otwarta | Pełny weryfikator i CI PASS. Prywatny zestaw review-data_DO_DECYZJI.zip bez bezpośrednich identyfikatorów zawiera 192 przypadki, 1728 wierszy i sprawdzony skrypt reprodukcji tabel. Jest to jawnie pochodna, nie komplet oryginałów. Brakuje zaakceptowanego trwałego kanału przekazania anonimowym recenzentom oraz udostępnienia pełnej proweniencji bez ujawnienia autorstwa. |
| ED-01 | MINOR | naprawiono | Termin failed oracle-feasible case, bez sugestii gwarancji kontrfaktycznej. |
| ED-02 | MINOR | naprawiono | Ryc. 2: trzy wyrównane kolumny, liczby poza słupkami, skala 0-84; render s. 10 1.3.1 czytelny. |
| ED-03 | MINOR | naprawiono | Tabela 2: Q1-Q3 i jawna interpolacja liniowa; wartości odtworzone. |
| ED-04 | MINOR | naprawiono | PDF nie zawiera roboczej wersji w treści ani metadanych. Neutralna nazwa przekazywanego anonimowego pliku paper.pdf. |
| TECH-01 | BLOCKER | naprawiono technicznie | CI 47715194089 PASS i PDF 1.3.0 na head; wersja 1.3.1 czysto zbudowana lokalnie z dokładnych blobów wejściowych, 13 stron, kontrola treści i renderów PASS. Źródło 1.3.1 zapisano na gałęzi po autoryzacji autora. Odbiór PDF z CI: w sekcji 7. |
| TECH-02 | BLOCKER | naprawiono | CI 47715194089 PASS w pełnym trybie oryginalnych R05/R06. Nowa kontrola R05 w Pythonie: 98/98 członków, 192/192 hashy scen. Dane tabel i rycin 1.3.1 identyczne bajtowo w źródle z 1.3.0; lokalne odtworzenie projekcji PASS. |
| TECH-03 | BLOCKER | pozostaje otwarta | Publiczna historia identyfikuje tytuł, wyniki i źródło. Sam anonimowy PDF nie rozwiązuje tego ryzyka. Potrzebna udokumentowana decyzja autora o zgodności z regułami konferencji. |
| TECH-04 | MAJOR | pozostaje otwarta | Odrębny lokalny ZIP z LaTeX i afiliacją zweryfikowaną w oficjalnej wizytówce PRz, nazwisko zgodne z main.tex artykułu i CITATION.cff. Kompilacja źródeł z danymi PASS; brak ostatecznej zgody na listę autorów, rolę korespondencyjną, deklaracje oraz zewnętrzny kanał przekazania. Nie uzupełniano niepotwierdzonych oświadczeń. |

**Bilans:** 13 z 16 uwag rozwiązanych w zakresie obecnej wersji; 3 otwarte, w tym 2 częściowo rozwiązane. Nie zamknięto ryzyka anonimowości zewnętrznej przez samą anonimizację dokumentu.

## 3. Odtworzenie wyników i testy

[CI 47715194089](https://github.com/MatPomGit/msc-rvi/actions/runs/47715194089), źródło `07bc839a011f8b950e30c8d1fc4747964b184f6d`: pełny tryb R05/R06 i kompilacja PASS; Python 3.12.3, latexmk 4.83, LuaHBTeX 1.17.0. Wynik PDF zapisany w commicie 18179fb. Wersja 1.3.1 lokalnie: Python 3.13.5, latexmk 4.86, LuaHBTeX 1.18.0, dwa czyste katalogi, polecenie `latexmk -pdflua -interaction=nonstopmode -halt-on-error paper.tex`. Wcześniejszy plik 1.3.0 i użyta klasa oraz rycina 1 zgodne z blobami GitHub. Zmieniono tylko komentarz wersji i zdanie opisujące selekcję indeksów. Trzy tabele i dwa środowiska figure pozostają identyczne w TeX. Kontrola wizualna 13 stron obu wersji i szczegółowy render ryciny 2 PASS. Brak przepełnień oraz nierozwiązanych cytowań/odsyłaczy.

| Kontrola | Status |
|---|---|
| Oryginalny R05 ZIP, populacja i wszystkie hashe scen | PASS (lokalny Python) |
| Oryginalny surowy R06 i pełne połączenie R05/R06 | PASS (CI 47715194089, v1.3.0); lokalnie bez ponownego pełnego pliku R06 |
| Weryfikacja 192 przypadków, 1728 par, 84 wykonalnych przypadków i 8 rodzin | PASS |
| Dekompozycja pierwszej akcji w 756 rekordach wykonalnych | PASS |
| Tabele 1-3, ryciny, pary, pomijanie rodzin | PASS (CI oraz lokalny weryfikator pochodnej) |
| Reguła zagnieżdżenia kandydatów, 32/32 pary | PASS |
| Czysta kompilacja i odbiór wizualny obu wersji 1.3.1 | PASS |
| Bezpośrednie identyfikatory, odsyłacze i załączniki w PDF | PASS |
| Struktura, integralność i rozdzielenie ZIP-ów | PASS |
| scripts/validate.py, scripts/check_agent_docs.py, MkDocs strict, nowe CI 1.3.1 | NOT_RUN (brak lokalnego klonu, zakaz zapisu zdalnego; poprzedni CI ma PASS w zakresie artykułu) |

Wyniki: GPC 70/84, H3 56/84; legalne pułapki 4 i 24; porażki po wykonalnym pierwszym ruchu 10 i 4. Średni licznik przejść 24,57 oraz 452,11. Sparowane wyniki 50/20/6/8. Różnica przy pomijaniu rodziny 10,5 do 22,4 p.p. Zbiór rozwojowy, bez wnioskowania potwierdzającego, bez dodatkowych symulacji.

R06: commit `f2278a3d98b3788772fde7071f3ad6ccd873a060`, blob `cb03c57cdde885c9e0d53ad9c55819e5b4d41383`. R05: ZIP SHA-256 `3b3c9d4f5da790be44748d28eeee915561d6480996ae25027396618e15adb8c7`, populacja SHA-256 `e8cffba110dd20e81f90fd2df7d8f3eb037092663ae4f4ac604eafd790a723c3`. Pochodna: projekcja pierwszych akcji FNV-1a 72130450, projekcja nakładu/pokrycia aa184724. Wykryte niezgodności przeniesienia skorygowano względem odczytu API przed walidacją; finalne odciski zgodne. Pokrycie zaokrąglono do 10^-6 ułamka (maksymalny błąd średniej 0,00005 p.p.); wszystkie wartości tabel zgodne po zaokrągleniu. Zestaw pochodny nie zastępuje niezależnej kontroli surowych archiwów.

## 4. Lista plików i sumy

| Plik | SHA-256 |
|---|---|
| 1.3.0 TeX (head) | `4903378de6f5625042cc025fcb3a64eb8e98d3abc2d08085eaaeaac6a83fcc67` |
| 1.3.0 PDF (head, zapis CI) | `008e81a3c5658dbef693f544c58b3ec12173729b535276470e4f3f0e2ea7d090` |
| MSC-RVI-P01_draft_v1.3.1.tex, lokalnie | `6420b74b0e4e4b610fa77aa90d3aa7e7a45e5b9100366063b1b5774375fb3b0f` |
| MSC-RVI-P01_draft_v1.3.1.pdf, lokalna budowa | `ed0fac4aed512dc532248046e91bc285c1eb64cb4189ba34283b4d340468460b` |
| llncs.cls, wspólne wejście | `e9894c92191fcd195eef3120a36d2f75b52030eadcbdc3ce1463179746526e6a` |
| figures/planning-effort-v1.2.0.pdf, wspólne wejście | `a4427b4a6d627d64acb3fa1ef0e19eda266936b53dae1b132202c03708990e6e` |
| review-evidence/local-v1.3.1.txt | `a338f810a279bbf75224f912d1d0705c7baa5ef92ada0c294b1368e268298bea` |
| ZRODLA_DO_DECYZJI.zip, wyłącznie prywatnie | `550fbc829ac219f80b03f74cfc81d099179a18b2f64c2e7b3cc7f248d3e513a0` |
| review-data_DO_DECYZJI.zip, wyłącznie prywatnie | `a949dc7e87bf63f5698d7675f393dfc825f409442648d7e6ed62e97a726acbfc` |

Źródła identyfikujące i pochodna dla recenzenta nie wchodzą do aktualizacji repozytorium. ZIP źródeł zawiera dokładnie paper.tex, llncs.cls, LNCS-LICENSE.md i figures/planning-effort-v1.2.0.pdf. Nie zawiera danych, logów, raportów wewnętrznych ani PDF-u identyfikującego. Bibliografia jest osadzona w TeX. Podpisana zgoda wydawnicza jest wymagana po akceptacji, nie przygotowano jej z wyprzedzeniem. Każdy ZIP sprawdzono pod kątem integralności i listy plików; po rozpakowaniu zestawu pochodnego uruchomiono ponownie verify.py i uzyskano identyczny wynik.

## 5. Wymagania ICAISC i anonimowość

Weryfikacja 2026-12-07: oficjalna strona [ICAISC 2027](https://icaisc.eu/), sekcje Important dates oraz Author Instructions and Submission, świeży indeks z 7 grudnia wskazuje **22 grudnia 2026** jako termin. Starsza kopia tej samej strony wskazywała 15 listopada 2026; preferowano nowszy odczyt, termin należy jeszcze potwierdzić w oficjalnym systemie przed wysyłką. Powiadomienia od 28 lutego 2027; camera-ready 25 marca 2027; konferencja 20-24 czerwca 2027. Pełny angielski artykuł preferencyjnie około 12 stron, Springer LNAI/LNCS, podwójnie anonimowa recenzja, anonimowy PDF i nieanonimowe źródła w pierwszym zgłoszeniu. [Oficjalne informacje Springer](https://link.springer.com/series/558/information-for-authors-and-editors). Wersja 13-stronicowa odpowiada przybliżonej preferencji; nie stwierdzono sztywnego limitu 12 stron. Nie uruchomiono formularza zgłoszenia.

Dane osobowe do prywatnego źródła: nazwisko potwierdzone w `manuscripts/MSC-RVI-P01/main.tex` (blob fe795f9e686befc8e0c44e4d9e0e9451fa9266fd) i CITATION.cff (blob 9a1df8a2d8a9ada8261d3e8f1b9ad58af07eda78); afiliacja i adres poczty z oficjalnego katalogu pracowników PRz i anglojęzycznej strony jednostki. Nie wprowadzano niepotwierdzonych ORCID, grantów, konfliktów interesów ani deklaracji zgody współautorów. Sam fakt wskazania autora w szablonie nie rozstrzyga ostatecznej listy autorów i roli korespondencyjnej. Zestaw prywatny jest do decyzji autora, nie do wysyłki.

Anonimowy PDF: author=Anonymous, subject=Robotic visual inspection, creator=LaTeX with hyperref, producer=LuaTeX-1.18.0; 13 stron, dziewięć unikatowych bibliograficznych adresów URI (DOI, IJCAI, arXiv), zero osadzonych załączników. Brak nazwiska, afiliacji, poczty, identyfikatorów repozytorium i wersji w tekście oraz metadanych. Zestaw pochodny bez bezpośrednich identyfikatorów, jednak wartości i tytuł umożliwiają zestawienie z publiczną historią. Zasady konferencji wymagają prac oryginalnych, wcześniej niepublikowanych i anonimowości; nie znaleziono jednoznacznego rozstrzygnięcia dotyczącego wcześniejszej publicznej gałęzi. Nie zakłada się, że jej usunięcie usunie historię lub kopie.

## 6. Jedna decyzja autora

**Zatwierdzenie warunkowego przejścia do zgłoszenia:** czy akceptujesz finalną listę autorów, afiliację i rolę korespondencyjną w prywatnym źródle, potwierdzasz wymagane deklaracje oraz dopuszczalność wcześniejszej publicznej wersji i kontrolowany kanał udostępnienia materiałów? Rekomendacja: nie wysyłać do czasu udokumentowania tych warunków; nie zwiększać publicznej ekspozycji. Nie potrzeba nowych eksperymentów. Po decyzji autora i zamknięciu tych bramek wykonać końcowy odbiór zgłoszenia. Obecne NO-GO dotyczy gotowości do zgłoszenia, a nie poprawności wyników.

## 7. Aktualizacja na gałęzi artykułu

Źródło 1.3.1 jest identyczne bajtowo z lokalnym plikiem (blob `5cdf857a85ce7bcb84356d28dd7e4770cfeb7738`). Zachowano lokalny dowód `review-evidence/local-v1.3.1.txt` bez zmian (blob `dcffdf6e6ee3b5d3a757167c9ba558ced0c2a780`). Uruchomiono ponowną pełną reprodukcję i czystą budowę PDF na gałęzi. Binarna wersja z CI może różnić się od lokalnej wskutek wersji silnika i metadanych. Prywatne pakiety oraz decyzja autora pozostają poza repozytorium. Walidatory całego repozytorium: NOT_RUN. Werdykt dla zgłoszenia: NO-GO (SCI-08, TECH-03, TECH-04).

Status CI v1.3.1: PASS. Pełny tryb R05/R06, 32 pary scen, tabele, ryciny i czysta budowa PDF. Rewizja źródłowa: 1342e2030fcbc50a76770d51e41f2e2f7c7e9bb7. Przebieg: https://github.com/MatPomGit/msc-rvi/actions/runs/47718242370. Wersje narzędzi i wyniki: review-evidence/ci-v1.3.1.txt.

- SHA-256 PDF z CI: f07759718500d5d40d3603d554264288a2286eeff675f36bfebffa381128362e
- SHA-256 zapisu CI: d9c0d3c319e35b1d8a10455afe4046702facab767ec4afb84bc7cb3982e4d844

Bez dodatkowych symulacji. Kontrola wizualna dotyczy lokalnej budowy z identycznego źródła; odrębna kontrola renderu binarnego PDF z CI nie została wykonana.
