---
name: commit-message
description: Použi pri každom commite. Píše krátke commit správy po slovensky, ktoré vysvetľujú prečo, a kontroluje, že v commite nie je kľúč ani osobný údaj.
---

# Commit správy

## Kontrola pred commitom
1. `git diff --cached` a hľadaj: API kľúče, tokeny, `.env`, mená a maily kandidátov alebo klientov. Ak niečo nájdeš, zastav sa a povedz to.
2. Repo je verejné: čo je v commite, uvidí každý.

## Tvar správy
- Prvý riadok najviac 72 znakov, malým písmenom, bez bodky: `úkol 2: hook blokuje čítanie .env`.
- Prázdny riadok, potom 1 až 3 vety: prečo zmena vznikla, nie čo je vidieť v diffe.
- Bez dlhej a strednej pomlčky.
- Materiál od lektora vždy samostatný commit `lekcia NN: materiál od lektora`, vlastná práca až v ďalšom.
