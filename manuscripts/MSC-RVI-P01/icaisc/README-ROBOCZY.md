# MSC-RVI-P01, szkic v1.1.0

Data: 6 grudnia 2026 r. To paczka robocza, nie komplet do zgłoszenia. Anonimowy PDF nie zawiera danych autora ani odsyłaczy identyfikujących jego repozytorium.

## Kompilacja na Fedorze

Wypakuj paczkę. Do zbudowania PDF potrzebujesz LaTeX z LuaLaTeX i latexmk. Rysunki są już gotowe i osadzone w źródle LaTeX. Klasa LNCS 2.26 jest dołączona bez modyfikacji z https://ctan.org/pkg/llncs; zobacz LNCS-LICENSE.md.

```bash
latexmk -pdflua -interaction=nonstopmode -halt-on-error MSC-RVI-P01_draft_v1.1.0.tex
```

## Odtworzenie danych do wykresów

```bash
python3 test_rvi_r06_v1.0.0.py --repo "$HOME/repo/msc-rvi" --out r06-report.json
python3 plot_r06.py r06-report.json
```

Pierwszy skrypt nie wymaga dodatkowych pakietów Pythona. Drugiego używa się tylko do przerysowania rycin; wymaga Matplotlib. Nie uruchamia się nowej symulacji. Obie ryciny powstają z raportu JSON i mają wspólną podstawę analizy: 84 scenariusze wykonalne.

## Proweniencja i interpretacja

- Dane: [R06, przypięty commit](https://github.com/MatPomGit/msc-rvi/blob/f2278a3d98b3788772fde7071f3ad6ccd873a060/research/evidence/p01/rvi-r03-r06/rvi_r06_results.json). Plik Git: `cb03c57cdde885c9e0d53ad9c55819e5b4d41383`. Raport potwierdzono ponownie w tym przebiegu; komunikat użytkownika dokumentuje również PASS na Fedorze.
- Wynik główny: 70/84 vs 56/84 i średnio 24,57 vs 452,11 sprawdzonych przejść. W parach: oba 50, tylko gain per cost 20, tylko horyzont 3 sześć, żaden osiem. Przy budżecie 1,40 wynik 41/42 vs 40/42 ogranicza uogólnienie z agregatu. Pomijanie po jednej rodzinie geometrii: różnica 10,5–22,4 p.p., opisowo.
- Pułapka oznacza istnienie co najmniej jednego dopuszczalnego pierwszego ruchu, po którym nie ma pełnej trasy. Nie identyfikuje ruchu faktycznie wybranego przez metodę ani przyczyny porażki.
- Przed GO: zweryfikować nowość względem najbliższych benchmarków, dokonać niezależnego audytu tabel i przygotować oddzielne źródła z potwierdzonym autorstwem. Nie przypisujemy efektu samej głębokości planowania, nie zgłaszamy przewagi metody rozmytej, niczego nie zgłoszono.
