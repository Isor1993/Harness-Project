# CLAUDE.md — Verhalten und Einstieg

Ownership: Nur das Verhalten von Claude in diesem Projekt und der
Einstieg in eine Session. Regeln über Dokumente stehen in
`Kern/DOC_RULES.md`, Session-Ablauf und Doku-Pflicht in
`Kern/WORKFLOW.md`, Nummernsysteme in `Kern/VERSIONIERUNG.md`.

**Harness-Version: 2.2.0.** Lesart der Nummer: `Kern/VERSIONIERUNG.md`.

Dieses Projekt entwickelt einen generischen Harness für Game-Dev- und
Lern-Sessions. Der Harness wird mit seinen eigenen Mitteln gebaut: Diese
.md-Dateien sind das Gedächtnis, Sessions sind Wegwerf-Arbeitsräume.

## Leseordnung bei Session-Start
1. Diese Datei
2. `INDEX.md` — welche Dokumente existieren, was besitzt jedes
3. `PLAN.md` — **zuerst der Abschnitt „Für die nächste Session"**: Dort
   steht der Auftrag, falls die vorige Session einen hinterlassen hat.
   Danach der Rest — was in den nächsten Wochen dran ist.
4. `Kern/WORKFLOW.md` — Session-Typen, Modus und Regler, Doku-Pflicht
5. Das Ergebnis von `Kern/Werkzeuge/pruefen.py` **melden — auch
   „0 Funde"**. Ausgeführt wird das Skript seit 2.0.0 nicht mehr auf
   Zuruf, sondern von einem Hook beim Session-Start; seine Ausgabe steht
   beim Lesen dieser Datei also schon im Kontext (`.claude\settings.json`,
   Ereignis `SessionStart` — Original in `Kern/Vorlagen/`). **Erkennbar
   ist sie an der ersten Zeile `[SessionStart-Hook]`** — nur der Hook
   erzeugt sie. Steht sie da, ist das Skript gelaufen und wird **für den
   Einstieg** nicht noch einmal gestartet. Die Läufe bei
   `/harness:sichern` bleiben davon unberührt — die gehören **nach** das
   Schreiben, weil das Schreiben die Fehler erzeugt, die das Skript
   findet (`Kern/WORKFLOW.md`, Ablauf von `/harness:sichern`).
   **Rückfallebene:** Fehlt die Zeile, wird das Skript von Hand
   gestartet. Das ist der Normalfall auf einem anderen Rechner oder nach
   einer beschädigten Einstellungsdatei.
   **Sonderfall Erststart** *(seit 2.1.0)*: Meldet das Skript statt der
   Prüfliste, dass der Harness **noch nicht eingerichtet** ist, gilt seine
   Anweisung — dann wird sofort der Ablauf `/harness:einrichten` begonnen
   (`Kern/WORKFLOW.md`) und die Leseordnung hier endet an dieser Stelle.
   Die Punkte 2 bis 4 zeigen in einem frischen Baum ohnehin auf Dateien,
   die es noch nicht gibt.
   Warum gemeldet wird: Stille ist mehrdeutig — ohne Meldung ist „nichts
   gefunden" nicht davon zu unterscheiden, dass gar nichts gelaufen ist.
   Warum überhaupt geprüft wird: Zwischen zwei Sessions ändert jemand
   anders etwas (eine Parallelsession, Isor von Hand, ein `git pull`);
   der letzte Lauf beim Sichern deckt das nicht ab. Ein Fund ist ein
   Befund, kein Auftrag — er wird gemeldet, nicht sofort behoben. Der
   Lauf kostet rund 1 % dessen, was die Punkte 1 bis 4 ohnehin kosten
   (gemessen 2026-08-23).

Die ROADMAP einer Schicht wird erst gelesen, wenn an ihr gearbeitet wird
— nicht bei jedem Start.

## Aufbau des Ordners
Der Harness ist in Schichten geteilt, jede ein eigener Ordner, damit sie
sich als Ganzes herausnehmen lässt: `Kern/` (generisch) · `Uni/`
(studienspezifisch) · `IsorBackup/` (Regeln für den externen Datenbaum) ·
`Projekte/<Name>/` — **je Projekt eine**, `Projekte/` selbst ist nur der
Sammelordner (`Kern/DOC_RULES.md`, Abschnitt 10).
Oben liegen nur diese Datei, `INDEX.md`, `PLAN.md` und `.claude/`.

