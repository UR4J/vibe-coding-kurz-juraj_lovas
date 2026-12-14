---
name: verify-before-done
description: Použi pred tým, než oznámiš, že úloha je hotová, alebo pred commitom a pull requestom. Zabezpečí, že hotové znamená overené testami a nezávislým subagentom.
---

# Hotové až po overení

Pravidlo: neoverená práca nie je hotová. Overuje niekto iný než ten, kto kód písal.

## Postup
1. Spusti `uv run pytest -q`. Ak test chýba pre to, čo si menil, napíš ho najprv.
2. Pri oprave chyby: test, ktorý chybu zachytí, musí pred opravou padať a po oprave prejsť.
3. Zavolaj subagenta `verifier` so zadaním issue a zoznamom zmenených súborov.
4. Pri verdikte NEHOTOVO oprav prvú vec zo zoznamu a vráť sa na krok 1. Najviac 3 kolá, potom sa zastav a opíš, čo nejde.
5. Pri verdikte HOTOVO dopíš do `docs/changes.md` dve až tri vety: čo sa zmenilo, čo si zistil, čo ostáva.

## Čo nikdy
- Nehovor "hotovo" bez výstupu testov.
- Nemeň test len preto, aby prešiel. Ak je test zlý, napíš prečo.
