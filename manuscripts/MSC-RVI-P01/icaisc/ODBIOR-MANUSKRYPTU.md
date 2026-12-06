# Odbiór manuskryptu MSC-RVI-P01

**Wersja:** 1.2.0 | **Data:** 2026-12-06 | **Zadanie 2:** REVISE (bramka techniczna reprodukcji lokalnej)

## 1. Wynik i zakres

Przygotowano pełny angielski, anonimowy manuskrypt LNCS, 12 stron, 7 pozycji bibliograficznych, 3 tabele i 2 wektorowe wykresy. Tytuł: *Exact-Oracle Diagnosis of First-Action Failures in Budget-Constrained Robotic Visual Inspection*. Wersję 1.1.0 pozostawiono niezmienioną. Tezę zawężono zgodnie z REVISE w `AUDYT-NOWOSCI.md` do eksploracyjnej dekompozycji wyników istniejącego benchmarku, bez deklaracji pierwszeństwa lub nowości algorytmu. Nie wykonywano symulacji, prób sprzętowych ani kontrfaktycznych przebiegów polityk. Raport nie jest zgodą na zgłoszenie artykułu.

## 2. Proweniencja wejść

| Wejście | Identyfikator |
|---|---|
| Rewizja gałęzi `manuscript/msc-rvi-p01-icaisc` | `d2bcb607f24d764ede4dd2a30734be147e0de3fc` |
| Szkic 1.1.0, Git blob | `65b81ee82b340ed05c45690f7988173620684728` |
| README-ROBOCZY.md, Git blob | `288ca3c087acb485573647d493c1a66aee8c5d1c` |
| AGENTS.md, Git blob | `34fa9fcce6c500ac30c7f26bfacf4705ccfd884d` |
| Protokół 1.4.1, Git blob | `20e26c19f959bc0c4825f8a8339db50a695be509` |
| Raport r06-report.json v1.0.0, Git blob | `5014e8f3b4c44fd17df76ebf0fb92ae301bb5fb4` |
| Skrypt test_rvi_r06_v1.0.0.py, Git blob | `90c2fe5c8034e60346909a691ca417e79f45a7ab` |
| Przypięty commit archiwum R06 | `f2278a3d98b3788772fde7071f3ad6ccd873a060` |
| JSON R06, Git blob, przeliczony niezależnie | `cb03c57cdde885c9e0d53ad9c55819e5b4d41383` |
| Źródłowy checkout R05 w R06 | `ac0e5bc95bbfcfa2a4743fa8b15a556a004689f4` |
| Artefakt GitHub Actions R05 | 14941045859, run 45434788504 |
| SHA-256 ZIP R05 | `3b3c9d4f5da790be44748d28eeee915561d6480996ae25027396618e15adb8c7` |
| SHA-256 decision-population.json | `e8cffba110dd20e81f90fd2df7d8f3eb037092663ae4f4ac604eafd790a723c3` |
| Klasa LNCS 2.26, lokalny Git blob zgodny z repozytorium | `9252d1ef634d64fd5e2417bc5b34942251158fee` |