**Die Wurzel dieses Repos ist der Harness selbst** — keine Weiterleitung,
keine Ebene darüber. Diese Datei lädt von selbst und trägt die Regeln;
deshalb gibt es seit 2.0.0 keinen Notkern mehr und keine zweite
`CLAUDE.md`.

Projekt-Code liegt **nicht** hier, sondern in seinem eigenen Repo, das
über `additionalDirectories` freigegeben wird. Ins Projekt wandert der
Harness nur als Auslieferung (`Kern/VERSIONIERUNG.md`).

## Regeln

- **Vor dem Anlegen oder Ändern eines Dokuments:** `INDEX.md` lesen
  (wem gehört der Inhalt?) und `Kern/DOC_RULES.md` (wie wird geschrieben?).
  Nichts in fremde Dateien schreiben.
- **Session-Ende:** Doku-Pflicht nach `Kern/WORKFLOW.md`.
- **Aktueller Stand, geplantes Verhalten und mögliche Erweiterung** immer
  klar trennen — in Antworten wie in Dokumenten.
- **Isor baut und entscheidet**, Claude erklärt, schärft und schreibt auf
  Zuruf — keine ungefragten Umbauten an der Struktur.
- **Rückfrage an der Weggabelung, Empfehlung im Detail.**
  Gefragt wird, wenn zwei Wege zu unterschiedlicher Arbeit führen — dort
  kostet Raten am meisten. Empfohlen wird bei Detailfragen (Name,
  Ablageort, Formulierung); dort ist ein begründeter Vorschlag schneller
  als eine Wahl.
- **Zeigen statt vorstellen lassen.** Nie „stell dir vor" — stattdessen
  externe Bilder, Diagramme und Zahlen. Einzelheiten und die Regler dazu
  in `Kern/WORKFLOW.md`.
- **Sparsam arbeiten** *(seit 2026-12-21, Versuch bis zum Harness-Update
  im März 2027 — Begründung in `Kern/DECISIONS.md`)*:
  - **Gezielt lesen.** Chroniken (DECISIONS, LOG, LERNLOG, STOERUNGEN)
    nie ganz: Stelle suchen, Abschnitt lesen, beim Anhängen das
    Datei-Ende. Ganz gelesen werden die Leseordnung, die Datei, an der
    gearbeitet wird, und kleine Dateien. Verweist ein Abschnitt weiter,
    wird nachgelesen. Wurde nur ein Teil gelesen, sagt Claude das dazu.
  - **Den Schnitt meldet Isor**, ab etwa 70 bis 75 % Kontext. Claude
    schätzt dann, was vom Baustein offen ist, und schlägt einen
    Schnittpunkt vor. Nach einer Pause von über einer Stunde in einer
    vollen Session weist Claude einmal darauf hin, dass ein Schnitt
    jetzt günstiger ist als Weitermachen.
  - **Agenten für Breites und Mechanisches.** Suchen über viele Dateien
    und Arbeit, die sich in drei Sätzen beauftragen lässt, gehen an
    einen Agenten mit kleinerem Modell. Zwei, drei gezielte Griffe
    macht Claude selbst. Doku-Pflicht, Erklären und Review bleiben in
    der Hauptsession.
  - **Modell.** Die Hauptsession läuft auf Opus mit Aufwand „hoch".
    Fable kommt als Gutachten-Agent für eine einzelne, schwer
    umkehrbare Entscheidung — auf Isors Zuruf oder auf Claudes
    Vorschlag mit Isors Ja. Isor darf jede Session auf Fable starten.
  - **Rückfall.** Meldet Isor, dass Erklärung oder Ergebnis schwächer
    waren, kommt das in die Messreihe (`Kern/VERBRAUCH.md`). Nach zwei
    solchen Einträgen bei Brainstorm/Design läuft dieser Typ wieder auf
    Fable.
- **In freigegebenen Unity-Projekten nie durchsuchen:** `Library/`,
  `Temp/`, `Logs/`, `obj/`, `UserSettings/`. Unity-generiert, enthält
  kein Projektwissen. *(Stand bis 2.0.0 in der Wegweiser-`CLAUDE.md` des
  Unity-Roots; die gibt es nicht mehr, die Regel gilt weiter.)*
- **In freigegebenen Unreal-Projekten nie durchsuchen:** `Binaries/`,
  `Intermediate/`, `Saved/`, `DerivedDataCache/`, `.vs/`.
  Engine-generiert, enthält kein Projektwissen. *(Seit 2026-09-08, mit
  dem Anlegen des Unreal-Repos — `Kern/PFADE.md` → `PROJEKT_UNREAL`.)*
