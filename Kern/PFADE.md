# PFADE.md — Orte außerhalb des Harness

Ownership: Nur die Pfade zu Orten außerhalb dieses Repos — welche Marke
wofür steht und wo der Ort auf diesem Rechner liegt. **Diese Datei ist
der einzige Besitzer eines absoluten Pfads.** Was dort inhaltlich gilt,
besitzen die Regeldateien: der Datenbaum `IsorBackup/RULES.md`, das
Wissensarchiv `Kern/KNOWLEDGE_RULES.md`, die Auslieferung
`Kern/VERSIONIERUNG.md`.
Format: eine Tabellenzeile je Marke, `| \`MARKE\` | \`Pfad\` | Zweck |`.
Die Marke steht in Großbuchstaben, der Pfad in Backticks — daran erkennen
die Werkzeuge die Zeile.

Warum es diese Datei gibt: Ein absoluter Pfad ist eine Information wie
jede andere und hatte bis 2.0.0 keinen Besitzer. Er stand an sieben
Stellen in Regeldateien verstreut, die alle in die Auslieferung wandern —
wer den Harness in ein neues Projekt kopierte, bekam Isors Ordner
vorgesetzt. Schlimmer als der offensichtliche Fall (Ordner gibt es nicht,
laute Fehlermeldung) ist der stille: Liegen zwei Harness-Ordner auf
demselben Rechner, findet der Pfad **eine** Datei — nur die falsche.

**Der Harness selbst steht hier nicht.** Er kennt sich: Innerhalb des
Repos wird relativ verwiesen (`Kern/WORKFLOW.md`), und wo ein Werkzeug den
Stamm braucht, liefert Claude Code ihn als `${CLAUDE_PROJECT_DIR}`
(`.claude\settings.json`). Eine Marke dafür wäre eine dritte Schreibweise
für dieselbe Sache.

## Die Pfade

| Marke | Pfad | Zweck |
|---|---|---|
| `DATENBAUM` | `C:\IsorBackup\` | Fester Ablagebaum für alles, was kein Repo ist — Uni-Material, Assets, Vorlagen, Auslieferungen, Archiv. Regeln: `IsorBackup/RULES.md`. |
| `KNOWLEDGE` | `C:\Repos Isor\Knowledge\` | Externes Wissensarchiv, eigenes Repo, projektübergreifend. Regeln: `Kern/KNOWLEDGE_RULES.md`. |
| `PROJEKT` | `C:\Repos Isor\Isor-Tower-ProtoTyp-2026\` | Das Unity-Repo des Towers aus Semester 2 — Altstand, ruht seit der Stack-Entscheidung (`Uni/DECISIONS.md` → „2026-09-07 — Engine- und Sprachfokus"). Wird über `additionalDirectories` freigegeben, liegt nie im Harness. |
| `PROJEKT_UNREAL` | `C:\Repos Isor\Isor-Tower-Unreal\` | Das Unreal-Repo des Towers — Hauptproduktion seit der Stack-Entscheidung; angelegt am 2026-09-08, das Unreal-Projekt selbst folgt mit der Engine-Installation. |
| `PROJEKT_LANE_DEFENDER` | `C:\Repos Isor\Lane-Defender\` | Das C++-Konsolenprojekt des Moduls 5FSC0XD101_P (`Projekte/Lane_Defender/`); angelegt am 2026-09-08, das VS-Projekt legt Isor beim L1-Setup an. Bei mehreren Projekten je eine Zeile mit eigener Marke. |
| `PROJEKT_MODEL_VIEWER` | `C:\Repos Isor\Model-Viewer\` | Das OpenGL-Projekt 3D-Model-Viewer des Moduls 5FSC0XD101_P (`Projekte/Model_Viewer/`); angelegt am 2026-10-04 mit Baustein V0. Bibliotheken liegen als Dateien unter `Libraries\` mit im Repo. |
| `PROJEKT_GAMEJAM` | `C:\Repos Isor\GameJam_S3_2026\` | Das Team-Repo des Game Jams Semester 3 (`Projekte/GameJam_S3_2026/`), Unity/C#; drei Programmierer, Isors Skripte unter `Assets/Scripts/`. Angelegt vom Team, als Schicht geführt seit dem 2026-10-10. |
| `PROJEKT_ITS_DOT` | `C:\Repos Isor\Its-DOT\` | Das Unity-Repo von It's Dungeon Outbreak Time (`Projekte/Its_DOT/`), Unity 6.3 LTS, Unity-Projekt `ItsDOT`; angelegt am 2026-10-17. Privates Projekt, ruht seit der Konzept-Wahl (`Uni/DECISIONS.md` → „2026-10-20 — Semester-Spiel: Pathmakers TD; It's D.O.T wird privates Projekt"). |
| `PROJEKT_PATHMAKERS` | `C:\Repos Isor\Pathmakers-TD\` | Das Unity-Repo des Semester-Spiels Pathmakers TD (`Projekte/Pathmakers_TD/`), Unity 6.3 mit URP, Unity-Projekt `PathmakersTD`; angelegt am 2026-10-20. |
| `PROJEKT_PATHMAKERS_KI` | `C:\Repos Isor\Pathmakers-TD-KI\` | Die KI-Spielwiese von Pathmakers TD: Kopie des Unity-Repos vom 2026-12-27 (Stand Update V 0.0021), Unity-Projekt `PathmakersTD-KI`, seit dem 2026-12-27 auf Unity 6.7 LTS (das Original bleibt auf 6.3). Hier schreibt die KI den Code, Isor führt Regie (`Projekte/Pathmakers_TD/DECISIONS.md` → „2026-12-27 — KI-Spielwiese: zweites Repo, Isor als Direktor"). Eigenes privates GitHub-Repo, nie die Abgabe. |
| `PROJEKT_STREAMWERK` | `C:\Repos Isor\Streamwerk\` | Das Repo von Streamwerk (`Projekte/Streamwerk/`), dem eigenen Stream-System: C#-Zentrale (.NET 9) unter `src\`, Browser-Anzeigen unter `overlay\`; angelegt am 2026-12-22, privat auf GitHub. |

## Regeln

- **Kein absoluter Pfad außerhalb dieser Datei.** Regeldateien nennen die
  Marke und verweisen hierher: „im Datenbaum unter `05_Werkzeuge\`
  (`Kern/PFADE.md` → `DATENBAUM`)". Geprüft von `pruefen.py`, Prüfung 7.
- **Ausgenommen sind die Chroniken** — `LOG.md`, `DECISIONS.md`,
  `STOERUNGEN.md`, `_ARCHIV.md` und die Zeugnisse. Sie beschreiben den
  Stand von damals, und was geschrieben ist, bleibt (`DOC_RULES.md`,
  Abschnitt 6). Ein Pfad dort ist ein Tatsachenbericht, keine Anweisung.
- **Beim Umzug wird hier geändert, sonst nirgends.** Das ist der ganze
  Zweck: eine Zeile statt einer Suche über den Bestand.
- **Ausgefüllt wird beim Einrichten**, durch `/harness:einrichten`. In
  einer frisch ausgepackten Auslieferung steht in der Pfad-Spalte
  `(nicht eingerichtet)`; der Befehl fragt die Werte ab und trägt sie ein.
- **Ein Pfad endet auf einen Backslash**, damit beim Zusammensetzen keine
  Zweifel entstehen.