Źródła: [rewizja gałęzi](https://github.com/MatPomGit/msc-rvi/commit/d2bcb607f24d764ede4dd2a30734be147e0de3fc), [archiwum R06](https://github.com/MatPomGit/msc-rvi/blob/f2278a3d98b3788772fde7071f3ad6ccd873a060/research/evidence/p01/rvi-r03-r06/rvi_r06_results.json), [kod i proweniencja](https://github.com/MatPomGit/msc-rvi/tree/f2278a3d98b3788772fde7071f3ad6ccd873a060/research/evidence/p01/rvi-r03-r06), [run R05](https://github.com/MatPomGit/msc-rvi/actions/runs/45434788504). Zastosowano ustalenia `AUDYT-NOWOSCI.md` v1.0.0. W badanym drzewie nie stwierdzono lokalnego AGENTS.md. Protokół pozostaje prospektywny i niezamrożony; nie został zmieniony.

## 3. Mapa twierdzeń do dowodów

| Twierdzenie | Dowód | Ograniczenie |
|---|---|---|
| 192 przypadki, 84 wykonalne, 108 niewykonalnych, 8 rodzin, 1728 wierszy | R06 `rows`; R05 `decision-population.json`; §4.1, tabela 1 | Zbiór rozwojowy, zależne powtórzenia |
| 70/84 vs 56/84; średnie 24,57 vs 452,11 | Agregacja `success`, `expanded_transitions` po `feasible`; §4.2, tabela 2, ryc. 1 | Licznik operacji, nie czas |
| W parach 50/20/6/8; różnice po pominięciu rodziny 10,5 do 22,4 p.p. | Sparowane identyfikatory R06, `leave_one_family_out`; §4.2 | Bez wnioskowania populacyjnego |
| 63/21 przypadków z ekspozycją i bez | R05 zbiory A0/Af, R06 `order_sensitive`; §4.3 | Ekspozycja nie jest wyborem |
| Legalna pułapka: 4 vs 24; porażki po wykonalnym pierwszym ruchu: 10 vs 4 | Połączenie R05 `scene.scene_id`, `immediately_feasible_first_views`, `completion_feasible_first_views` z R06 `scene_id`, `route[0]`, `success`; tabela 1, ryc. 2 | Brak kontrfaktycznej oceny innego pierwszego ruchu |
| 62 ukończenia dla trzech polityk, ale 0 vs 4 vs 4 pułapki | R06, powyższe połączenie; tabela 1, §4.3 | Przykład dodatkowej informacji ponad ranking, nie dowód nowości metody |
| Wszystkie 28 pułapek GPC/H3 przy 1,05, odwrócenie kierunku zależności dla H3 przy 1,40 | Sparowanie według budżetu i ekspozycji; tabela 3 | Częściowe współwystępowanie budżetu i ekspozycji |
| Ten sam pierwszy indeks 4 przy dwóch budżetach, inna wykonalność | `decision_dev_001_n6_f55_o0_r105` i `_r140`, R05 A0/Af, R06 trasy [4,5,1] i [4,5,1,3] | Ilustracja z archiwum, nie dodatkowy eksperyment |
| Istnieją precedensy analizy stanów bez kontynuacji | Hoffmann (2001), Seipp et al. (2016); audyt nowości | Brak deklaracji pierwszeństwa |

## 4. Walidacja i rozbieżności

| Kontrola | Status | Wynik |
|---|---|---|
| Odczyt pełnego JSON R06 i niezależne przeliczenie Git blob SHA-1 | PASS | 974504 bajty; zgodność z przypiętym blobem |
| Weryfikacja agregatów z pełnych 1728 wierszy względem raportu referencyjnego | PASS | 598 porównanych pól (statystyki, grupy, pary, leave-one-family-out); 0 rozbieżności przy tolerancji 1e-10 dla liczb zmiennoprzecinkowych; 0 błędów spójności etykiet i wyniku |
| Kontrola R05 w Pythonie 3.13.5 | PASS | Sumy ZIP i populacji, 98/98 członków, 192/192 hashy scen |
| Odbiór połączenia R05/R06 w Pythonie | PASS, tryb projekcji | 756/756 wykonalnych rekordów polityk, wszystkie 9 metod, zgodność wszystkich kategorii z audytem. Projekcję sprawdzono względem pełnego R06: 4284 bajty, FNV-1a `72130450`, ważona suma `26c811d7`. W trakcie ręcznego przeniesienia wykryto jedną różnicę flagi greedy_coverage, poprawiono po bezpośrednim odczycie rekordu; końcowe oba kontrolne odciski są zgodne. Dane referencyjne bez zmian. |
| Oryginalny `test_rvi_r06_v1.0.0.py` w lokalnym klonie | NOT_RUN | Brak lokalnego klonu i brak możliwości przeniesienia pełnego niezmiennego JSON R06 do kontenera. Zastosowano niezależne przeliczenie agregatów i SHA-1 w środowisku odczytu GitHub (JavaScript), oraz Python do klasyfikacji projekcji i kontroli oryginalnego R05. Nie jest to wykonanie wymaganego oryginalnego skryptu. |
| `audit_first_actions_v1.2.0.py --archive` | NOT_RUN | Pełny tryb przewidziany w skrypcie; wymaga lokalnego dokładnego JSON R06. Tryb `--projection` uruchomiono i zakończył PASS. |
| Budowa LNCS | PASS | latexmk 4.86, LuaHBTeX 1.18.0, llncs.cls 2.26, 12 stron. Pierwszą próbę przerwał brak `\\varnothing`; zastąpiono przez `\\emptyset` i ponowiono. Ostatecznie brak przepełnień i nierozwiązanych cytowań/odsyłaczy. Pozostały nieszkodliwe ostrzeżenia: amsmath `\\vec`, jedna underfull vbox i jedna underfull hbox. |
| Kontrola wizualna | PASS | Obejrzano przegląd renderów wszystkich 12 stron i szczegółowy render ryciny 2/tabeli 3. Dwa wykresy wektorowe, czytelne w skali szarości, jednostki i mianowniki jawne. |
| Anonimowość PDF | PASS w zakresie bezpośrednich identyfikatorów | Metadane author=Anonymous, brak nazwiska/afiliacji/repozytorium i adresów e-mail w wydobytym tekście; linki zewnętrzne wyłącznie do 7 pozycji literatury (9 adnotacji URI przez łamanie wierszy); brak załączników. Publiczna gałąź i istniejący szkic mogą umożliwić identyfikację przez wyszukiwanie treści, czego kontrola PDF nie rozwiązuje. |
| Walidatory repozytorium / CI | NOT_RUN | Brak lokalnego klonu, brak push i zmian zdalnych. |

Żadnej rozbieżności końcowych agregatów nie stwierdzono. Dodatkowe ustalenie ponad szkic 1.1.0 to klasyfikacja faktycznie wybranych pierwszych akcji i analiza jej zależności od budżetu. Nie zmieniano R06, R05, protokołu, main ani szkicu 1.1.0.

## 5. Polecenia odtworzenia na Fedorze

Po skopiowaniu plików z paczki do istniejącego katalogu `manuscripts/MSC-RVI-P01/icaisc/` w lokalnym klonie. Nie nadpisywać wyników referencyjnych. ZIP R05 to oryginalny artefakt 14941045859, dostępny w GitHub Actions, a nie wygenerowany pakiet recenzencki.

```bash
cd "$HOME/repo/msc-rvi"
git switch manuscript/msc-rvi-p01-icaisc
p=manuscripts/MSC-RVI-P01/icaisc
work=$(mktemp -d)
git show f2278a3d98b3788772fde7071f3ad6ccd873a060:research/evidence/p01/rvi-r03-r06/rvi_r06_results.json > "$work/rvi_r06_results.json"
python3 "$p/test_rvi_r06_v1.0.0.py" --archive "$work/rvi_r06_results.json" --out "$work/r06-report.json"
python3 - "$p/r06-report.json" "$work/r06-report.json" <<'PY'
import json, sys
from pathlib import Path
assert json.loads(Path(sys.argv[1]).read_text()) == json.loads(Path(sys.argv[2]).read_text())
print('PASS: identical report content')
PY
# Zmienna wskazuje oryginalny artefakt R05, pobrany przez użytkownika:
r05=/path/to/r05.zip
python3 "$p/audit_first_actions_v1.2.0.py" --population "$r05" --archive "$work/rvi_r06_results.json" --out "$work/first-action-diagnosis.json"
(cd "$p" && latexmk -pdflua -interaction=nonstopmode -halt-on-error -outdir="$work" MSC-RVI-P01_draft_v1.2.0.tex)
```

W tym przebiegu wykonano także `python audit_first_actions_v1.2.0.py --population /mnt/data/r05.zip --projection first-action-projection-v1.2.0.txt --out first-action-diagnosis-v1.2.0.json`. Dla wykresów użyto Python 3.13.5 i Matplotlib 3.10.8. Oba wektorowe PDF-y wykresów włączono do pliku głównego przez `includegraphics`. Do odbioru nie trzeba ponownie generować wykresów.

## 6. ICAISC 2027 i Springer

Zweryfikowano 6 grudnia 2026 r. na [oficjalnej stronie konferencji](https://icaisc.eu/#), sekcje Important dates i Author Instructions and Submission: termin 22 grudnia 2026, pełny artykuł preferencyjnie około 12 stron, LNAI (format Springer LNCS), recenzja double-blind, anonimowy PDF oraz nieanonimowe źródła. Konferencja: 20 do 24 czerwca 2027 r. Źródło wytycznych: [Springer, Information for authors and editors](https://link.springer.com/series/558/information-for-authors-and-editors), Instructions for Authors, §3, §4.1, §4.2, §4.5, §4.9. Obecny manuskrypt spełnia preferowaną objętość, ma edytowalne tabele i równania, numerowane odsyłacze oraz wektorowe wykresy. Bibliografia jest osadzona w TeX, a nie w osobnym pliku BibTeX; przy przygotowaniu pakietu zgłoszeniowego należy uzgodnić wymaganie bib/bbl i uzupełnić źródła. Osobne opisy alternatywne rycin można przygotować na etapie pakietu finalnego. Dane autorów, afiliacje, ORCID, deklaracje i nieanonimowe źródła nie zostały potwierdzone ani utworzone; nie są wymagane do wewnętrznej recenzji anonimowego PDF-u, lecz stanowią bramkę zgłoszenia.

## 7. Produkty i następny krok

Katalog docelowy: `manuscripts/MSC-RVI-P01/icaisc/`. Pliki nowe: `MSC-RVI-P01_draft_v1.2.0.tex`, odpowiadający PDF, `figures/planning-effort-v1.2.0.pdf`, `figures/first-action-diagnosis-v1.2.0.pdf`, `audit_first_actions_v1.2.0.py`, `first-action-projection-v1.2.0.txt`, `first-action-diagnosis-v1.2.0.json`, niniejszy raport. Paczka do lokalnej pracy zawiera również raport audytu zadania 1 i klasę LNCS z licencją; te ostatnie są pomocnicze. Nie jest to pakiet zgłoszeniowy: nie przekazywać raportów z proweniencją recenzentom anonimowym ani nie publikować na publicznej stronie. Wersja 1.1.0 na gałęzi pozostaje nietknięta. Pakiet dostarczono jako pliki lokalne z docelową strukturą; zdalny zapis przez API byłby równoważny publikacji zmian na gałęzi, dlatego nie wykonano go zgodnie z zakazem push. Nie wykonano merge, zgłoszeń, kontaktów z organizatorami ani wydatków.

**Decyzja REVISE:** artykuł jest kompletny i nadaje się do merytorycznej oceny roboczej; formalna bramka przejścia do niezależnego odbioru pozostaje otwarta, ponieważ wymagany oryginalny skrypt reprodukcji nie został tutaj wykonany. Po lokalnym PASS poleceń z §5 przejść do `PROMPT-03-NIEZALEZNA-RECENZJA.md`. Nie potrzeba nowych symulacji. Werdykt nowości naukowej pozostaje REVISE; nie utożsamiać go ze statusem technicznym kompilacji.

## 8. Przeniesienie materiałów na gałąź artykułu

Po odrębnym poleceniu autora zapisano materiały bezpośrednio na gałęzi `manuscript/msc-rvi-p01-icaisc`. Istniejący `AUDYT-NOWOSCI.md` jest identyczny z raportem zadania 1 (blob `d7f8607e7ab7838f0abe054b52170b3c6f7ec7d4`). Plik LaTeX, skrypt audytu, projekcja i wynik diagnozy przeniesiono z zachowaniem identycznych identyfikatorów Git. Dwa wektorowe wykresy odtworzono w uproszczonej typografii na podstawie tych samych statystyk; kod ich odtworzenia znajduje się w `plot_v1.2.0.py`. Oba rendery skontrolowano wizualnie. Ponowna kompilacja w LuaLaTeX z tymi wykresami dała 12 stron, autora Anonymous i brak ostrzeżeń o przepełnieniu lub nierozwiązanych odsyłaczach. Gotowy główny PDF oraz ZIP nie zostały przeniesione jako obiekty binarne: dostępny kanał zapisu nie odczytuje bezpośrednio plików z lokalnego kontenera. Zatem przyjęcie binarnego pakietu na gałęzi pozostaje BLOCKED. Źródła i obydwa wykresy umożliwiają budowę poleceniem `latexmk -pdflua -interaction=nonstopmode -halt-on-error MSC-RVI-P01_draft_v1.2.0.tex` w katalogu artykułu. Nie zmieniono wersji 1.1.0, danych pierwotnych, protokołu, workflow CI ani gałęzi main. Wcześniejsze informacje o braku zmian zdalnych w §7 opisują wyłącznie stan w trakcie zadania 2, przed niniejszym poleceniem. Status odbioru pozostaje REVISE, a pełna lokalna reprodukcja NOT_RUN.
