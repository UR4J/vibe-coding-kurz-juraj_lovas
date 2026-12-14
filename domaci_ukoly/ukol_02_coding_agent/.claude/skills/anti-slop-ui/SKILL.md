---
name: anti-slop-ui
description: Použi pri návrhu alebo stavbe akéhokoľvek UI, webu, landing page, obrazovky aplikácie alebo dashboardu, aby výsledok nevyzeral ako generický výstup AI.
---

# UI bez AI slopu

## Zdroj pravdy
Ak projekt má dizajn systém (`docs/brand.md`, `tokens.json`), platí ten. Tento skill ho nenahrádza, len kontroluje.

## Varianty pred leštením
- Nová obrazovka existujúcej značky: najprv 3 varianty rozloženia v rámci dizajn systému vedľa seba, používateľ vyberie, až potom leštiť.
- Nový produkt bez dizajn systému: najviac 10 štýlových smerov, výber, potom dizajn systém a až potom obrazovky.
- Najprv HTML návrh, potom kód, aby sa prenášal jedna k jednej.

## Jeden nástroj na jednu prácu
Komponenty, animácie a textúry ber z jednej overenej knižnice na typ práce. Nápad z galérie vždy prepíš do tokenov dizajn systému (farby, písmo, rádius, rozostupy). Výsledok, ktorý stále vyzerá ako predvolený shadcn alebo Tailwind, nie je hotový.

## Kontrola pred ukázaním
1. Všade tokeny dizajn systému, žiadne generické fialovo modré gradienty.
2. Žiadny predvolený vzhľad knižnice (karty, rádius, tiene).
3. Najviac jeden efekt alebo shader na obrazovku.
4. Každá animácia má úlohu: ukáže zmenu stavu alebo navedie pozornosť. Rešpektuj `prefers-reduced-motion`.
5. Žiadne emoji namiesto ikon, žiadny centrovaný hero s tromi rovnakými kartami bez dôvodu.
6. Text krátky a konkrétny, bez dlhej a strednej pomlčky.
7. Bol by tento screen rozpoznateľný aj bez loga? Ak nie, je stále generický.
8. Over v prehliadači cez Playwright: screenshot na mobile aj desktope, nič sa neprekrýva, kontrast WCAG 2.2 AA.
