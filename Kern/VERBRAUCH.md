# VERBRAUCH.md — Verbrauchs-Messreihe

Ownership: Nur die Verbrauchs-Messreihe der Sessions — je Session eine
Zeile mit den gemessenen Kontext-Daten der App, als Rohmaterial für das
Harness-Update im März 2027. Nicht hier: Dateigrößen (liegen vollständig
in der Git-History und werden bei Bedarf per Skript frisch gemessen) und
Schlussfolgerungen (gehören in DECISIONS, sobald entschieden wird).
Format: Tabellenzeile je Session, nach Datum aufsteigend — Datum · Typ
des letzten Abschnitts · Kontext beim Ende-Schritt (Tokens von
Fenstergröße, Prozent) · Fixkosten (Summe der
Nicht-Nachrichten-Kategorien: Systemprompt, Werkzeuge, Memory, Skills) ·
größte Lese-Posten der Session als Namen, ohne geschätzte Token-Zahlen.
Zahlen nur aus den Verbrauchsdaten der App — gemessen, nicht geschätzt.
Eingetragen wird die Zeile im Ablauf von `/harness:ende`
(`Kern/WORKFLOW.md`).

| Datum | Typ | Kontext beim Ende-Schritt | Fixkosten | Größte Lese-Posten |
|---|---|---|---|---|
| 2026-12-16 | Brainstorm/Design | 269.414 von 400.000 (67 %) | 67.317 | GDD Pathmakers komplett · ROADMAP Pathmakers · WORKFLOW · DOC_RULES · INDEX + PLAN · Chronik-Enden (2 × DECISIONS, STOERUNGEN) |
| 2026-12-16 | Development | 147.558 von 400.000 (37 % — nach Auto-Kompaktierung, Spitze davor gemessen 321.255 = 80 %) | 66.595 | GDD Pathmakers komplett · WORKFLOW + INDEX + PLAN · ROADMAP Pathmakers · DECISIONS-Auszüge · 3 Spielfeld-Renders samt Sichtprüfung · Chronik-Enden |
