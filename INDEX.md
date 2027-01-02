# INDEX.md — Landkarte

Ownership: Nur die Landkarte — welche Dokumente existieren und wofür jedes
zuständig ist. Eine Zeile pro Dokument, keine Inhalte.

**Diese Datei wird erzeugt.** Sie kommt aus der `Ownership:`-Zeile jeder
Datei; von Hand geändert wird sie nicht, sondern über
`Kern/Werkzeuge/index_bauen.py`. Geplante, noch nicht gebaute Dokumente
stehen daneben in `index_geplant.txt`.

Der INDEX bleibt bewusst **oben** und wird nicht in eine Schicht
einsortiert: Er ist ein Register über alle Schichten, und ein Register
muss vollständig sein (`Kern/DOC_RULES.md`, Abschnitt 8).

Eine Datei ohne `Ownership:`-Zeile erscheint hier als ⚠ — so setzt sich
die Regel „keine neue Datei ohne INDEX-Eintrag" von selbst durch, statt
erinnert werden zu müssen.

Eine Gruppe führt der Index abweichend, unten mit eigener Tabelle: die
**Befehle**. Sie tragen keine Ownership-Zeile — ihre `description` ist
die Zuständigkeit. Sie stehen hier, weil ein Register vollständig sein
muss (`Kern/DOC_RULES.md`, Abschnitt 8).

## Oben — schichtübergreifend

| Dokument | Zuständigkeit |
|---|---|
| `CLAUDE.md` | Nur das Verhalten von Claude in diesem Projekt und der Einstieg in eine Session. |
| `INDEX.md` | Nur die Landkarte — welche Dokumente existieren und wofür jedes zuständig ist. |
| `PLAN.md` | Was in den nächsten ein bis drei Wochen dran ist, schichtübergreifend — und der Auftrag an die nächste Session. |

## Kern — generisch, wandert in jedes Projekt mit

