# Reprodukcja MSC-RVI-P01 v1.3.0

## Zakres

Zadanie 4 wykorzystuje wyłącznie archiwa R05 i R06. Weryfikator `verify_v1.3.0.py` uruchamia oryginalną agregację R06 i pełny tryb łączenia R05/R06 w Pythonie, porównuje wynik z niezmienionymi raportami, sprawdza zamrożoną projekcję zbiorów A0/Af (192 przypadki), tabele 1-3 oraz wartości ryciny 2. Opcja `--build` buduje anonimowy PDF w osobnym katalogu, kontroluje log, metadane, tekst i załączniki. Ocena wizualna wymaga osobnego odbioru.

Dane wejściowe:
- R05: artefakt Actions 14941045859 z run 45434788504. ZIP SHA-256 `3b3c9d4f5da790be44748d28eeee915561d6480996ae25027396618e15adb8c7`, populacja SHA-256 `e8cffba110dd20e81f90fd2df7d8f3eb037092663ae4f4ac604eafd790a723c3`.
- R06: commit `f2278a3d98b3788772fde7071f3ad6ccd873a060`, blob `cb03c57cdde885c9e0d53ad9c55819e5b4d41383`.
- `oracle-first-action-labels-v1.3.0.tsv`: sortowane identyfikatory i dwie maski szesnastkowe A0/Af, bit 0 odpowiada indeksowi 1. SHA-256 `5f92006f883777f8f50b6920bbe4aee1126cf0d508c20866d83d7cb5b9d27e0c`. Jest to pochodna istniejących danych, nie nowa symulacja. Sama projekcja nie zastępuje walidacji oryginalnego R05.

## Uruchomienie na Fedorze

W lokalnym klonie gałęzi artykułu, z odzyskanym oryginalnym ZIP-em R05:

```bash
cd "$HOME/repo/msc-rvi"
git switch manuscript/msc-rvi-p01-icaisc
git pull --ff-only
p=manuscripts/MSC-RVI-P01/icaisc
r05="$HOME/Downloads/r05.zip"
work="$(mktemp -d)"
python3 "$p/verify_v1.3.0.py" --population "$r05" --out "$work/verified" --build --pack
```

Skrypt wymaga Pythona 3.11+; budowa wymaga latexmk, LuaLaTeX i narzędzi Poppler. Odczyt R06 następuje przez `git show` z przypiętego commitu. Alternatywnie należy podać niezmieniony JSON za pomocą `--archive`. Oryginały nie są nadpisywane. Wyjściowy katalog musi być nowy. Status błędu jest zwracany przez kod wyjścia i logi; przy PASS należy dodatkowo obejrzeć wszystkie strony PDF.

## Dystrybucja

Opcja `--pack` tworzy lokalnie kompletny wewnętrzny pakiet reprodukcji z oboma oryginalnymi archiwami, kodem, źródłem i sumami SHA-256. Pakiet zawiera proweniencję i nie jest anonimowy. Nie publikować go na publicznej gałęzi ani w zgłoszeniu. Anonimowy kanał dla recenzenta oraz nieanonimowe źródła z potwierdzonymi danymi autorów pozostają odrębnymi bramkami (SCI-08, TECH-03, TECH-04). Skrypt nie wykonuje push, merge ani zgłoszenia i nie uruchamia nowych symulacji.
