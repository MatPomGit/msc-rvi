# Dowody niezależnej recenzji v1.2.0

Data archiwizacji: 2026-12-06. Rewizja recenzowana: `4eb3b1a2252f03a0d5834aa83291152928609619`.

Zachowano dostarczone przez autora pliki bez zmian bajtowych: raport `../RECENZJA-NIEZALEZNA.md`, `check.py` i `result.txt`. Ostatni akapit raportu opisuje stan w chwili recenzji, przed niniejszą archiwizacją. Zapis na gałęzi wykonano na wyraźne polecenie autora. Nie zmieniono manuskryptu, danych ani protokołu.

Skrypt jest historycznym zapisem kontroli projekcji, nie docelowym skryptem pełnej reprodukcji. Wymaga Pythona, NumPy oraz oryginalnego artefaktu R05 pod ścieżką `/mnt/data/r05.zip`. W bieżącej sesji powtórzono `python check.py` na tym artefakcie i porównano standardowe wyjście z dostarczonym `result.txt`: identyczne bajtowo (diff 0). Nie uruchomiono symulacji. Nie zmienia to statusu TECH-02 dla pełnego surowego R06.

SHA-256 plików wejściowych:
- RECENZJA-NIEZALEZNA.md: `424281d5b1bea5dd3284d48deb1a16dbd38e9020ac0397987cad72185a91d105`
- check.py: `3eb48a219403e500c5a3c0e485d8d452dfeacd79b0b6cb459d60722e1e30cd4e`
- result.txt: `918d0880e958c1af93145ce7704b2811aa0f66ce059a0cc09184409af2b693c4`

Werdykt recenzji: REVISE naukowo i technicznie; HOLD dla zgłoszenia. Następny krok: rozliczenie uwag recenzenckich zgodnie z `../PROMPT-04-PAKIET-KONCOWY.md`. Walidatory całego repozytorium: NOT_RUN.