| Dokument | Zuständigkeit |
|---|---|
| `Kern/ARTIFACT_INDEX.md` | Welche Artifact-Seiten es gibt, woran jede hängt und wer auf sie zeigt. |
| `Kern/ARTIFACT_RULES.md` | Typen, Benennung, Aufbau, Gestaltung, Symbole und Pflege der Artifact-Seiten auf claude.ai. |
| `Kern/ART_RULES.md` | Nur das Verfahren, mit dem Grafik-Assets entstehen — was vor dem Bau feststehen muss, wie der Ablauf aussieht, welche Werkzeuge es gibt, wo Ergebnis und Generator liegen und was gemessen wird. |
| `Kern/ASSESSMENT_RULES.md` | Der Session-Typ „Zeugnis" vollständig — Auslöser, Ablauf, Belegpflicht, Aufbau, Notenskala, Schreibregeln, Ablage. |
| `Kern/Bilder/README.md` | Nur die von Hand gebauten Erklärskizzen des Kerns — was hier liegt, wozu es gehört und woran es hängt. |
| `Kern/CODE_GUIDELINES.md` | Code-Konventionen — Namen, Kommentare und Datei-Header, Architektur, Ordnerstruktur, Tests, das Review-Gate und die Repo-/Git-Regeln des Projekt-Repos. |
| `Kern/DECISIONS.md` | Nur Entscheidungen zum Harness — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Kern/DIAGRAM_RULES.md` | Nur der Umgang mit den skriptgenerierten `.drawio`-Diagrammen — Ablage, Arbeitsteilung, Bedienregeln, Prüfung. |
| `Kern/DOC_RULES.md` | Alle Regeln, die für die .md-Dateien des Harness selbst gelten — Zuständigkeit, Aufbau, Verweise, Verfall, Sprache. |
| `Kern/GDD_RULES.md` | Aufbau und Pflege eines GDD — was hineingehört, wie mit offenen Punkten umgegangen wird, wann aus einem Entwurf feste Absicht wird, in welchem Takt es nachgezogen wird. |
| `Kern/GLOSSARY.md` | Nur die **Kurzform** jedes Begriffs und der Zeiger auf seinen Besitzer. |
| `Kern/KNOWLEDGE_RULES.md` | Schreib- und Ablageregeln für den externen Knowledge-Ordner. |
| `Kern/LERNLOG.md` | Nur das Lern-Log — die laufende Aufzeichnung, was Isor selbst geschafft hat, wo Gerüste oder Hilfe nötig waren und welche Fehlerbilder auftraten — das Rohmaterial, aus dem die Zeugnisse lesen (`ASSESSMENT_RULES.md`). |
| `Kern/LOG.md` | Nur was wann passiert ist — datierte Ereignisse, älteste oben. |
| `Kern/PFADE.md` | Nur die Pfade zu Orten außerhalb dieses Repos — welche Marke wofür steht und wo der Ort auf diesem Rechner liegt. |
| `Kern/ROADMAP.md` | Nur was am Harness als Nächstes gebaut wird. |
| `Kern/STOERUNGEN.md` | Nur Vorfälle, in denen der Harness nicht so gearbeitet hat wie vorgesehen — was passiert ist und welche Regel nicht gegriffen hat. |
| `Kern/VERBRAUCH.md` | Nur die Verbrauchs-Messreihe der Sessions — je Session eine Zeile mit den gemessenen Kontext-Daten der App, als Rohmaterial für das Harness-Update im März 2027. |
| `Kern/VERSIONIERUNG.md` | Alle Nummernsysteme des Projekts — welche Nummer was zählt, wie sie gelesen wird und wo sie steht. |
| `Kern/Vorlagen/README.md` | Nur die Originale, die beim Einrichten eines neuen Projekts nach `.claude\` kopiert werden. |
| `Kern/WORKFLOW.md` | Wie eine Session abläuft — Begriffe, Typ und Modus samt Reglern, Session-Typen, Doku-Pflicht, die Befehle, der Pflegetag und das Session-Ende. |
| `Kern/Zeugnisse/2026-08-11.md` | Nur dieses eine Zeugnis — ein datierter Messpunkt. |
| `Kern/Zeugnisse/2026-08-16.md` | Nur dieses eine Zeugnis — ein datierter Messpunkt. |
| `Kern/Zeugnisse/2026-09-04.md` | Nur dieses eine Zeugnis — ein datierter Messpunkt. |
| `Kern/Zeugnisse/2026-09-30.md` | Nur dieses eine Zeugnis — ein datierter Messpunkt. |
| `Kern/Zeugnisse/2026-10-09.md` | Nur dieses eine Zeugnis — ein datierter Messpunkt. |
| `Kern/_ARCHIV.md` | Nur überholte Einträge der Kern-Schicht. |

## Uni — studienspezifisch, herausnehmbar

| Dokument | Zuständigkeit |
|---|---|
| `Uni/DECISIONS.md` | Nur Entscheidungen zum Studium — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Uni/DOCX_RULES.md` | Nur der Umgang mit den `.docx`-Abgabedateien — Sicherung, Arbeitsteilung, bekannte Fallen, Prüfung. |
| `Uni/LOG.md` | Nur was wann passiert ist — datierte Ereignisse, älteste oben. |
| `Uni/ROADMAP.md` | Nur was für das Studium als Nächstes zu tun ist, semesterübergreifend. |
| `Uni/Semester_2/ASSIGNMENT_AKADEMISCH.md` | Originaltexte der Uni-Aufgabe Arbeiten nach akademischen Standards (S4) als Referenz — unverändert lassen; eigene Planung gehört in die DECISIONS der Schicht. |
| `Uni/Semester_2/ASSIGNMENT_KI_PROTOTYP.md` | Originaltext der Uni-Aufgabe KI Prototyp (K1, K2, K3, S1) als Referenz — unverändert lassen; eigene Planung gehört in die DECISIONS der Schicht. |
| `Uni/Semester_2/ASSIGNMENT_PCG.md` | Originaltext der Uni-Aufgabe PCG (K3, S2, S3) als Referenz — unverändert lassen, eigene Planung gehört in die DECISIONS der Schicht. |
| `Uni/Semester_2/ASSIGNMENT_SIMULATION.md` | Originaltext der Uni-Aufgabe Simulation (K3, S2, S3) als Referenz — unverändert lassen; eigene Planung gehört in die DECISIONS der Schicht. |
| `Uni/Semester_2/ASSIGNMENT_SOFTWAREPLANUNG.md` | Originaltext der Uni-Aufgabe Softwareplanung (K1, S1, S2) als Referenz — unverändert lassen; eigene Planung gehört in die DECISIONS der Schicht. |
| `Uni/Semester_2/ASSIGNMENT_THREADING.md` | Originaltext der Uni-Aufgabe Threadoptimierung (K2, K3, S3) als Referenz — unverändert lassen; eigene Planung gehört in die DECISIONS der Schicht. |
| `Uni/Semester_2/ASSIGNMENT_TOOL.md` | Originaltext der Uni-Aufgabe Engine-Tool (K2, S1) als Referenz — unverändert lassen; eigene Planung gehört in die DECISIONS der Schicht. |
| `Uni/Semester_3/ASSIGNMENT_GAME_PITCH.md` | Originaltext der Uni-Aufgabe Game Pitch (S1, K2, K3, K4) als Referenz — unverändert lassen; eigene Planung gehört in die DECISIONS der Schicht. |
| `Uni/Semester_3/STUNDENPLAN.md` | Nur die Unterrichtsblöcke, Abgabe-, Präsentations- und Betreuungstermine des Moduls 5-101 (Games Programming, deutscher Track `5FSC0XD101_P 0926de`) — aus Isors Canvas-Export vom 2026-09-06, die Abgabetermine aus Isors Canvas-Kursübersicht vom 2026-09-14, die Game-Jam-Termine aus Isors OCE-Gespräch vom 2026-10-01. |
| `Uni/Semester_3/VORJAHR_AUFGABEN.md` | Nur die Aufgabentexte des Moduls 5-101, wie sie der um ein Semester höhere Jahrgang bekommen hat — von Isor am 2026-09-06 eingebracht, am 2026-09-07 in der Moduleinführung als inhaltlich identisch mit den Aufgaben von Isors Jahrgang bestätigt. |
| `Uni/_ARCHIV.md` | Nur überholte Einträge der Uni-Schicht. |

