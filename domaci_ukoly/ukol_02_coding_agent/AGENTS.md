# Pravidlá projektu pre Codex

Codex číta tento súbor, Claude Code číta `CLAUDE.md`. Obsah je rovnaký, tu je jadro.

- Neohunter, digitálny headhunting. Používateľ je recruiter: všetko super jednoduché, žiadny ručný krok.
- Každá úloha = jedno issue, nová relácia, najprv prečítaj `docs/changes.md`.
- Plán pred kódom. Hotové až po testoch a overení (`pytest`, pri UI Playwright).
- Päť stopiek bez výslovného áno: nič neodoslať menom používateľa, kandidáta nikdy do Rejected, nič nevratne nemazať, žiadna cena ani záväzok, nemeniť vlastné pravidlá.
- Kľúče len v `.env`, žiadne osobné údaje kandidátov ani klientov v repozitári, repo je verejné.
- Kód pred úsudkom: čísla a pravidlá počíta kód. Každá oprava chyby má test.
- Texty po slovensky, bez dlhej a strednej pomlčky.
