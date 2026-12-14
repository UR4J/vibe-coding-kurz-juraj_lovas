#!/usr/bin/env python3
"""PreToolUse hook pre Bash: zastaví príkazy, ktoré porušujú päť stopiek alebo môžu uniknúť kľúč.

Claude Code pošle na stdin JSON s tool_input.command. Exit 2 = príkaz sa nespustí
a text zo stderr dostane model ako dôvod. Exit 0 = príkaz pokračuje.
Pravidlá sú v kóde, nie v prompte: model ich nemôže "prehovoriť".
"""
import json
import re
import sys

RULES = [
    (r"\brm\s+(-[a-zA-Z]*r[a-zA-Z]*f|-[a-zA-Z]*f[a-zA-Z]*r)\b", "rm -rf je nevratné mazanie (stopka 3). Presuň súbory do _to_delete/."),
    (r"\bgit\s+push\b.*(--force\b|\s-f\b)", "force push prepisuje históriu (stopka 3)."),
    (r"\bgit\s+reset\s+--hard\b", "git reset --hard zahodí prácu (stopka 3)."),
    (r"\bgit\s+clean\s+-[a-zA-Z]*f", "git clean -f maže súbory (stopka 3)."),
    (r"(^|[\s;&|])(cat|less|more|head|tail|type)\s+[^|;&]*\.env(?!\.example)(\.[\w-]+)?(?=\s|$)", "čítanie .env by poslalo kľúč do kontextu. Použi .env.example."),
    (r"(^|[;&|]\s*)(printenv|env)\s*($|\|)", "výpis premenných prostredia môže ukázať kľúče."),
    (r"\becho\s+\$\{?[A-Z_]*(KEY|TOKEN|SECRET|PAT|PASSWORD)\b", "výpis tajnej premennej."),
    (r"\bcurl\b[^|]*\|\s*(ba|z)?sh\b", "spustenie skriptu z internetu bez kontroly."),
    (r"\b(sendmail|mail\s+-s|mutt)\b", "odoslanie mailu menom používateľa (stopka 1)."),
]


def check(command: str):
    """Vráti dôvod zablokovania alebo None."""
    for pattern, reason in RULES:
        if re.search(pattern, command):
            return reason
    return None


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    command = (data.get("tool_input") or {}).get("command") or ""
    reason = check(command)
    if reason:
        print(f"Zablokované hookom guard_bash: {reason}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