## IsorBackup — Regeln für den externen Datenbaum

| Dokument | Zuständigkeit |
|---|---|
| `IsorBackup/ASSET_KATALOG.md` | Nur das Verzeichnis der wiederverwendbaren Fremd-, KI- und Eigen-Assets — was es gibt, wie es aussieht, was man damit darf und wo es schon steckt. |
| `IsorBackup/DECISIONS.md` | Nur Entscheidungen zum Datenbaum (`Kern/PFADE.md` → `DATENBAUM`) — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `IsorBackup/LOG.md` | (geplant) Chronik des Datenbaums — fällig, sobald der erste Aufräum-Durchgang läuft |
| `IsorBackup/ROADMAP.md` | Nur die offenen Aufräum-Punkte des Datenbaums (`Kern/PFADE.md` → `DATENBAUM`). |
| `IsorBackup/RULES.md` | Baum, Ablageregeln, Benennung und Asset-Library für den Datenbaum (`Kern/PFADE.md` → `DATENBAUM`). |
| `IsorBackup/_ARCHIV.md` | (geplant) Überholte Einträge der IsorBackup-Schicht — DECISIONS.md verweist bereits darauf |

## Projekte

| Dokument | Zuständigkeit |
|---|---|
| `Projekte/GameJam_S3_2026/DECISIONS.md` | Nur Entscheidungen zu Isors Teil am Game Jam Semester 3 (Team-Projekt, 08.–15.10.2026) — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/GameJam_S3_2026/LOG.md` | Nur was wann passiert ist — datierte Ereignisse, älteste oben. |
| `Projekte/GameJam_S3_2026/ROADMAP.md` | Nur was an Isors Teil des Game Jams als Nächstes gebaut wird — Bausteine und offene Absprachen mit dem Team. |
| `Projekte/Isor_Tower/ALTSTAND.md` | Nur was am Ende von Semester 2 dastand und was dabei auffiel — die Befunde, die bei einer Übernahme-Entscheidung zählen. |
| `Projekte/Isor_Tower/DECISIONS/Audio.md` | Nur Entscheidungen zu Audio — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Isor_Tower/DECISIONS/Entities.md` | Nur Entscheidungen zu Entities und KI — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Isor_Tower/DECISIONS/Gras.md` | Nur Entscheidungen zu Gras und Instancing — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Isor_Tower/DECISIONS/Multiplayer.md` | Nur Entscheidungen zu Multiplayer, Netzwerk und der daraus folgenden Datentrennung — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Isor_Tower/DECISIONS/Platzierung.md` | Nur Entscheidungen zu Platzierung — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Isor_Tower/DECISIONS/Player.md` | Nur Entscheidungen zur Spielerfigur und ihrer Steuerung — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Isor_Tower/DECISIONS/Terrain_Mesh.md` | Nur Entscheidungen zu Terrain und Mesh — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Isor_Tower/DECISIONS/UI.md` | Nur Entscheidungen zu UI, Menüs und HUD — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Isor_Tower/DECISIONS/Welt.md` | Nur Entscheidungen zu Welt, Szene und Interaktion — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Isor_Tower/GDD.md` | Design-Absicht des Spiels — was es sein soll, nicht wie es gebaut wird. |
| `Projekte/Isor_Tower/LOG.md` | Nur was wann passiert ist — datierte Ereignisse, älteste oben. |
| `Projekte/Isor_Tower/PREFAB_STATUS.md` | Nur der Prüfstand jedes Prefabs — welche schon durchgesehen sind und was dabei auffiel. |
| `Projekte/Isor_Tower/ROADMAP.md` | Nur was am Projekt als Nächstes gebaut wird. |
| `Projekte/Isor_Tower/SYSTEME.md` | Nur die erzeugte Systemliste — welche System-Ordner es unter `Assets/Scripts/` gibt (plus `Assets/Editor/`), wie viele Skripte jeder trägt und wozu er da ist. |
| `Projekte/Isor_Tower/TDD.md` | Nur das Markdown-Manuskript des TDD — die führende Quelle, aus der `Kern/Werkzeuge/abgabe_bauen.py` die .docx-Abgabefassung baut. |
| `Projekte/Isor_Tower/TDD_NOTES.md` | Nur Rohmaterial für das Technical Design Document von Isor's Tower — geprüfte Fakten, Zahlen und Formeln aus der Projektarbeit. |
| `Projekte/Isor_Tower/_ARCHIV.md` | Nur überholte Einträge der Projekt-Schicht Isor's Tower — jeder Eintrag nennt, wodurch er abgelöst wurde. |
| `Projekte/Its_DOT/DECISIONS.md` | Nur Entscheidungen zum Koop-Spiel It's Dungeon Outbreak Time (Kürzel It's D.O.T; Harness-Schicht Its_DOT; seit dem 2026-10-20 privates Projekt ohne Termin, nicht mehr das Semester-Spiel des Moduls 5FSC0XD101_P) — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Its_DOT/GDD.md` | Design-Absicht des Spiels „It's Dungeon Outbreak Time" (Harness-Schicht Its_DOT) — was es sein soll, nicht wie es gebaut wird — und zugleich das Markdown-Manuskript, aus dem `Kern/Werkzeuge/abgabe_bauen.py` die .docx-Abgabefassung baut (Formatvorlage und Titelteil im Datenbaum, `Kern/PFADE.md` → `DATENBAUM`; den Umgang mit der .docx regelt `Uni/DOCX_RULES.md`). |
| `Projekte/Its_DOT/LOG.md` | Nur was wann passiert ist — datierte Ereignisse, älteste oben. |
| `Projekte/Its_DOT/MINI_GDD.md` | Nur das Markdown-Manuskript des Mini-GDD von It's D.O.T (am 2026-10-09 unter dem damaligen Arbeitstitel „Isor's Outbreak" verschickt) — die Kurzfassung für die Freigabe durch die Dozentin, aus der `Kern/Werkzeuge/abgabe_bauen.py` die .docx-Fassung baut (PDF-Export von Hand, Versand per Discord). |
| `Projekte/Its_DOT/ROADMAP.md` | Nur was an It's Dungeon Outbreak Time (Kürzel It's D.O.T; Harness-Schicht Its_DOT) als Nächstes designt oder gebaut wird — Aufgaben und Verweise auf offene Fragen. |
| `Projekte/Lane_Defender/ABGABE_NOTIZEN.md` | Nur das Roh-Material für die Abgabe-Doku von Lane Defender — je Meilenstein Zeiten, Gebautes und Begründungen, festgehalten direkt nach dem Baustein. |
| `Projekte/Lane_Defender/DECISIONS.md` | Nur Entscheidungen zum C++-Konsolenprojekt Lane Defender (früherer Arbeitstitel: Grid Defense) — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Lane_Defender/LOG.md` | Nur was wann passiert ist — datierte Ereignisse und die Kurs-Einträge des Lernens am Projekt, älteste oben. |
| `Projekte/Lane_Defender/ROADMAP.md` | Nur was an Lane Defender als Nächstes gelernt oder gebaut wird — Lern-Vorlauf, Meilensteine, Ausbauten, offene Aufgaben. |
| `Projekte/Lane_Defender/ZEITPLAN.md` | Nur die Dreispalten-Zeitplantabelle des C++-Konsolenprojekts — Meilensteine, geschätzte Dauer, tatsächlich gebrauchte Dauer. |
| `Projekte/Model_Viewer/ABGABE_NOTIZEN.md` | Nur das Roh-Material für die Abgabe-Doku des 3D-Model-Viewers — je Baustein Zeiten, Gebautes und Begründungen, festgehalten direkt nach dem Baustein. |
| `Projekte/Model_Viewer/DECISIONS.md` | Nur Entscheidungen zum 3D-Model-Viewer (Uni-Aufgabe 2, Modul 5-101) — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Model_Viewer/LOG.md` | Nur was wann passiert ist — datierte Ereignisse, älteste oben. |
| `Projekte/Model_Viewer/ROADMAP.md` | Nur was am 3D-Model-Viewer als Nächstes gebaut wird — Bausteine und offene Aufgaben. |
| `Projekte/Pathmakers_TD/ABGABE_NOTIZEN.md` | Nur das Roh-Material für die Abgabe-Doku des Spieleprototyps von Pathmakers TD — je Baustein Zeiten, Gebautes und Erkenntnisse, festgehalten direkt nach dem Baustein. |
| `Projekte/Pathmakers_TD/ALPHA_PRUEFLISTE.md` | Nur die Prüfpunkte, die Isor im Durchgang durch `_HARNESS_Pathmakers_Architektur_Pruefung.md` auf den Test vor der Alpha-Freigabe vertagt hat — je Punkt, was zu prüfen ist und woran man das Ergebnis erkennt. |
| `Projekte/Pathmakers_TD/ASSETS.md` | Nur die Asset-Quellliste des Unity-Projekts (`Kern/PFADE.md` → `PROJEKT_PATHMAKERS`) — welche Fremd- und Eigen-Assets im Spiel stecken, woher sie kommen und unter welcher Lizenz: das Rohmaterial für das Quellenverzeichnis des GDD. |
| `Projekte/Pathmakers_TD/DECISIONS.md` | Nur Entscheidungen zum Spielkonzept Pathmakers TD (Arbeitstitel; Weg-Bau-Tower-Defense, seit dem 2026-10-20 das Semester-Spiel des Moduls 5FSC0XD101_P) — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Pathmakers_TD/ERKENNTNIS.md` | Das Erkenntnis-Dokument der Spieleprototyp-Abgabe (Modul 5FSC0XD101_P, Abgabe 27.11.2026) — ursprüngliche Idee und Prototyp-Erkenntnisse, als Markdown-Manuskript, aus dem `Kern/Werkzeuge/abgabe_bauen.py` die .docx-Abgabefassung baut (Formatvorlage und Titelteil im Datenbaum, `Kern/PFADE.md` → `DATENBAUM`; den Umgang mit der .docx regelt `Uni/DOCX_RULES.md`). |
| `Projekte/Pathmakers_TD/GDD.md` | Design-Absicht des Spiels Pathmakers TD (Arbeitstitel) — was es sein soll, nicht wie es gebaut wird — und zugleich das Markdown-Manuskript, aus dem `Kern/Werkzeuge/abgabe_bauen.py` die .docx-Abgabefassung baut (Formatvorlage und Titelteil im Datenbaum, `Kern/PFADE.md` → `DATENBAUM`; den Umgang mit der .docx regelt `Uni/DOCX_RULES.md`). |
| `Projekte/Pathmakers_TD/LOG.md` | Nur was wann passiert ist — datierte Ereignisse, älteste oben. |
| `Projekte/Pathmakers_TD/REFACTOR_LOG.md` | Nur das Protokoll der Prototyp-Refactor-Runde (gestartet 2026-11-19) — die Rundenregeln und je Skript die Befunde, die Entscheidung dazu und was geändert wurde: das Rohmaterial für die Fragerunde am Rundenende. |
| `Projekte/Pathmakers_TD/ROADMAP.md` | Nur was an Pathmakers TD als Nächstes designt oder gebaut wird — Aufgaben und Verweise auf offene Fragen. |
| `Projekte/Pathmakers_TD/SYSTEME.md` | Nur die erzeugten Listen — System-Ordner unter `Assets/Scripts/` (plus `Assets/Editor/`), die oberste Assets-Ebene und die Wurzel-Objekte jeder Szene. |
| `Projekte/Python_Lesen/DECISIONS.md` | Nur Entscheidungen zum Python-Lesekurs — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Python_Lesen/LOG.md` | Nur was wann passiert ist — datierte Ereignisse und die Einheiten-Einträge des Kurses, älteste oben. |
| `Projekte/Python_Lesen/ROADMAP.md` | Nur was im Python-Lesekurs als Nächstes drankommt — der Themenplan in Blöcken und die offenen Kurs-Aufgaben. |
| `Projekte/Streamwerk/DECISIONS.md` | Nur Entscheidungen zu Streamwerk, dem eigenen Stream-System (C#-Zentrale plus Browser-Anzeigen) — was entschieden wurde, warum, und welche Alternativen verworfen wurden. |
| `Projekte/Streamwerk/LEITPLANKEN.md` | Nur die Regeln, an denen jeder Streamwerk-Baustein geprüft wird — was Twitchs Entwickler-Vertrag für dieses Programm verlangt, Isors eigene Grundsätze dazu, und die Fertig-Linie. |
| `Projekte/Streamwerk/LOG.md` | Nur was wann passiert ist — datierte Ereignisse, älteste oben. |
| `Projekte/Streamwerk/ROADMAP.md` | Nur was an Streamwerk als Nächstes gebaut wird — Bausteine und offene Aufgaben am Code. |

## Temporär — eine Datei je Durchgang, danach ins Archiv

| Dokument | Zuständigkeit |
|---|---|
| `_HARNESS_Pathmakers_Architektur_Pruefung.md` | Nur die Befunde der unabhängigen Architektur-Prüfung vom 2026-12-30 über Code, Szenen und Prefabs von Pathmakers TD. |
| `_HARNESS_Pathmakers_Gutachten.md` | Nur die Befunde des neutralen Gutachtens vom 2026-12-27 über den Code von Pathmakers TD — temporäre Befundliste, bis jeder Punkt entschieden ist und als Aufgabe in `Projekte/Pathmakers_TD/ROADMAP.md` steht oder verworfen wurde. |
| `_HARNESS_Pathmakers_Gutachten_2027-01-01.md` | Nur die Befunde des zweiten neutralen Gutachtens vom 2027-01-01 über den Code von Pathmakers TD — temporäre Befundliste, bis jeder Punkt entschieden ist. |
| `_HARNESS_Streamwerk_Gutachten.md` | Nur die Befunde des neutralen Gutachtens vom 2026-12-23 über den Streamwerk-Code — temporäre Befundliste, bis jeder Punkt entschieden ist und als Aufgabe in `Projekte/Streamwerk/ROADMAP.md` steht oder verworfen wurde. |

## Werkzeuge — erzeugen und pflegen die Dateien oben

| Skript | Zweck |
|---|---|
| `IsorBackup/Werkzeuge/sichern.ps1` | sichern.ps1 — wöchentliche Sicherung auf die externe Platte. |
| `Kern/Werkzeuge/abgabe_bauen.py` | Erzeugt eine .docx-Abgabefassung aus einem Markdown-Manuskript. |
| `Kern/Werkzeuge/ausliefern.py` | Packt eine Auslieferung des Kerns nach der Packliste in Kern/VERSIONIERUNG.md. |
| `Kern/Werkzeuge/index_bauen.py` | Erzeugt INDEX.md aus den Ownership-Zeilen der Harness-Dateien. |
| `Kern/Werkzeuge/pruefen.py` | Prüft die Harness-Dateien gegen die Regeln, die sich mechanisch prüfen lassen. |
| `Projekte/Isor_Tower/Werkzeuge/prefab_status.py` | Erzeugt PREFAB_STATUS.md aus den tatsächlich vorhandenen .prefab-Dateien. |
| `Projekte/Isor_Tower/Werkzeuge/systeme.py` | Erzeugt SYSTEME.md aus den Script-Ordnern des Unity-Projekts. |
| `Projekte/Isor_Tower/Werkzeuge/szene_pruefen.py` | Liest eine Unity-Szene samt UI-Prefabs und meldet Aufbau, Werte und Verdrahtung. |
| `Projekte/Pathmakers_TD/Werkzeuge/systeme.py` | Erzeugt SYSTEME.md aus dem Unity-Projekt von Pathmakers TD. |

## Befehle — Auslöser, Ablauf in `Kern/WORKFLOW.md`

Original in `Kern/Befehle/`, Arbeitskopie in `.claude\commands\harness\` — geändert wird das Original, dann kopiert.

| Befehl | Tut |
|---|---|
| `/harness:einrichten` | Harness in einem neuen Projekt einrichten — Pfade abfragen, Arbeitskopien anlegen |
| `/harness:ende` | Session abschließen — sichern, Baustein prüfen, Commit-Vorschlag |
| `/harness:sichern` | Doku-Pflicht des laufenden Abschnitts abarbeiten, Session läuft weiter |
| `/harness:sonntag` | Pflegetag — Artifact-Durchsicht, unabhängig vom Session-Typ |
| `/harness:wechsel` | Abschnitt beenden und auf einen anderen Session-Typ umstellen |
| `/harness:zeugnis` | Standortbestimmung zu einem festen Datum — Session-Typ „Zeugnis" |
