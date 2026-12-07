# Niezależna recenzja MSC-RVI-P01

**Wersja raportu:** 1.0.0 | **Data:** 2026-12-06 | **Szkic:** 1.2.0

**Gotowość naukowa: REVISE. Gotowość techniczna: REVISE / HOLD dla zgłoszenia.**

Recenzja dotyczy pracy *Exact-Oracle Diagnosis of First-Action Failures in Budget-Constrained Robotic Visual Inspection* jako retrospektywnego studium symulacyjnego. Ocena jest wykonywana w roli recenzenta, bez redakcji szkicu, bez nowych symulacji i bez korzystania z wyników poprzedniego audytu jako substytutu danych. Nie uruchomiono odrębnej instancji recenzenta ani nowej sesji; niezależność dotyczy procedury odczytu i przeliczenia danych, a nie niezależności osoby lub modelu. Żaden wynik niniejszego raportu nie stanowi zgody na zgłoszenie.

## 1. Rewizja, wejścia i granice odbioru

Repozytorium: `MatPomGit/msc-rvi`, gałąź `manuscript/msc-rvi-p01-icaisc`, odczytany head [4eb3b1a2252f03a0d5834aa83291152928609619](https://github.com/MatPomGit/msc-rvi/commit/4eb3b1a2252f03a0d5834aa83291152928609619). Zdalne repozytorium ma widoczność `public`. Odczytano AGENTS.md (blob 34fa9fcce6c500ac30c7f26bfacf4705ccfd884d); próby odczytu AGENTS.md w trzech nadrzędnych katalogach manuskryptu zwróciły 404. Zapoznano się ze standardem językowym i zasadami reprodukowalności, a także z odpowiednimi fragmentami dokumentacji literaturowej. Nie wykonano kontroli całego rekurencyjnego drzewa.

| Źródło | Stan niezależnego odbioru |
|---|---|
| `MSC-RVI-P01_draft_v1.2.0.tex` | Odczyt z head, blob `92edbdaa1cd65a53d5b3d64fd534627d67effd12`; treść kluczowych sekcji i tabele zgodne z załączonym PDF. |
| `MSC-RVI-P01_draft_v1.2.0.pdf` | Odczyt ścieżki na head zwrócił 404. Załączony PDF v1.2.0: 12 stron, SHA-256 `ae6042b475586b70cdcf35d4bf7705d608bd7f1971a97501bb31c7ac2ee49c3c`. Nie ustalono tożsamości binarnej z wynikiem budowy na head. |
| `AUDYT-NOWOSCI.md` | Odczyt; blob `d7f8607e7ab7838f0abe054b52170b3c6f7ec7d4`. |
| `ODBIOR-MANUSKRYPTU.md` | Odczyt; blob `e42a5902f3eebf3bebc62b365c12464cd2dd53f0`. W §8 jawnie odnotowano brak głównego PDF na gałęzi. |
| `experiments/exp01_benchmark/protocol.md` | Odczyt kluczowych postanowień v1.4.1: prospektywny kontrast degradacji, bramka zamrożenia i oddzielne rodziny. |
| R06 | [Przypięty JSON](https://github.com/MatPomGit/msc-rvi/blob/f2278a3d98b3788772fde7071f3ad6ccd873a060/research/evidence/p01/rvi-r03-r06/rvi_r06_results.json), commit `f2278a3d98b3788772fde7071f3ad6ccd873a060`, blob zwrócony przez API `cb03c57cdde885c9e0d53ad9c55819e5b4d41383`, 974504 znaków, 1728 rekordów. Pełny JSON odczytano przez API, lecz nie zmaterializowano jako pliku w Pythonie. |
| R05 | [Artefakt 14941045859](https://github.com/MatPomGit/msc-rvi/actions/runs/45434788504); oryginalny ZIP odzyskany i sprawdzony w Pythonie. |
| Kod historyczny | Odczyt `PROVENANCE.txt`, `rvi_r05_audit.py`, `rvi_r06_audit.py`, `rvi_oracle_audit.py` i `src/rvi/oracle.py` na przypiętej rewizji. |

Źródła są wystarczające do recenzji naukowej i niezależnej kontroli projekcji wyników. Nie są wystarczające do pełnego odbioru technicznego na identycznych bajtach wszystkich plików. Próba `git ls-remote` w kontenerze nie powiodła się z powodu braku rozpoznawania hosta GitHub; odczyt był możliwy przez API. Zapis zdalny byłby zmianą publicznej gałęzi, więc raport zapisano lokalnie w zadanej strukturze. Brak lokalnego klonu oznacza NOT_RUN dla pełnej budowy i repozytoryjnych walidatorów. 

## 2. Niezależna kontrola ilościowa

### 2.1 Pochodzenie i parowanie

W Pythonie odczytano oryginalny ZIP R05 bez uruchamiania jego kodu. SHA-256 ZIP: `3b3c9d4f5da790be44748d28eeee915561d6480996ae25027396618e15adb8c7`; SHA-256 `decision-population.json`: `e8cffba110dd20e81f90fd2df7d8f3eb037092663ae4f4ac604eafd790a723c3`. Wszystkie 98/98 sum członków archiwum i 192/192 hashy scen są zgodne. Populacja: `exploratory_not_confirmatory`, `development_decision`, seed 20261125, `policy_evaluations=0`. Zbiory A0/Af i zapisane minimalne czasy dla pierwszych akcji nie wykazały sprzeczności.

Z pełnego JSON R06 w kanale API wyprowadzono projekcję uporządkowaną według identyfikatora przypadku i dziewięciu metod (pierwszy indeks, flaga sukcesu, wykonalność i ekspozycja; osobno liczniki przejść i histogram pokrycia zaokrąglonego do 1e-6). Stwierdzono 1728 unikatowych par identyfikator/metoda, 192 identyfikatory, zgodność flag i metadanych w obrębie par oraz 0 sukcesów w przypadkach niewykonalnych. Projekcję wprowadzono do Pythona, sprawdzając zgodność odcisków FNV-1a uporządkowanych identyfikatorów wszystkich przypadków (`2ca1e5ad`), podzbioru wykonalnego (`2c70012d`), flag wykonalności (`af9c527d`), pierwszych akcji/sukcesów (`733d3909`) i czterech list liczników (`a5bfb43d`, `b1923e13`, `e42067fa`, `a84848a3`). Zgodność ekspozycji: 84/84. FNV służy wykrywaniu błędów przeniesienia projekcji, nie jest kryptograficznym potwierdzeniem całego JSON. Nie przeliczono niezależnie SHA-1 pełnego blobu R06 w Pythonie. Nie uruchamiano `rvi_r06_audit.py`, ponieważ wykonuje polityki na scenach, a zadanie zabrania nowych symulacji.

### 2.2 Wynik klasyfikacji (tabela 1, s. 7)

| Polityka | Sukces | Legalna pułapka | Porażka po wykonalnym ruchu | Nielegalna próba | Brak ruchu |
|---|---:|---:|---:|---:|---:|
| Fixed order | 0 | 30 | 34 | 20 | 0 |
| Greedy coverage | 9 | 23 | 38 | 14 | 0 |
| Greedy distance | 62 | 0 | 22 | 0 | 0 |
| Fixed weight | 62 | 4 | 18 | 0 | 0 |
| Budget-adaptive weight | 62 | 4 | 18 | 0 | 0 |
| Feasible greedy | 17 | 28 | 39 | 0 | 0 |
| Gain per cost | 70 | 4 | 10 | 0 | 0 |
| Horizon 2 | 41 | 22 | 21 | 0 | 0 |
| Horizon 3 | 56 | 24 | 4 | 0 | 0 |

Każdy wiersz sumuje się do 84. W 756 próbach wykonalnych stwierdzono 0 sukcesów z pierwszą akcją poza Af. Zgodność z tabelą 1: PASS. W R06 sukces fixed weight i fuzzy_budget jest identyczny w 192/192 przypadkach (kontrola na pełnym odczycie API). Nie oznacza identyczności tras. 

### 2.3 Nakład planowania i pokrycie (tabela 2, s. 7)

| Polityka | Suma sprawdzeń | Średnia | Mediana | Q1 | Q3 | Średnie pokrycie (%) |
|---|---:|---:|---:|---:|---:|---:|
| Feasible greedy | 1953 | 23,25 | 21 | 20 | 26 | 81,3391 |
| Gain per cost | 2064 | 24,5714 | 26 | 21 | 26 | 97,6508 |
| Horizon 2 | 9963 | 118,6071 | 124 | 80 | 157 | 91,2645 |
| Horizon 3 | 37977 | 452,1071 | 401,5 | 266,75 | 599,25 | 95,2369 |

Kwartyle: interpolacja liniowa, n=84; pokrycie z histogramów wartości zaokrąglonych do 1e-6, błąd średniej najwyżej 0,00005 p.p. Zgodność po zaokrągleniu z tabelą 2: PASS. Stosunek sum sprawdzeń H3/GPC = 37977/2064 = 18,3997. Różnica sukcesu = 14/84 = 16,6667 p.p. Obie wielkości są opisowe. Nie jest to pomiar przyspieszenia, złożoności asymptotycznej ani skutku głębokości. 

### 2.4 Pary i ekspozycja (s. 7-9, tabela 3)

Pary GPC/H3: obie ukończyły 50, tylko GPC 20, tylko H3 6, żadna 8. Względem budżetu 1,05: 29/42 i 16/42. Przy 1,40: 41/42 i 40/42. Pomijając rodziny kolejno 001-008, różnice w p.p.: 22,3684; 18,4211; 15,7895; 10,5263; 14,7059; 13,8889; 17,1053; 20,5882. Podany zakres 10,5 do 22,4 jest zgodny. 

| Budżet | Ekspozycja | n | GPC: sukces / pułapka / inna porażka | H3: sukces / pułapka / inna porażka |
|---|---|---:|---|---|
| 1,05 | Tak | 42 | 29 / 4 / 9 | 16 / 24 / 2 |
| 1,40 | Tak | 21 | 20 / 0 / 1 | 21 / 0 / 0 |
| 1,40 | Nie | 21 | 21 / 0 / 0 | 19 / 0 / 2 |

W sumie ekspozycja 63/84, GPC 49/63 wobec 21/21, H3 37/63 wobec 19/21. Wszystkie 28 wyborów legalnej pułapki obu polityk wystąpiły przy 1,05. W przykładzie `decision_dev_001_n6_f55_o0_r105`: budżet 19,1536513668291 s, A0={1,2,3,4,5,6}, Af={2}, próba GPC [4,5,1]. W `_r140`: budżet 25,538201822438793 s, A0 identyczny, Af={1,2,3,4,5}, próba [4,5,1,3]. W obu przypadkach porażka; zmienia się status pierwszej akcji. Zgodność tabeli 3 i przykładu: PASS. 

### 2.5 Znaczenie orakla i protokołu

`src/rvi/oracle.py` (linie 15-68) przeszukuje prefiksy różnych kandydatów, używa tego samego modelu akwizycji, kończy rozszerzanie po pokryciu wszystkich wymaganych regionów i zapisuje najkrótszy pełny przebieg oraz minimalne czasy według pierwszej akcji. Dodatni koszt każdej akwizycji uzasadnia zatrzymanie po sukcesie. Orakl jest dokładny wyłącznie w deklarowanej przestrzeni skończonych prostych sekwencji kandydatów i modelu kosztu, nie w przestrzeni ciągłej ani grafie dopuszczającym powroty. `rvi_oracle_audit.py` zawiera niezależną implementację przejść i widoczności; historyczny R06 sprawdza świadka optymalnego, nie stanowi w tym kroku nowej weryfikacji wszystkich tras. R05 ustala pułapkę z różnicy A0 i Af, a nie z wyniku polityki. `rvi_r06_audit.py` liczy odrzucone rozszerzenia horyzontu i sprawdzenia kandydatów, nie czas procesora. Zapis pierwszego indeksu poprzedza obsługę błędu przejścia, co prawidłowo uzasadnia odrębność nielegalnej próby od legalnej pułapki.

W protokole 1.4.1 pierwotny estymand obejmuje różnicę degradacji skuteczności między warunkiem nominalnym i zrównoważonymi warunkami utrudnionymi dwóch zamrożonych metod; niezależna jednostka wnioskowania to rodzina geometrii. R06 nie zawiera zamrożonej próby potwierdzającej i nie estymuje tego kontrastu. Ponowna agregacja R06 nie zmienia statusu dowodów. Brak potrzeby uruchamiania nowych symulacji w celu obrony ograniczonej tezy opisowej.

## 3. Ocena nowości naukowej

Wartość informacyjna dekompozycji jest wykazana: trzy polityki o wyniku 62/84 różnią się liczbą legalnych pułapek (0, 4, 4). Jednak wartość informacyjna nie dowodzi nowości metodologicznej ani pierwszeństwa. Sprawdzono dostępne pełne teksty kluczowych prac w poniższych miejscach (2026-12-06).

| Praca | Dowód źródłowy i wniosek |
|---|---|
| Hoffmann (2001), [pełny tekst](https://ijcai.org/proceedings/2001/63) | §2, §4, definicja 4: analiza rozwiązywalnych zadań i stanów, z których cel jest nieosiągalny. Bezpośredni precedens pojęcia dead end; brak podstaw do deklarowania nowej koncepcji. |
| Seipp et al. (2016), [pełny tekst](https://ijcai.org/proceedings/2016/459) | §4, definicje 3-5, twierdzenie 1 i algorytm 1: warunek rozwiązywalności poprawiających następców. Bezpośredni precedens zachowania wykonalnej kontynuacji. |
| Fu et al. (2023), [pełny tekst wydawcy](https://doi.org/10.1177/02783649231171646) | Sekcja dotycząca inspection graph, ryc. 3, algorytm 1, twierdzenie 1, §8.2 i ryc. 11: stany połączone z podzbiorami obserwowanych punktów, wyszukiwanie na grafie, jakość trasy i rozkład czasu obliczeń. Uzasadnia rozróżnienie między planowaniem a retrospektywną diagnozą. |
| Singh et al. (2009), [pełny tekst](https://www.academia.edu/86486010/Efficient_Informative_Sensing_using_Multiple_Robots), DOI [10.1613/JAIR.2674](https://doi.org/10.1613/JAIR.2674) | §4, ryc. 3, s. 714-715: wybór pierwszej lokalizacji przez reguły nagrody i nagrody/kosztu może prowadzić do arbitralnie słabszej wartości od rozwiązania optymalnego. Różnica: maksymalizacja informacji i warunek powrotu, a nie binarna wykonalność pełnego pokrycia w R06. |
| **Mizutani et al.**, [arXiv:2407.00251](https://arxiv.org/abs/2407.00251), [pełny tekst autorów](https://kuntz.cs.utah.edu/wp-content/uploads/sites/136/2024/09/Mizutani2024_WAFR.pdf) | §2, s. 5: Graph Inspection; §3.1, s. 6, twierdzenie 1: dokładne programowanie dynamiczne; §3.2: ILP; §5, ryc. 6: porównanie inspekcji mostu i zadania medycznego. Mocny, pominięty komparator. W odróżnieniu od R06 model dopuszcza powroty i zakłada trasę zamkniętą. Sama dokładność rozwiązania grafowego nie jest wkładem P01. |

Trzy pozostałe cytowania kontekstowe: Scott et al. (2003), Bircher et al. (2016) i Glorieux et al. (2020) nie przeszły w tej recenzji pełnej niezależnej kontroli tekstów (NOT_RUN dla kompletnego audytu tych pozycji). Wyszukiwanie celowane nie dowodzi braku precedensu dokładnie takiego samego zestawienia kategorii. Nie ma podstaw do żądania nowego algorytmu lub eksperymentu, jeśli autor utrzyma charakter aplikacyjnego studium retrospektywnego; akceptacja naukowa przez konferencję pozostaje niepewna. 

Najwęższa obroniona teza: na tym konkretnym zbiorze rozwojowym zestawienie dokładnej wykonalności pierwszej akcji z zapisanym przebiegiem rozróżnia odmienne profile porażek przy identycznym wyniku ukończenia; wniosek dotyczy wyłącznie zadanego modelu i zbioru.

## 4. Uwagi recenzenckie z kryteriami odbioru

### Merytoryczne

| ID | Ważność | Lokalizacja | Obserwacja i dowód | Oczekiwane działanie | Kryterium odbioru |
|---|---|---|---|---|---|
| SCI-01 | MAJOR | §2, §5.1, bibliografia | Pominięto dokładne algorytmy Graph Inspection Mizutani et al., §2-3, tw. 1. Praca jest bliższym komparatorem dla dokładnego orakla niż same metody przybliżone. | Dodać i skontrastować dokładne DP/ILP, trasę zamkniętą i powroty; wskazać wyłącznie diagnostyczny cel R06. | Cytowanie zweryfikowanego tekstu i jednoznaczne rozdzielenie orakla od nowej metody optymalizacji. |
| SCI-02 | MAJOR | §3.3, §5.3 | Budżet wyznaczono za pomocą orakla, 0/64 wykonalnych przy 0,80, 42/64 przy każdym wyższym poziomie. Częstotliwość wykonalności jest w dużej mierze skutkiem konstrukcji zbioru; nie jest estymatorem częstości w populacji. | Wyraźnie odróżnić 42/64 strukturalnie wykonalnych od 84/192 po konstrukcji budżetu. Opisać pierwszy cel jako charakterystykę projektu, nie niezależne odkrycie. | Abstract/Introduction/Results wskazują mianowniki i zależność od konstrukcji budżetu. |
| SCI-03 | MAJOR | §3.1-3.4 | Niedostateczna specyfikacja do samodzielnej reimplementacji: brak jawnego seed, generatora rodzin (r05, linie 16-35), pełnej funkcji rankingu historycznego oraz tolerancji (rvi_oracle_audit.py, linie 30-59). | Dodać kompaktową specyfikację lub wskazać anonimowy dostęp do zamrożonego kodu i parametrów; opisać porządek/tie-break. | Czytelnik może jednoznacznie odtworzyć model i reguły bez dopowiadania parametrów. |
| SCI-04 | MINOR | §3.2, równanie (3) | Formalnie T*(a) opisano jako minimum po trasach już legalnych budżetowo, a następnie ponownie nałożono ścisłe T*≤B. Implementacja dopuszcza tolerancję 8 ULP. W R05 0 skończonych minimów przekracza B, więc brak zmiany liczb. | Zdefiniować T* na trasach spełniających reguły geometryczne bez ograniczenia budżetowego, a następnie zastosować jawny predykat budżetu z tolerancją; albo użyć wprost istnienia legalnej kontynuacji. | Równanie zgodne z implementacją, A0/Af i wszystkie liczby zachowane. |
| SCI-05 | MINOR | Abstract, Introduction, Conclusion | Skrót dekompozycji pomija nielegalne pierwsze próby w całym zbiorze. Tabela 1 wykazuje 20 dla fixed order i 14 dla greedy coverage. Dla GPC/H3 brak tego problemu. | Rozróżnić skrót dotyczący dwóch polityk od pełnego pięcioklasowego podziału, uwzględnić nielegalne próby. | Brak sugestii, że wszystkie porażki należą do dwóch klas legalnych pierwszych akcji. |
| SCI-06 | MINOR | §1, §4.2, §5.2 | Stwierdzenie o raportowaniu modelowanego czasu wykonania osobno od sprawdzeń przejść jest silniejsze niż zawartość wyników. R06 ma `elapsed_s`, ale tabele pokazują tylko licznik sprawdzeń i pokrycie. | Zmienić deklarację na rozróżnienie pojęciowe, albo dodać jawnie zdefiniowaną statystykę czasu z archiwum i mianownik. Preferowana pierwsza opcja (KISS). | Tekst odpowiada faktycznie raportowanym wynikom; żadnej interpretacji 18,4 jako przyspieszenia. |
| SCI-07 | MINOR | §2 | Singh et al. nie jest wyłącznie ogólnym przykładem budżetu; §4 i ryc. 3 bezpośrednio demonstrują skutki pierwszego wyboru. | Wprost odnieść się do przykładu i do różnicy między wartością informacji a binarnym pokryciem. | Odróżnialna teza bez deklarowania nowości pojęcia. |
| SCI-08 | MAJOR | §6 | Brak odtwarzalnego, dostępnego dla anonimowego recenzenta pakietu danych i kodu; dokument uczciwie przyznaje brak. Centralna teza zależy od połączenia dwóch archiwów, z których R05 jest artefaktem CI. | Ustalić trwałą, kontrolowaną formę udostępnienia dopuszczonych źródeł i pełną mapę SHA; nie ujawniać autorstwa w anonimowym materiale. | Niezależna osoba ma możliwość zweryfikowania tabel i pochodzenia bez uruchamiania nowych symulacji; deklaracja dostępności zgodna z rzeczywistym stanem. |

### Redakcyjne i wizualne

| ID | Ważność | Lokalizacja | Obserwacja i dowód | Oczekiwane działanie | Kryterium odbioru |
|---|---|---|---|---|---|
| ED-01 | MINOR | §3.5 | Określenie avoidable failure może sugerować kontrfaktyczną gwarancję poprawy. Tekst zastrzega zakres, ale termin jest zbędnie obciążony. | Preferować failed oracle-feasible case, zachować formalne znaczenie. | Terminologia konsekwentna w całym tekście. |
| ED-02 | MINOR | Ryc. 2, s. 9 | Wąskie segmenty 4 przypadków i gęsty deseń utrudniają odczyt etykiety, szczególnie po pomniejszeniu. Rycina 1 poprawna, skala logarytmiczna jawna; oba wykresy mają właściwe mianowniki. | Poprawić kontrast i czytelność małych segmentów, np. etykiety poza słupkiem. | Czytelność w skali szarości przy docelowej szerokości LNCS; wartości i mianownik 84 bez zmian. |
| ED-03 | MINOR | Tabela 2, s. 7 | IQR opisano jako pierwszy i trzeci kwartyl, podczas gdy IQR bywa rozumiany jako ich różnica. Podano przedział kwartylowy. | Zmienić nazwę kolumny na Q1-Q3; opisać interpolację liniową. | Jawna konwencja statystyki. |
| ED-04 | MINOR | s. 1 i metadane | Oznaczenia Internal review draft v1.2.0, Anonymous submission oraz Affiliation withheld for review są poprawne dla szkicu, ale roboczy numer wersji zwiększa możliwość wyszukania publicznego dokumentu. | Na etapie finalizacji usunąć wewnętrzne oznaczenia z PDF i metadanych; zachować wersję w rejestrze wewnętrznym. | PDF do recenzji pozbawiony roboczych identyfikatorów, bez utraty kontroli wersji. |

### Techniczne i konferencyjne

| ID | Ważność | Lokalizacja | Obserwacja i dowód | Oczekiwane działanie | Kryterium odbioru |
|---|---|---|---|---|---|
| TECH-01 | BLOCKER | Gałąź, v1.2.0 | Główny PDF nie istnieje pod oczekiwaną ścieżką na head (404); PDF załączony do rozmowy ma poprawną treść, lecz nie wykazano jego tożsamości z budową na SHA. Brak lokalnego klonu (DNS). | W lokalnym klonie dokładnej rewizji uruchomić czystą kompilację i zweryfikować nowy PDF, log i hashe. Nie publikować identyfikującego pakietu na gałęzi. | PASS budowy, brak nierozwiązanych cytowań/odsyłaczy i przepełnień, porównanie treści i renderów wszystkich stron, SHA źródeł i PDF zapisane. |
| TECH-02 | BLOCKER | Przypięte R05/R06, §6 | Pełny R06 dostępny przez API; Python sprawdził projekcję, nie pełny surowy JSON. Brak lokalnego niezależnego SHA-1 blobu R06 i bezpośredniego pełnego trybu `--archive`. | Uruchomić tylko skrypty agregacji/klasyfikacji istniejących danych w lokalnym klonie, z R05 ZIP i surowym R06. Nie wykonywać polityk ani generowania scen. | SHA-1 R06 i SHA-256 R05/populacji zgodne; pełne parowanie i wszystkie tabele PASS bez projekcji pośredniej. |
| TECH-03 | BLOCKER | Anonimowość zewnętrzna | Repozytorium jest publiczne, źródło ma identyczny tytuł i szczegółowe wyniki. Oficjalne zasady wymagają anonimowości i oryginalnych, niepublikowanych prac, lecz nie rozstrzygają wprost statusu wcześniejszego publicznego szkicu. | Autor podejmuje udokumentowaną decyzję o zgodności i akceptowalnym ryzyku. Nie zakładać, że usunięcie pliku wymaże historię, kopie lub indeksy. | Udokumentowana decyzja przed zgłoszeniem; osobna kontrola PDF, źródeł i ekspozycji publicznej. Bez kontaktu z konferencją w tym zadaniu. |
| TECH-04 | MAJOR | Pakiet pierwszego zgłoszenia | Oficjalnie wymagane anonimowy PDF i nieanonimowe źródła. Nie ustalono kompletnego prywatnego pakietu, danych autorów i miejsca przekazania. | Przygotować rozłączne produkty po zamknięciu recenzji i decyzji autora. | Źródła z potwierdzonymi danymi w prywatnym kanale, anonimowy PDF bez identyfikatorów, zgodność z bieżącymi wytycznymi. |

## 5. Kontrola ICAISC 2027 i anonimowości

Oficjalna strona [icaisc.eu](https://icaisc.eu/) (odczyt 2026-12-06), sekcje Important dates i Author Instructions and Submission: termin 22 grudnia 2026; konferencja 20-24 czerwca 2027 w Zakopanem; pełny tekst anglojęzyczny, preferencyjnie około 12 stron, Springer LNAI, podwójnie anonimowa recenzja. Pierwsze zgłoszenie obejmuje anonimowy PDF oraz nieanonimowe źródła. Finalne źródła LaTeX i podpisana zgoda wydawnicza po akceptacji. Wymóg osobistego przedstawienia zaakceptowanej pracy dotyczy publikacji w materiałach. Objętość szkicu jest zgodna z preferencją, a nie dowodem formalnego dopuszczenia.

Kontrola samego załączonego PDF: autor w metadanych `Anonymous`, creator `LaTeX with hyperref`, producer `LuaTeX-1.18.0`, brak XMP, 0 osadzonych załączników; 9 adnotacji URI (7 unikatowych celów, wyłącznie cytowania bibliograficzne). Tekst nie zawiera nazwiska autora, afiliacji, nazwy repozytorium ani bezpośredniego adresu kontaktowego. Nie ma jawnie samoidentyfikujących cytowań w wykazie siedmiu pozycji. Nie przeprowadzano porównania autorstwa publikacji z pełnym rejestrem osobowym autora. PASS w zakresie bezpośrednich identyfikatorów; nie jest to gwarancja anonimowości. Podmiot metadanych i tekst strony 1 zawierają numer wersji. Przejrzano rendery 12 stron i szczegółowe ryciny 1-2 oraz tabele 1-3: brak widocznych przepełnień, poprawne osie, mianowniki i wartości, uwaga ED-02 dotycząca czytelności. 

Ryzyko zewnętrzne: publiczna gałąź zawiera identyczny tytuł źródła, unikatowe liczby, raporty wewnętrzne i historię przypisującą zawartość do konta repozytorium. Recenzent może powiązać treść z repozytorium bez linku w PDF. Nie potwierdzono indeksowania przez wyszukiwarki ani rzeczywistej próby identyfikacji przez recenzenta. Oficjalna strona nie precyzuje, czy publiczne repozytorium/preprint narusza wymóg niepublikowanej pracy; nie można automatycznie uznać ani zakazu, ani dopuszczalności. Rekomendacja: nie zwiększać publicznej ekspozycji, oddzielić pakiet identyfikujący i rozstrzygnąć ryzyko przed zgłoszeniem. Nie kontaktowano się z konferencją.

## 6. Status testów i decyzja

| Kontrola | Status |
|---|---|
| Oryginalny R05 ZIP, sumy członków i scen | PASS |
| R06: liczność, unikatowość, metadane, sukcesy niewykonalne (odczyt API) | PASS |
| Python: projekcja i połączenie R05/R06, wszystkie kategorie, pary, straty, rodziny | PASS (tryb projekcji) |
| Python: liczniki, kwartyle, pokrycie | PASS (projekcja i histogram) |
| Pełny surowy R06 i niezależny SHA-1 w Pythonie, `--archive` | NOT_RUN |
| Nowe przebiegi polityk i orakla | NOT_RUN (poza zakresem) |
| Odczyt statyczny logiki orakla i archiwalnych liczników | PASS w zadeklarowanym modelu; SCI-04 |
| Kluczowe teksty literatury | PASS dla pięciu omówionych źródeł; pozostałe NOT_RUN |
| Weryfikacja nowości aplikacyjnej jako pierwszeństwa | NOT_RUN / nieudowodniona; nie formułować takiego twierdzenia |
| Kompilacja dokładnego SHA, porównanie binarnego PDF | NOT_RUN |
| Kontrola wizualna załączonego PDF | PASS z ED-02 |
| Bezpośrednia anonimowość załączonego PDF | PASS z ED-04 |
| Anonimowość zewnętrzna i status publicznego szkicu | HOLD |
| `scripts/validate.py`, `scripts/check_agent_docs.py`, MkDocs, CI na head | NOT_RUN |

**Naukowo: REVISE.** Wyniki liczbowe są spójne, a opisowa teza jest obroniona w ograniczonym zakresie. Nie rekomenduję rozszerzenia badania o nowe symulacje ani przekształcenia protokołu. Najistotniejsze korekty dotyczą literatury dokładnej inspekcji grafowej, przejrzystości projektu, specyfikacji i reprodukowalności. 

**Technicznie: REVISE, bramka HOLD dla zgłoszenia.** Brak pełnego odbioru surowych danych w Pythonie, niezależnej budowy na SHA i rozstrzygnięcia ryzyka publicznej gałęzi. Żadna z tych blokad nie dowodzi nieprawidłowości liczb. Po ich zamknięciu oraz rozliczeniu wszystkich uwag można oceniać pakiet finalny; obecnie nie kieruję automatycznie do następnego promptu. Werdykt GO może zostać nadany dopiero po odbiorze i nie stanowi zgody na wysłanie pracy.

**Dostarczenie:** lokalny plik `manuscripts/MSC-RVI-P01/icaisc/RECENZJA-NIEZALEZNA.md`. Brak lokalnego klonu uniemożliwia zapis bezpośrednio w rzeczywistym worktree. Nie wykonano zdalnych zapisów, push, merge, publikacji, zgłoszenia, zmiany danych ani manuskryptu. 
