# DECISIONS.md — Entscheidungen Datenablage

Ownership: Nur Entscheidungen zum Datenbaum (`Kern/PFADE.md` →
`DATENBAUM`) — was
entschieden wurde, warum, und welche Alternativen verworfen wurden. Kein
Plan (das ist `ROADMAP.md` dieser Schicht), keine ausformulierte Regel
(die steht in `RULES.md`; hier steht nur, warum sie gilt).
Format: `## JJJJ-MM-TT — Titel` mit **Was** / **Warum** / **Verworfen**,
je ein bis zwei Zeilen. **Älteste oben**, wie in einer Chronik.

Überholte Einträge wandern nach `_ARCHIV.md` der Schicht, mit Angabe,
wodurch sie abgelöst wurden.

Gilt eine Begründung weiter und ist nur ihre Ausführung überholt, bleibt
der Eintrag stehen und bekommt eine Zeile **Fortgeführt am `<Datum>`**
mit Zeiger auf die geltende Fassung — dann geht die Herleitung nicht ins
Archiv verloren.


## 2026-08-06 — Datenbaum direkt auf `C:\`, nicht unter `C:\Users\`
Was: `C:\IsorBackup\` liegt auf der Laufwerkswurzel.
Warum: Zwei Gründe. OneDrive kann nur den OneDrive-Ordner und umgeleitete
Benutzerordner (Desktop, Dokumente, Bilder) erfassen — was hier liegt,
ist für OneDrive **strukturell unerreichbar** und wird nicht ungefragt
hochgeladen. Dazu kurze Pfade: Windows bricht bei 260 Zeichen ab, und
Unity-Projekte werden tief.
Verworfen: Ablage unter `C:\Users\<Name>\`, der Windows-Normalfall.

## 2026-08-06 — `Repos Isor` behält seinen Namen
Was: Der Repo-Ordner heißt weiter `C:\Repos Isor` — **kein** Umbenennen
nach `IsorRepos`, obwohl das besser zum Namensschema passen würde.
Warum: Umbenennen löst die Verknüpfungen in GitHub Desktop, ohne dass ein
Nutzen dem gegenübersteht. Der Name enthält ein Leerzeichen und verstößt
damit gegen Regel 5 in `RULES.md` — das ist eine bewusst hingenommene
Ausnahme, keine Nachlässigkeit.
Verworfen: Umbenennen nach `IsorRepos`. Der Plan stand am 2026-08-06 noch
im Kopf des `README.md` und wurde am selben Tag verworfen, die Kopfzeile
aber nicht nachgezogen — der Widerspruch stand bis 2026-08-22 in der
Datei (Befund G-a der Überholung).

## 2026-08-22 — Die Regeln ziehen in den Harness
Was: `RULES.md`, `ROADMAP.md` und diese Datei liegen in der
Harness-Schicht `IsorBackup/`. In `C:\IsorBackup\README.md` bleibt nur
ein Wegweiser.
Warum: `C:\IsorBackup` ist kein Git-Repo — der Regeltext hatte dort keine
Versionsgeschichte. Dazu enthielt das README vier Sorten Information in
einer Datei: Regeln, eine ROADMAP („Offene Punkte"), eine Entscheidung
(„Bewusst verworfen") und ein Verzeichnis (den Ordnerbaum). Nach der
Ownership-Regel sind das drei Dateien plus Wegweiser.
Verworfen: Das README als Ganzes im Datenbaum lassen — bequemer beim
Nachschlagen vor Ort, aber ohne Historie und weiter viersortig.

## 2026-10-23 — Neuer Hauptast `06_Stream` für Stream- und Steuer-Unterlagen
Was: Der Datenbaum bekommt `06_Stream\` für den Stream-Aufbau (Setup,
Gewerbe, Steuer, Einnahmen); Arbeitsdokument ist `STREAMLOG.md` dort.
Warum: Diese Unterlagen dürfen nie auf GitHub — der Datenbaum ist lokal,
wird extern gesichert und nimmt auf, was nicht Code in einem Repo ist.
Entschieden von Isor, Brainstorm-Session „Lebensplanung Stream".
Verworfen: Eigenes lokales Repo ohne Remote (Historie, aber ein vierter
Pflegefall) und ein gitignorierter Ordner im Harness-Repo (Leak-Risiko
bei Git-Fehlgriffen; INDEX und `pruefen.py` sähen Dateien, die nur auf
einem Rechner existieren).

## 2026-12-29 — Asset-Library nach Art statt nach Herkunft, mit Katalog
Was: `03_AssetLibrary\` ist oben nach Art sortiert (Figuren, Umgebung,
Texturen, Effekte, Audio, Eigene), die Lizenz steht als Kürzel am
Paketnamen. Was vorhanden ist, führt `ASSET_KATALOG.md` dieser Schicht;
jeder Download wird sofort einsortiert und eingetragen (`RULES.md` →
„Asset-Library").
Warum: Gesucht wird beim Bauen „eine Figur", nicht „etwas mit CC0". Isor
wollte beides sehen, Art und Lizenz, und dass der Harness selbst
nachschlagen kann, was zum aktuellen Spiel passt. Der Katalog liegt im
Harness, weil der Datenbaum keine Versionsgeschichte hat.
Verworfen: Oben nach Lizenz sortieren (dieselbe Art läge an mehreren
Stellen) · Store-Pakete mit in die Library kopieren (rund 3 GB, über das
Konto neu ladbar).
