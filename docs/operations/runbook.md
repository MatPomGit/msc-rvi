# Runbook msc-rvi

## Przygotowanie
Sprawdź `git rev-parse HEAD`, `git status --short`, [AGENTS.md](../../AGENTS.md), uprawnienia, protokół i dostępne zasoby. Używaj izolowanego środowiska; wersje zależności zgodnie z [CI](../../.github/workflows/docs-pages.yml). Nie uruchamiaj niezaufanych PR na stałym runnerze.

## Weryfikacja i odtwarzanie
```bash
python -m pip install -e .
python scripts/validate.py
python scripts/check_agent_docs.py
python -m compileall -q src scripts tests
```

Odtwarzaj pilotaż i porównania decyzji według dokładnych parametrów z workflow docs-pages, zachowując manifest, seed, wersje zależności i odrębne katalogi wyników. Nie nazywaj pilotażu badaniem konfirmacyjnym. Dane obrazowe operatora pozostają w zatwierdzonym magazynie.

## Diagnostyka i zatrzymanie
Przy FAIL zapisz pierwszy błąd, dokładny SHA, polecenie i wersje narzędzi. Napraw przyczynę i powtórz właściwy test. Zatrzymuj tylko własne procesy, zachowaj wyniki częściowe. Brak danych lub środowiska oznacz NOT_RUN/UNAVAILABLE.

## Odtworzenie i odbiór
Zabezpiecz konfiguracje i wyniki w uprawnionym magazynie; odtwórz poprzedni zweryfikowany SHA w osobnym katalogu i ponownie uruchom kontrole. Nie wykonuj force-push ani automatycznego usuwania danych. W PR zapisz wyniki PASS/FAIL/NOT_RUN oraz blokady. Publikacja i zmiany produkcyjne wymagają odrębnej zgody.
