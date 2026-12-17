# DOCX_RULES.md — Regeln für das Arbeiten an Word-Dokumenten

Ownership: Nur der Umgang mit den `.docx`-Abgabedateien — Sicherung,
Arbeitsteilung, bekannte Fallen, Prüfung. Der *Text* des TDD gehört
nicht hierher, sondern in `Projekte/Isor_Tower/TDD.md` — seit 2026-08-25
die führende Quelle. Aufgaben stehen in `Uni/ROADMAP.md`, Ereignisse in
`Uni/LOG.md`, Begründungen in `Uni/DECISIONS.md`.

Entstanden aus dem Praxisbetrieb 2026-08-07 bis 2026-08-11 am TDD. Claude
schreibt Änderungen direkt in die Datei (DECISIONS 2026-08-07), und zwar über
das entpackte `word/document.xml` — nicht über Word.

## Welche Datei

- **Arbeitsdatei ist ausschließlich**
  `01_Uni\Semester_2\Arbeitsdateien\TDD Softwareplanung.docx`
  (`Kern/PFADE.md` → `DATENBAUM`).
  Nur diese anfassen; Sicherungen unter `Arbeitsdateien\Sicherung\`.
- **Seit 2026-08-25 führt das Markdown (E61b):** Der *Text* lebt in
  `Projekte/Isor_Tower/TDD.md`; die `.docx` ist die daraus erzeugte
  Abgabefassung und keine Quelle mehr. Textänderungen gehören
  ausschließlich ins Manuskript — wer direkt in die `.docx` schreibt,
  erzeugt eine Gabelung, die der nächste Bau überschreibt. Gebaut wird
  mit `Kern/Werkzeuge/abgabe_bauen.py` (Aufruf im Docstring; Quelle ist
  das Manuskript, Formatvorlage `TDD Formatvorlage.docx`, Titelteil
  `TDD Titelteil.docx`, Bildordner `Arbeitsdateien`). **Layout-Rollen:**
  Titelblatt, Erklärungen und die Verzeichnis-Felder leben im
  Titelteil, die Styles in der Formatvorlage — Layout-Änderungen
  gehören dorthin, nie ins Manuskript. Nach jedem Bau: in Word öffnen,
  `Strg+A` und `F9`, dann die Prüfung unten. Die abgegebene Fassung vom
  21.08. bleibt liegen, bis der nächste Textstand gebaut wird.
- **Was wohin gehört**, steht in der Packliste
  `Arbeitsdateien\Abgabe_Packliste.txt` — die ROADMAP sagt *wann*, die
  Packliste sagt *was wohin*.

## Vor jedem Eingriff
1. **Sicherung anlegen**, mit Zeitstempel und Zweck im Namen:
   `Arbeitsdateien\Sicherung\TDD Softwareplanung_JJJJ-MM-TT_HHMM_vor-Fazit.docx`
2. **Prüfen, ob Word die Datei offen hat** — eine Datei `~$…docx` im Ordner
   bedeutet: abbrechen. Word schreibt beim Speichern über alles hinweg.
3. **Immer vom Original ausgehen.** Bei einem Fehlversuch nicht auf dem
   halbfertigen Stand weiterbauen, sondern neu entpacken und die Schritte
   erneut laufen lassen. Deshalb gehört jeder Eingriff in ein Skript, nicht
   in eine Folge von Handgriffen.

## Arbeitsteilung
- **Claude:** Text, Struktur, Tabelleninhalte, Quellenangaben, Felder. Alles,
  was sich als Regel formulieren lässt.
- **Isor:** Layout. Seitenumbrüche, Zeilenabstände, Bildgrößen, Abschnitts-
  wechsel, Seitennummerierung. Das braucht Augenmaß und ist in Word ein Klick,
  per XML dagegen ein Ratespiel mit Renderdurchlauf.
- **Word selbst:** Verzeichnisse und Feldwerte. Claude setzt das Feldgerüst,
  Word füllt es bei `Strg+A`, `F9`.

## Fallen beim Suchen und Ersetzen

Die sechs dokumentierten Fallen stehen im Wissensarchiv unter
`Werkzeuge\word-xml-fallen.md` (`Kern/PFADE.md` → `KNOWLEDGE`).
Sie gelten für jedes Word-Dokument, nicht nur für die Abgabe — deshalb
liegen sie dort und nicht hier. **Vor jedem größeren Eingriff einmal
durchlesen.**

## Werkzeuge

- **docx-Skill** (im Harness vorhanden, im August benutzt): `validate.py`
  prüft ein gepacktes Dokument gründlicher als ein bloßer XML-Parse —
  **Prüfschritt 4 unten läuft darüber**. `soffice.py` wandelt nach PDF,
  wenn Word nicht zur Verfügung steht.
  **Zwei bekannte Grenzen unter Windows (belegt 2026-08-25):** Medien,
  die per Override statt Extension-Default deklariert sind — so baut
  sie Pandoc —, meldet `validate.py` fälschlich als Fehler (88
  Fehlalarme bei einer korrekten Datei); und beim Lesen von
  `document.xml` kann ein `charmap`-Fehler auftreten, weil das Skript
  ohne UTF-8-Angabe liest. Ein roter `validate.py`-Lauf ist deshalb
  ein Anlass zum Nachsehen, kein Urteil — das Urteil bleibt beim
  Sichttest (Prüfschritte 1 und 2).
- **Word selbst** bleibt für Feldwerte und Verzeichnisse zuständig
  (`Strg+A`, `F9`) und für den PDF-Export mit aktualisierten Feldern.
- **Word per Skript (pywin32)** nur nach drei Regeln, seit dem
  Hänger vom 2026-12-17 (`Kern/STOERUNGEN.md`):
  1. Eigenes Word starten (`DispatchEx`, nicht `Dispatch`). Sonst
     hängt sich das Skript an ein offenes Word an und schließt es
     am Ende mit.
  2. Dokument und Word im `finally` schließen, auch nach einem Fehler.
     Ein liegengebliebenes unsichtbares Word sperrt die Datei.
  3. Hängt ein Lauf trotzdem, erst nur die eigenen unsichtbaren
     Word-Prozesse beenden, dann eine **Kopie unter neuem Namen**
     bearbeiten. Word merkt sich einen Absturz für den Pfad, derselbe
     Pfad hängt danach weiter.

  Vorbild ist `mit_titelteil_mergen` in `Kern/Werkzeuge/abgabe_bauen.py`,
  das Fachwissen dazu steht im Wissensarchiv unter
  `Werkzeuge\word-per-skript-steuern.md` (`Kern/PFADE.md` → `KNOWLEDGE`).
- **Handarbeit am entpackten XML** bleibt nötig, wo gezielt in
  bestehenden Text eingegriffen wird — dafür gibt es kein Werkzeug.
- **Nur lesen, nichts ändern:** Ein `.docx` lässt sich per Python in
  reinen Text wandeln — `zipfile` auf `word/document.xml`, Absatz-Tags
  durch Zeilenumbruch ersetzen, den Rest strippen. Gebraucht wird das
  beim Zeugnis, das die Abgabedokumente liest, ohne sie anzufassen
  (`Kern/ASSESSMENT_RULES.md`, Belegpflicht). **Das Ergebnis gehört in
  den Scratchpad, nie ins Projekt.**

## Felder
- Beschriftungen und Verweise sind Felder (DECISIONS 2026-08-08). Neue
  Abbildungen deshalb nur über *Verweise → Beschriftung einfügen*.
- Ein neu eingefügtes Bild oder eine neue Tabelle **verschiebt alle Nummern
  danach**. Die Anzeige stimmt erst nach `Strg+A`, `F9`.
- Nummern sind positionsabhängig, nicht „die nächste freie": Ein Bild, das
  vorne eingefügt wird, bekommt eine niedrige Nummer, und alles dahinter
  rückt nach.
- Überschriften von Verzeichnissen brauchen `numId 0` und `outlineLvl 9`,
  sonst zählen sie als Kapitel und stehen im eigenen Inhaltsverzeichnis.
- **Bilder zuletzt, Texttabellen früh** (Isor, 2026-08-22). Folgt aus den
  drei Punkten darüber: Zwanzig über ein Semester verteilte Bilder heißen
  zwanzigmal Felder aktualisieren und prüfen. Tabellen aus Text kosten
  nichts und können sofort hinein.

## Prüfung
Nach jedem Eingriff, in dieser Reihenfolge:
1. Datei packen und **in Word öffnen, Felder aktualisieren, als PDF
   exportieren**. Öffnet Word die Datei, ist die Struktur in Ordnung.
2. **Die betroffenen Seiten als Bild ansehen.** Kein Schritt ist fertig, bevor
   das Ergebnis gesehen wurde — die drei schlimmsten Fehler dieser Sitzung
   waren im XML unauffällig und im Bild sofort sichtbar.
3. Zählen statt hoffen: Beschriftungen, Verweise und Tabellenzeilen gegen den
   erwarteten Stand prüfen.
4. **Nur nach Handarbeit am entpackten XML:** `validate.py` aus dem
   docx-Skill laufen lassen — es fängt Strukturfehler im Paket, die
   Word beim Öffnen stillschweigend repariert.

**Warum `validate.py` hinten steht** *(seit 2026-08-26)*: Seit E61b baut
Pandoc die Abgabefassung, und bei Pandoc-Paketen schlägt das Skript
systematisch fehl — 88 Fehlalarme bei einer korrekten Datei, weil die
Medien per Override deklariert sind (siehe „Werkzeuge"). Als erster
Schritt wäre es ein Prüfer, dessen Meldungen man wegklickt. Nach einem
Eingriff von Hand ist es weiterhin das schärfste Werkzeug.

## Formatvorgaben
Verbindlich ist `01_Uni\_Regelwerk\Allgemeine_Formatierungsvorgaben.pdf`
im Datenbaum (`Kern/PFADE.md` → `DATENBAUM`). Zwei Punkte, die man
leicht übersieht:
- **Seitennummerierung:** entweder durchgehend arabisch, oder römisch bis zum
  Ende der Verzeichnisse und ab Kapitel 1 neu mit 1 arabisch. Eine dritte
  Variante gibt es nicht.
- **Hauptkapitel erfordern stets einen Seitenumbruch.**
Zur Kennzeichnung von KI-erzeugten Inhalten steht dort nichts — diese Pflicht
kommt aus der Selbstständigkeitserklärung im Dokument selbst.
