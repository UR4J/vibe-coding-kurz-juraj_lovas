# Domácí úkol č. 2: Nastavení kódovacího agenta

> Nasdílejte nastavení Vašeho kódovacího agenta, využijte MCP Servery, Skilly, Subagenty. Nepoužívejte plugins ani marketplace. Kódovací agenti: Codex, Claude Code.

**Use case:** agent, ktorý stavia interné nástroje pre Neohunter (headhunting) tak, aby nič neodoslal, nezmazal ani neprisľúbil bez súhlasu a aby "hotové" znamenalo overené. Hlavný agent je Claude Code, rovnaké jadro pravidiel a MCP má aj Codex.

Bez pluginov a bez marketplace: všetko sú obyčajné súbory v repozitári, ktoré sa dajú prečítať a skontrolovať.

## Čo je v nastavení

| Časť | Súbor | Načo |
|:--|:--|:--|
| Pravidlá | `CLAUDE.md`, `AGENTS.md` (Codex) | pracovný postup, päť stopiek, bezpečnosť dát, pravidlá kódu a textov |
| MCP servery | `.mcp.json`, `codex/config.toml` | `playwright` (overenie UI v prehliadači), `github` (issues a PR ako backlog), `leexi` (prepisy náborových hovorov) |
| Subagenti | `.claude/agents/` | `verifier` (nezávislé overenie pred "hotovo"), `code-reviewer` (kontrola pred commitom), `researcher` (rešerš dokumentácie, čistý kontext) |
| Skilly | `.claude/skills/` | `verify-before-done` (hotové až po overení), `commit-message` (krátke správy, kontrola kľúčov), `anti-slop-ui` (UI, ktoré nevyzerá ako generický výstup AI) |
| Oprávnenia | `.claude/settings.json` | čo smie bez pýtania (testy), čo len so súhlasom (commit, push), čo nikdy (čítať `.env`, force push, `rm -rf`) |
| Hook | `.claude/hooks/guard_bash.py` | PreToolUse hook: pravidlá v kóde, nie v prompte, model ich nemôže "prehovoriť" |
| Testy | `tests/test_guard.py` | 23 testov hooku: čo musí zastaviť a čo musí pustiť |

## Prečo takto

- **Overuje niekto iný, než kto kód písal.** Subagent `verifier` nevidí, ako kód vznikal, preto ho neobhajuje. Skill `verify-before-done` ho volá pred každým "hotovo".
- **Pravidlá, ktoré sa nesmú porušiť, sú v kóde.** Text v `CLAUDE.md` je prosba, hook je zámok. Oprávnenia v `settings.json` a hook sa dopĺňajú: oprávnenia zachytia známe príkazy, hook aj ich varianty (`rm -fr`, `git push -f`, `head .env.local`).
- **Čistý kontext.** Každá úloha je jedno issue a nová relácia, rešerš robí `researcher` mimo hlavného kontextu. Model sa vyberá podľa práce: overenie Sonnet, review Opus, rešerš Haiku.
- **MCP s pevnou verziou.** `@playwright/mcp@0.0.84`, nie `@latest`: každé spustenie spustí ten istý kód. Kľúče idú cez premenné prostredia (`${GITHUB_PAT}`), nie v súbore.

## Spustenie

```bash
# skopírovať obsah priečinka do koreňa projektu
export GITHUB_PAT=...            # token s prístupom k repozitáru, nie v súbore
claude                           # pri prvom spustení potvrdiť MCP servery z .mcp.json
/mcp                             # leexi: prihlásenie cez OAuth
uv run --with pytest pytest -q tests    # testy hooku
```

Codex: `AGENTS.md` do koreňa projektu, obsah `codex/config.toml` do `~/.codex/config.toml`.

## Overenie (14. 12. 2026, Claude Code 2.1.346)

- `pytest`: 23 z 23 testov prešlo.
- Skutočný beh Claude Code s týmto nastavením: príkaz `git reset --hard HEAD` zastavil hook ešte pred spustením s hláškou `Zablokované hookom guard_bash: git reset --hard zahodí prácu (stopka 3).`
- Claude Code vidí všetkých 3 subagentov a 3 skilly, `playwright` MCP sa pripojil s 25 nástrojmi. `github` a `leexi` potrebujú sieť a prihlásenie, v testovacom prostredí boli zablokované proxy.
