# ARTIFACT_INDEX.md — Bestand der Artifact-Seiten

Ownership: Welche Artifact-Seiten es gibt, woran jede hängt und wer auf
sie zeigt. Regeln zu Typen, Benennung und Aufbau stehen in
ARTIFACT_RULES.md — hier steht nur der Bestand.

Wofür der Index gut ist: Er wird beim Review-Gate abgefragt
(`CODE_GUIDELINES.md` → „Artifact-Check") und beim Sonntagsabgleich
(`ARTIFACT_RULES.md`).

**Benannte Ausnahme von der Schichten-Regel:** Dieser Index bleibt **eine
Datei im Kern**, obwohl er Seiten aus Projekt, Uni und Kern führt. Grund:
Seine Hauptzusage steht gleich unten — „nie eine zweite Seite zum selben
Thema anlegen". Die kann nur eine ungeteilte Liste geben; drei Teillisten
hießen dreimal nachsehen. Ein Verzeichnis fremder Adressen ist kein
Inhalt, den man nach Schichten ordnet (`DOC_RULES.md`, Abschnitt 8).
Die Schicht steht je Abschnitt dabei.

Zeilen je Eintrag:
- **URL** — die Seite selbst. Nie eine zweite Seite zum selben Thema anlegen.
- **Stand** — Datum, gegen das die Seite zuletzt geprüft wurde. Bei
  Zeugnis-Seiten heißt die Zeile **Datum**: Dort ist kein Prüfstand
  gemeint, sondern der Inhalt selbst (`ASSESSMENT_RULES.md`).
- **Quelle** — die führende .md-Datei im Repo.
- **Skripte** — bei System-Seiten: was die Seite beschreibt. Ändert sich
  eines davon, ist die Seite veraltet. Bei Lernstücken heißt die Zeile
  **Beispiel** — die Seite erklärt ein übertragbares Konzept und nutzt
  diese Klassen nur als Beleg.
- **Seite →** — wohin die Seite selbst verlinkt.
- **Seite ←** — welche Knowledge-Notizen auf sie zeigen.
- **Ruht** — die Seite beschreibt den ruhenden Unity-Altstand und steht
  bis zum Kontrollpunkt der Stack-Entscheidung außerhalb der gründlichen
  Prüfung (`ARTIFACT_RULES.md` → „Wann geschaut wird"). Die Zeile nennt
  nur das Datum.
- **Geprüft** — Datum der letzten gründlichen Prüfung am Pflegetag.
  Fehlt die Zeile, wurde die Seite nie gründlich geprüft und ist als
  Nächstes dran (`ARTIFACT_RULES.md` → „Wann geschaut wird"). Bei
  `Ruht`- und `Abgeschlossen`-Seiten entfällt sie.
- **Bekannt** — eine Abweichung zwischen Index und veröffentlichter
  Seite, die Isor bewusst liegen lässt. Der Abgleich meldet sie nicht
  erneut.
- **Abgeschlossen** — die Seite gehört zu einem abgegebenen Projekt und
  steht dauerhaft außerhalb der gründlichen Prüfung, wird nicht
  nachgezogen (`ARTIFACT_RULES.md` → „Wann geschaut wird"). Die Zeile
  nennt das Abgabedatum.

---

## 📍 Status  — Schicht: Uni

### 📍 Status · Semester 3
```
URL      https://claude.ai/code/artifact/990b0be5-f2ec-42e2-affe-858d1cc92208
Stand    2027-01-01 — nachgezogen auf Isors Zuruf: Stempel, drei
         Kennzahlen, Modulcode, Prototyp, Pitch und Projektplanung als
         abgegeben, Phase 3 und 4 erledigt, Phase 5 (Alpha) läuft,
         07.01. ohne Termin. Vorher
         2026-11-08 — nachgezogen auf Isors Zuruf (Reflexionsrunde nach
         P-B4): Kopf-Stempel und Kacheln auf den Tagesstand (19 Tage
         bis zur Doppelabgabe, vier Bausteine fertig, 51:40 h),
         November-Karte und Phase 3 auf „P-B1 bis P-B4 fertig, Routing
         übers Distanzfeld, Wochen-Soll getroffen"; interne Fertig-Ziele
         im Zeitstrahl auf die Meilenstein-Daten der Pathmakers-Tafel
         präzisiert (Alpha 26.12., Beta 22.01., Gold 05.02.).
         Vorher 2026-10-29 — nachgezogen auf Isors Zuruf (Planungs-Runde):
         alle vier Weichen der Neuausrichtung als eingelöst markiert —
         Engine-Entscheid Unity (09.10.), Konzept-Wahl Pathmakers TD
         (20.10.), Viewer abgegeben (09.10.) und von der OCE
         abgesegnet, Game Jam erledigt. Phase 2 zu, Phase 3 läuft
         (P-B1/P-B2 fertig, vor Plan); Kacheln neu (29 Tage bis zur
         Doppelabgabe); Hinweise auf den internen Meilenstein-Plan
         („immer eine Version voraus") samt Querverweis zur
         Pathmakers-Tafel. Vorher 2026-10-07 — Neuausrichtung vom
         01.10. eingepflegt. Termine unverändert vom 14.09.
Löst ab  `📍 Status · Wo das Projekt steht` (seit 2026-09-11; die Seite
         ist inzwischen gelöscht — Tabelle unten)
Geprüft  2026-10-07 — gegen Uni/ROADMAP.md, die vier DECISIONS vom
         01.10. und STUNDENPLAN.md
Quelle   Uni/ROADMAP.md (Phasenplan), Uni/DECISIONS.md,
         Uni/Semester_3/STUNDENPLAN.md
Skripte  keine — die Seite zeigt Termine und Plan, nicht Code
Seite →  📍 Status · Pathmakers TD (Fußzeile)
Seite ←  📍 Status · Pathmakers TD (Fußzeile)
```

---

## 📍 Status  — Schicht: Projekt (Lane Defender)

Alle vier Seiten sind **abgeschlossen** — Lane Defender ist am
2026-10-03 abgegeben (Entscheidung `DECISIONS.md`, 2026-10-07).

### 📍 Status · Lane Defender M2-Design
```
URL      https://claude.ai/artifact/FbqHW5wq6Ay2szchXe7R3j
Stand    2026-09-20 — neu, gebaut im M2-Design-Abschnitt: Screen
         „Gerahmt" mit beiden Spielstufen als Render, Zeilenbudget,
         Feldbreiten je Stufe, Sprite, Schuss-Symbol und der
         kbhit-Baustein samt Tick-Reihenfolge
Abgeschlossen 2026-10-03
Bekannt  Titel draußen „Lane Defender M2" (ohne Symbol, Typwort und
         „-Design"), zuletzt veröffentlicht am 21.09. statt 20.09. —
         Abgleich 2026-10-07, bleibt so
Quelle   Projekte/Lane_Defender/DECISIONS.md (sieben Einträge vom
         2026-09-20), Projekte/Lane_Defender/ROADMAP.md (M2)
Skripte  keine — die Seite zeigt den Design-Stand, nicht Code
Seite →  keine
Seite ←  📍 Status · Lane Defender M3-Design (Fußzeile); die
         M2-Stand-Zeile der Lane-Defender-ROADMAP nennt die URL
```

### 📍 Status · Lane Defender M3-Design
```
URL      https://claude.ai/artifact/FMZX3wJ2Lh43GpvpyXccK4
Stand    2026-09-27 — neu, gebaut im M3-Design-Abschnitt: Klassenbaum
         der Gegner (Tafel 1), Spawn-Schritt im Tick (Tafel 2),
         delete-vor-erase-Merksatz, Figuren-Zuordnung und die
         Bausteine B1–B3
Abgeschlossen 2026-10-03
Quelle   Projekte/Lane_Defender/DECISIONS.md (vier Einträge vom
         2026-09-27), Projekte/Lane_Defender/ROADMAP.md (M3)
Skripte  keine — die Seite zeigt den Design-Stand, nicht Code
Seite →  📍 Status · Lane Defender M2-Design (Fußzeile)
Seite ←  📍 Status · Lane Defender M4-Design (Fußzeile); die
         M3-Stand-Zeile der Lane-Defender-ROADMAP nennt die URL
```

### 📍 Status · Lane Defender M4-Design
```
URL      https://claude.ai/artifact/7Dp5vCLrjoh7YCtneSoBut
Stand    2026-09-28 — neu, gebaut im M4-Design-Abschnitt: Tick mit
         beiden Kollisions-Prüfungen (Tafel 1), Feuerraten-Tabelle,
         Shop-Preise samt Wirkungen, Startwert-Kacheln, HUD-Vorzug
         und die Bausteine B1–B3
Abgeschlossen 2026-10-03
Quelle   Projekte/Lane_Defender/DECISIONS.md (vier Einträge vom
         2026-09-28), Projekte/Lane_Defender/ROADMAP.md (M4)
Skripte  keine — die Seite zeigt den Design-Stand, nicht Code
Seite →  📍 Status · Lane Defender M3-Design (Fußzeile)
Seite ←  📍 Status · Lane Defender M5-Design (Fußzeile) und
         💡 Lernstück · Tick-Kollision (Fußzeile); die M4-Stand-Zeile
         der Lane-Defender-ROADMAP nennt die URL
```

### 📍 Status · Lane Defender M5-Design
```
URL      https://claude.ai/artifact/Gmwkzh85XeR8AEHnFqDrgh
Stand    2026-09-30 — neu, gebaut im M5-Design-Abschnitt:
         Boss-Werte-Tabelle samt Durchbruch-Regel, Slot-Diagramm
         (Zeiger und Heap), Entweder-oder-Feuer-Ablauf,
         [4]-Kauf-Kette, das vierte delete, Balance-Datei-Schnitt
         und die Bausteine B1–B2
Abgeschlossen 2026-10-03
Bekannt  Titel draußen „Lane Defender M5" — wie M2, Abgleich
         2026-10-07, bleibt so
Quelle   Projekte/Lane_Defender/DECISIONS.md (sechs Einträge vom
         2026-09-30), Projekte/Lane_Defender/ROADMAP.md (M5)
Skripte  keine — die Seite zeigt den Design-Stand, nicht Code
Seite →  📍 Status · Lane Defender M4-Design (Fußzeile)
Seite ←  die M5-Stand-Zeile der Lane-Defender-ROADMAP nennt die URL
```

---

## 📍 Status  — Schicht: Projekt (It's D.O.T)

### 📍 Status · GDD It's D.O.T
```
URL      https://claude.ai/artifact/YbJFnspijdqRDth9Xsiy4z
Stand    2026-10-16 — laufend über die GDD-Session nachgezogen
         (Versionen 1 bis 18): Kapitelliste mit Status in drei Blöcken,
         Termine (Versandziel 19.10.), Klärrunden-Kasten, die offenen
         Design-Fragen. Zeigt seit dem 16.10. die fertige Erstfassung.
         Gebaut am 2026-10-13 als Überblick zum Nebenher-Offenhalten.
         Am 2026-10-16 mit dem Spiel umbenannt: hieß „GDD Isor's
         Outbreak", heißt jetzt „GDD It's D.O.T" (gleiche URL).
Quelle   Projekte/Its_DOT/GDD.md, .../ROADMAP.md (G2),
         Uni/Semester_3/STUNDENPLAN.md (Termine)
Skripte  keine — die Seite zeigt den GDD-Fortschritt, nicht Code
Seite →  keine
Seite ←  keine
```

### 📍 Status · It's D.O.T B1-Design
```
URL      https://claude.ai/artifact/Pq5FsPuy2CUQguaxTufCR9
Stand    2026-10-19 — neu, gebaut in der B1-Design-Runde (Versionen 1
         bis 5): Testarea-Aufbau als Zonen-Skizze, Parcours-gegen-
         Terrain-Tafel, Controller-Architektur mit Andockpunkten,
         die Entscheidungen der Runde, Pakete 1 und 2,
         Bau-Reihenfolge, Fertig-Kriterien. Mobil-Seite in fest
         dunklem Stil (Isors Vorgabe vom 2026-07-16), nicht
         Hausfarbwelt. Seit dem B1-Stopp (2026-10-20, Konzept-Wahl —
         Version 6) eingefroren; nachgezogen nur, falls D.O.T privat
         weitergebaut wird.
Quelle   Projekte/Its_DOT/DECISIONS.md (Einträge vom 2026-10-18/19),
         Projekte/Its_DOT/ROADMAP.md (B1)
Skripte  keine — die Seite zeigt den Design-Stand, nicht Code
Seite →  keine
Seite ←  die B1-Stand-Zeile der Its-DOT-ROADMAP nennt die URL
```

---

## 📍 Status  — Schicht: Projekt (Pathmakers TD)

### 📍 Status · Pathmakers TD
```
URL      https://claude.ai/artifact/5JZCpkKe2MVnCC9R2ScuvJ
Stand    2027-01-02 (spätabends) — Sichern-Nachzug: Monster als gebaut
         (eigene Karte, Alpha-Karte, Richtungs-Karte, Besitz-Kette),
         nächste Schritte, Entschieden-Zeile zur Rangliste. Stunden
         nicht angefasst. Vorher
         2027-01-02 — Sichern-Nachzug: Turm-Karte (Katalog und Umbau
         gebaut), Ablauf bis zum Test mit einem Freund, Alpha-Karte,
         Tage- und Stunden-Kennzahl, eine Entschieden-Zeile. Nicht
         angefasst: der Rest der Seite. Vorher
         2027-01-01 (abends) — auf Isors Zuruf ganz durchgesehen:
         Block „Gerade in Arbeit" heißt jetzt „der Alpha-Bau" und
         beginnt mit den Türmen, der Rückblick zeigt die Tage vom
         27.12. bis 01.01. (vorher die Woche bis zum 15.11.),
         Stunden-Kennzahl, Alpha- und Beta-Karte im Meilenstein-Plan,
         HUD und Kachel-Sperre. Die Besitz-Kette und die
         Entschieden-Liste sind nicht gegen den Code geprüft; dort
         steht einmal noch `MatchSetup`. Vorher
         2027-01-01 (nachmittags) — Sichern-Nachzug: im Block „Gerade in
         Arbeit" das HUD oben rechts als gebaut und der Rest des HUD in
         seiner Reihenfolge, dazu die UI-Zeile der Richtungs-Karte.
         Nicht angefasst: Stempel (Datum gleich), Kennzahlen und der
         Rest der Seite. Vorher
         2027-01-01 (nachts) — Ende-Nachzug: beide Stand-Stempel,
         drei Kennzahlen (Stunden, Tage, 07.01. als Puffer), in der
         Richtungs-Karte Mine, UI und Tester-Build, die Mine-Zeile und
         drei neue Entschieden-Zeilen. Nicht angefasst: die Überschrift
         des Blocks „Gerade in Arbeit" (nennt noch Sieg und
         Niederlage) und der Rest der Seite. Vorher
         2026-12-31 (zweite Session) — fünf Nachzüge: im Block
         „Gerade in Arbeit" der Umbau vor der Mine als erledigt und
         eine Zeile zur Mine, dazu eine neue Entschieden-Zeile
         (Rollenregel); zuletzt die drei Käufe und das
         Minen-Panel. Nicht angefasst:
         Stempel (Datum gleich), Kennzahlen und der Rest der Seite,
         ältere Zeilen nennen noch `MatchSetup`. Vorher
         2026-12-31 — Ende-Nachzug: beide Stand-Stempel, Kennzahl
         8 Tage ab dem 31.12., im Block „Gerade in Arbeit" eine Zeile
         zur Panel-Basis, die Mine-Zeile der Richtungs-Karte, zwei
         neue Entschieden-Zeilen. Nicht angefasst: Stunden-Kennzahl
         (keine neue Messung genannt) und der Rest der Seite. Vorher
         2026-12-30 (vierte Session, nachts) — Ende-Nachzug nach der
         Design-Runde: Richtungs-Karte (Mine und UI als entworfen,
         Tester-Build eher 05. oder 06.01., neue Zeile
         Steam-Anmeldung, 31.12. und 01.01. als Bautage), im Block
         „Gerade in Arbeit" eine Zeile zur Design-Runde und die
         HUD-Zeile auf den neuen Entwurf, Stunden-Kennzahl auf
         137:30 h, fünf neue Entschieden-Zeilen. Nicht angefasst:
         Stempel (Datum gleich) und der Rest der Seite. Vorher
         2026-12-30 (dritte Session) — Ende-Nachzug: im Block
         „Gerade in Arbeit" die Zeile zum Sende-Panel auf erledigt
         (alle sechs Etappen, im Solo bestätigt). Nicht angefasst:
         Stempel, Kennzahlen und der Rest der Seite. Vorher
         2026-12-30 (zweite Session) — Sichern-Nachzug: im Block
         „Gerade in Arbeit" das Sende-Panel auf Etappe 3 von 6 und
         eine neue Zeile für den gemeinsamen Panel-Blocker. Nicht
         angefasst: Stempel, Kennzahlen und der Rest der Seite. Vorher
         2026-12-30 — Sichern-Nachzug: beide Stand-Stempel, Kennzahl
         9 Tage ab dem 30.12., im Block „Gerade in Arbeit" der
         Durchgang und das HUD-Gerüst als erledigt, das Sende-Panel
         bei Etappe 2 von 6, der Mehrspieler-Test auf „wenn alles für
         die Alpha steht"; Zeile der Richtungs-Karte entsprechend.
         Nicht angefasst: die Stunden-Kennzahl und der Rest der
         Seite. Vorher
         2026-12-29 (abends) — Ende-Nachzug: im Block „Gerade in
         Arbeit" Endszene, Rig-Objekt und Feld-Abbau als gebaut, eine
         Zeile für das nur im Mehrspieler Prüfbare, der Durchgang als
         erster Punkt, die neu zu bauenden HUD-Anzeigen; Zeile der
         Richtungs-Karte entsprechend. Nicht angefasst: Stempel,
         Kennzahlen und der Rest der Seite. Vorher
         2026-12-29 — Ende-Nachzug: beide Stand-Stempel, Kennzahl
         10 Tage ab dem 29.12., im Block „Gerade in Arbeit" das
         Statistik-Brett, die Endszene als Tabelle „Game Results" und
         die zwei Entscheidungen als gefallen (Rig-Objekt,
         Verbindungsverlust als Ausscheiden), Richtungs-Karte
         entsprechend. Nicht angefasst: die Stunden-Kennzahl und der
         Rest der Seite. Vorher
         2026-12-28 — Ende-Nachzug: Block „Gerade in Arbeit" auf
         Sieg und Niederlage (sechs gebaute Stationen, Rest der
         Endszene, zwei wartende Entscheidungen, Mehrspieler-Test am
         Schluss, Turm-System als Davor-Zeile), in der Richtungs-Karte
         Türme „im Code zu seit dem 27.12." und Sieg und Niederlage
         auf ▸, Kennzahl 11 Tage ab dem 28.12. Nicht angefasst: die
         Stunden-Kennzahl (99:37 h, Stand 13.12.) und der Rest der
         Seite. Vorher
         2026-12-19 — Sichern-Nachzug (die Seite hing seit dem
         17.11. hinterher): Wochen-Karte durch „Richtung bis zur Alpha"
         ersetzt, Block „Gerade in Arbeit" auf das Turm-System,
         Klassennamen nach dem Refactor, P-B7/P2/P4 ✓, P-B8
         gestrichen, M1/M2 abgegeben, M3-Fertig-Linie ~06.01.,
         Kennzahlen. Vorher
         2026-11-17 — Nachzug im P-B7-Bau (die Seite hing seit dem
         08.11. hinterher): Vorwoche als erledigt-Karte (P-B5 4:47 h,
         Ressourcen-Runde, P-B6/P-B6a/P-B6b am 14.11., P-B7-Design-
         Runde 15.11.), neue Wochen-Karte bis zum Feature-Stopp
         Fr 20.11., Block „Gerade in Arbeit: P-B7" mit den fünf
         gebauten Stationen (TowerNet, Turm-Werkzeug, Schütze,
         sterbliches Monster, Turm-Panel) und dem Offen-Rest
         (Balancing, Abschluss), Besitz-Kette um VillageArcher,
         Bausteine-Strahl P-B5–P-B6b ✓ / P-B7 ▸, Kennzahlen (8/10,
         3 Tage), vier neue Entschieden-Zeilen (Ressourcen-Runde,
         Wächter-Modell, Turm-Briefkasten/Kachel-Muster + Abriss,
         Schützen-Entwurf), M1-/M4-Zeilen nachgezogen, Fußzeile
         verlinkt jetzt auch den Code-Lageplan. Vorher
         2026-11-08 — Sichern-Nachzug nach P-B4-Abschluss: neuer
         Wochenplan 09.–15.11. (P-B5, P-B6, P-B6a Bau-Komfort,
         P-B7-Start — sonntags aufgestellt), Vorwoche komplett
         abgehakt, „Zuletzt fertig" auf P-B4 (~18:33 h gegen ~10 h
         Schätzung samt Einordnung), neuer Block „Die Karte: wer macht
         was beim Monster-Lauf" (Besitz-Kette des Routings, gegen
         Isors Querbeet-Gefühl), P-B4-Strahlzeile ✓, P-B6a-Zeile neu,
         Kennzahlen 51:40 h / 18–23 h offen / 12 Tage bis
         Feature-Stopp, vier neue Entschieden-Zeilen (Lauf-Regel
         Distanzfeld, Dirty-Flag, Monster-Höhe, Prüfpunkt), M2-Zeile
         um die Schätz-Lehre ergänzt. Vorher
         2026-11-04 — Ende-Nachzug: Wochenplan-Haken (Aufräum-Runde ✓,
         Doppeltest ✓ samt Spawn-Fix und Rig-Naht, Ordnungssystem ✓,
         Bühne ▸), P-B4-Strahlzeile, drei neue Entschieden-Zeilen
         (Rig-Naht Variante A, Bühne, Ordnung festgeschrieben),
         Fußzeilen-Link auf die neue Projektübersicht. Vorher
         2026-11-03 — Ende-Nachzug: Monster-Sende-Kette V1 in der
         Wochen-Karte und am P-B4-Strahl (Grunt läuft die Linie,
         Solo-Test bestanden), Kennzahlen auf Grindstone 37:49 h,
         Hinweis auf den ausstehenden Sonntags-Wochenplan. Vorher
         2026-11-02 (Sichern-Nachzug: P-B3 fertig — 31.10.,
         7:36 h — und P-B4 gestartet, Standardweg-Autobau fertig:
         Weg-Kopf, lokale Linie, Kachel-Sperre; Wochenplan-Karte und
         Bausteine-Strahl entsprechend), 2026-10-31
         (Sichern-Nachzug: Wochenplan-Karte auf den
         Tagesstand — Gizmo ✓, MatchSetup komplett + GameWorld
         spielbar ✓, Bau-Regel + Panel-Ausstieg ✓; Rest nur noch
         Menü-Weg —, P-B3-Zeile im Bausteine-Strahl entsprechend, zwei
         neue Entschieden-Zeilen: Brett statt Brief / ein
         Bau-Controller; gebaut nur bei vollem Weg), 2026-10-30
         (Abend, P-B3-Baustand + Monster-Lauf; davor am selben Tag der
         Etappen-Umbau: „Diese Woche" und Meilenstein-Plan M1–M6),
         2026-10-29 (P-B2 fertig), 2026-10-22 (P-B1 fertig). Wird
         bei jedem Sichern der Schicht nachgezogen (Isors Zuruf vom
         2026-10-21).
Quelle   Projekte/Pathmakers_TD/ROADMAP.md (Bausteine,
         Meilenstein-Ziele), .../LOG.md, .../DECISIONS.md; Termine:
         Uni/Semester_3/STUNDENPLAN.md
Skripte  keine — die Seite zeigt den Baustand, nicht Code
Seite →  ⚙️ System · Pathmakers-Steuerung (Fußzeile) ·
         ⚙️ System · Code-Lageplan (Fußzeile, seit 2026-11-17) ·
         ⚙️ System · Pathmakers-Karte (Fußzeile) ·
         ⚙️ System · Pathmakers-Projektübersicht (Fußzeile, seit
         2026-11-04) · 📍 Status · Semester 3 (Fußzeile)
Seite ←  ⚙️ System · Pathmakers-Steuerung (Fußzeile) ·
         ⚙️ System · Pathmakers-Karte (Fußzeile) ·
         ⚙️ System · Pathmakers-Projektübersicht (Fußzeile) ·
         📍 Status · Semester 3 (Fußzeile)
```

---

## ⚙️ System  — Schicht: Projekt (Pathmakers TD)

### ⚙️ System · Pathmakers-Steuerung (geplant)
```
URL      https://claude.ai/artifact/DztjtxavWXmwrMP3YxZoET
Stand    2026-10-21 — neu, gebaut auf Isors Zuruf: die beschlossene
         Tastenbelegung der Prototyp-V1 — Maus, Tastatur, Grundsätze
         samt Action-Map und Schalter-Prinzip.
Zustand  geplant — beschreibt die Absicht aus der Design-Runde vom
         2026-10-21, gebaut ist davon nichts; im Turnus gegen die
         führende Quelle prüfen, bis der Baustein steht.
Überholt Seit dem 2026-10-22 ist die Steuerung gebaut und im
         Zwei-Instanzen-Test belegt — „(geplant)" fällt nach der Regel
         am Pflegetag, nicht vom Commit (`ARTIFACT_RULES.md` →
         „Pflege"). Inhaltlich stimmt die Seite weiter; einzige
         Ergänzung seit dem Bau: Hochscrollen zoomt heran
         (Vorzeichen-Entscheid im Code).
Quelle   Projekte/Pathmakers_TD/DECISIONS.md → „2026-10-21 — Steuerung:
         Befehlsklick statt Direktsteuerung"
Skripte  beschreibt geplante Skripte: ClickCommandInput, PlayerMotor,
         StrategyCamera, ClickMarker; dazu die Action-Map „Gameplay"
Seite →  📍 Status · Pathmakers TD (Fußzeile)
Seite ←  📍 Status · Pathmakers TD (Fußzeile)
```

### ⚙️ System · Pathmakers-Karte
```
URL      https://claude.ai/artifact/JywKDaCVMhyzg9jYKxKuQW
Stand    2026-10-30 — neu, gebaut im P-B3-Bau (eingelöstes Versprechen
         der Session): Karte von oben als Tafel 1 (vier Gebiete,
         Fluss-Kreuz, Start/Ziel als Kugel/Würfel, Game-Ids 1–4),
         Gebiets-Schnitt als Tafel 2, Maß-Tabelle Zellen→Meter,
         Unity-Anker (Terrain-Transform, Fluss-Mitte, MapLayout-Objekt)
         und die Terrain-Layer samt Herkunft.
Quelle   Projekte/Pathmakers_TD/DECISIONS.md → „Karten-Design"
         (2026-10-29); Lizenz-Zeilen aus Projekte/Pathmakers_TD/ASSETS.md
Skripte  Tool_MapLayout
Seite →  📍 Status · Pathmakers TD (Fußzeile)
Seite ←  📍 Status · Pathmakers TD (Fußzeile, seit 2026-10-30)
```

### ⚙️ System · Pathmakers-Projektübersicht
```
URL      https://claude.ai/artifact/6NohweJhsSPufEkw3rJ2cU
Stand    2026-11-04 — neu, gebaut am Ende des Ordnungssystem-Durchgangs
         (Isors Wunsch nach einer sichtbaren Gesamtübersicht): die drei
         Ordnungs-Regeln, Kennzahl-Kacheln, vier Tafeln (Assets-Ebene,
         Präfix-Tabelle, GameWorld- und Testarea-Zonen), Prüfsatz als
         Merksatz, die 10 Systeme als Karten; MainMenu als „Zonen folgen
         bei der Menü-Überarbeitung" markiert. Die erste Fassung vom
         selben Tag stand nicht in der Hausfarbwelt (ARTIFACT_RULES
         nicht gelesen — Isors Befund) und wurde sofort neu gebaut,
         gleiche URL.
Quelle   Projekte/Pathmakers_TD/SYSTEME.md (erzeugt von
         Werkzeuge/systeme.py); Regeln: Kern/CODE_GUIDELINES.md
         (Ordnerstruktur, Asset-Benennung, Szenen-Aufbau)
Skripte  keine einzelnen — die Seite zeigt die Struktur; sie veraltet,
         wenn Ordner, Szenen-Wurzeln oder Systemzahl sich ändern
         (systeme.py-Lauf vergleicht, Seite dann nachziehen)
Seite →  📍 Status · Pathmakers TD (Fußzeile)
Seite ←  📍 Status · Pathmakers TD (Fußzeile, seit 2026-11-04)
```

### ⚙️ System · Code-Lageplan
```
URL      https://claude.ai/artifact/PnkSwSQjVTAWKasSZtB493
Stand    2027-01-02 (spätabends) — Sichern-Nachzug auf V 0.0051
         (49dea7e): Bilder zu Geld, Senden, Welle, Monster, Turm-Schuss
         und Sitze nach dem Monster-Umbau, heutige Beispielzahlen,
         105 Skripte. Geprüft mit `pruefe_seite.py`: 0 Funde. Vorher
         2027-01-02 (nachmittags) — Sichern-Nachzug auf V 0.0046
         (cdae44d): Bild „Einen Turm stellen" nach dem Turm-Umbau neu,
         98 Skripte, Zeile „Catalog" in der Muster-Tabelle. Geprüft mit
         `pruefe_seite.py`: 0 Funde. **Wird bei jedem Sichern und beim
         Ende der Schicht nachgezogen** (Isors Zuruf vom 2027-01-02):
         `bauen.py` in `Projekte/Pathmakers_TD/Werkzeuge/lageplan`.
         Vorher
         2027-01-02 — Neubau als echtes Diagramm (Isors Rückmeldung vom
         31.12. damit umgesetzt): „Das Ganze" mit 11 Systemen als Kästen,
         verbunden mit Methoden am Pfeil. Ein Tipp öffnet das System von
         innen (18 Bilder): Klassen mit ihren Feldern, Zonen JEDER PC und
         HOST, Schritte mit Nummern und Beispielzahlen. Dazu Suche über
         alle 95 Skripte, „Wer ruft das auf?" mit Datei und Zeile und das
         Bild „Wohin gehört mein neues Skript?". Entfallen: Befunde B1–B9,
         Zahlen-Tafeln, KI-Tabelle mit JSON-Block. Code-Stand V 0.0045
         (479cc62). Die Reihenfolge der Schritte und die Beispielzahlen
         prüft kein Skript. Vorher
         2026-12-31 — Umbau zur Systemkarte nach Isors Rückmeldung
         (die Fassung vom Vortag war ihm zu trocken und zu voll).
         Systeme heißen jetzt wie die Ordner unter Assets/Scripts, nur
         echte Namen aus dem Code. Tafel 1 Systemkarte: zwölf Systeme
         in fünf Bändern mit beschrifteten Hauptwegen, fünf kleine
         Ordner als Chips; ein Tipp öffnet Tafel 2, das System von
         innen (Aufbau, wer hier anruft, wen es anruft, „So holst du
         Daten" mit echten Methoden, „Passt der Name?"). Tafel 3 vier
         Ablaufpläne zum Umschalten (Bauen, Senden, Welle und Kampf,
         Match-Ende) als Kästen mit Methoden am Pfeil. Abschnitt
         „Passen die Namen?" (Claudes Lesart, kein Beschluss).
         Eingeklappt unter „Nachschlagen": Befunde B1–B9 (B2, B5, B6,
         B8 nach dem Prüfbericht
         _HARNESS_Pathmakers_Architektur_Pruefung.md berichtigt, B9
         daraus übernommen), Zahlen
         (Tafel 4–7: Schichtbild, Knoten, Ordner-Matrix, Paare), alle
         Skripte, KI-Tabelle plus JSON-Block. Code-Stand unverändert
         768a70c, also noch mit `MatchSetup` statt `PlayerSeatBoard`
         und mit den alten Panel-Namen. **Offen (Isors Rückmeldung am 2026-12-31, bewusst
         noch nicht umgesetzt):** Die Darstellung trifft sein Ziel
         noch nicht. Gewünscht ist eine Systemkarte als echtes
         Diagramm, UML-artig: Kästen mit Linien verbunden, Besitz
         sichtbar, Ablaufpläne ebenso. Der Hausstil darf bleiben, das
         Seiten-Schema muss für diese Spezialseite nicht gelten. Vorher
         2026-12-30 — Neubau als Architektur-Karte des ganzen Codes
         (Isors Zuruf per Sprach-Anruf: Systeme, Gruppen und
         Abhängigkeiten sichtbar machen, für ihn und für KI-Sessions).
         Alle 85 Skripte unter Assets/Scripts und Assets/Editor frisch
         gelesen (Code-Stand 768a70c, Update V 0.0028). Inhalt: fünf
         Kennzahl-Kacheln; Tafel 1 Schichtbild mit Verweis-Zahlen (Hand
         und Figur, HUD, Briefkästen und Regel, Bretter, Welt je Rig,
         Daten und Verträge — 77 nach unten, 21 nach oben, 8
         seitwärts); Tafel 2 jeder Verweis gegen die Schicht; Tafel 3
         die zehn größten Knoten je Richtung; Tafel 4 Zwei-Wege-Paare;
         Tafel 5 Ordner-Matrix; alle Skripte als Karten mit Laufwelt-
         Marke und „kennt / wird gekannt von"; Tafel 6 und 7 die zwei
         Abläufe (Kachel bauen, Welle bis Match-Ende) mit den heutigen
         Namen; acht Befunde B1–B8 (Beobachtung, kein Auftrag); volle
         Tabelle plus JSON-Block im Quelltext für KI-Sessions. Die
         Laufwelt-Marken tragen jetzt Blau/Orange plus Form statt der
         vier Kategorie-Farben (Rot-Grün-Schwäche). Die Schicht-
         Zuordnung ist Claudes Lesart, kein Beschluss. Nicht geprüft:
         Szenen, Prefabs, Inspector-Verdrahtung. Vorher
         2026-11-17 — P-B7-Nachzug nach dem Bau des Dorfschützen:
         Besitzkarte um die Gruppe „Türme" (VillageArcher,
         TowerDefinition) und TowerNet am GameNetwork-Objekt ergänzt,
         TowerInfoPanelUI im HUD, Jobs von BuildModeController/
         BuildOrderQueue/BuildBarUI/PathGrid/Monster/MonsterDefinition
         nachgezogen, Tafel 2 und 3 um den Turm-Brief bzw. den
         Schuss-Schritt erweitert, Andock-Liste von „geplant" auf
         „gebaut 15.–17.11." gedreht. Vorher
         2026-11-15 — neu, gebaut im Standort-Gespräch (Überblicks-
         Verlust vor P-B7, DECISIONS → „2026-11-15 — Fertig bauen vor
         Refactoring"): die vier Laufwelten samt Merksatz („wo läuft
         diese Methode?"), Tafel 1 Besitzkarte aller Spiel-Skripte mit
         Laufwelt-Marken, Tafel 2 Bau-Brief von der Maus bis ins HUD,
         Tafel 3 Wellen-Takt, Andock-Liste P-B7 (als geplant markiert).
         Alle Skripte dafür frisch gelesen (Stand nach P-B6b).
Quelle   der Code selbst (Repo Pathmakers-TD, Assets/Scripts);
         Beschlüsse: Projekte/Pathmakers_TD/DECISIONS.md
Bauen    Projekte/Pathmakers_TD/Werkzeuge/lageplan/bauen.py (Anleitung in
         README.md daneben). Bricht ab, wenn ein Skript fehlt oder eine
         gezeichnete Linie nicht mehr im Code steht. Gepflegt wird nur
         karte.py
Skripte  alle 105 unter Assets/Scripts (Stand 2027-01-02). Die Seite
         veraltet mit jedem neuen oder umbenannten Skript und mit jeder
         neuen Abhängigkeit. Zählung vom 2026-12-30 (85 mit Editor):
         Ordner: Building 9, Diagnostic 1, Editor 5, Enums 7,
         GameFlow 6, GameState 7, HUD 11, Interfaces 2, Monsters 8,
         Networking 5, Player 4, Rig 1, Sending 2, Tools 1, Towers 7,
         UI 8, UiMode 1. Umbenannt seit dem 17.11.: PathGridNet →
         BuildGridNetMessenger, TowerNet → TowerNetMessenger, PathGrid
         → BuildGrid, PathTileView → TileView, WanderRouter →
         RoutePlanner, TileGhost → BuildGhost, VillageArcher →
         TowerBase samt TowerAttackStrategy-Familie
Seite →  📍 Status · Pathmakers TD (Fußzeile)
Seite ←  📍 Status · Pathmakers TD (Fußzeile, seit 2026-11-17)
```

---

## 🎓 Zeugnis  — Schicht: Kern

**Kein vierter Typ** — die Seiten gehören zum Session-Typ „Zeugnis"
(WORKFLOW.md) und werden von ASSESSMENT_RULES.md geregelt. Hier stehen
sie nur, damit keine URL unerklärt bleibt. Abweichend vom übrigen
Bestand: Jedes Zeugnis behält seine eigene URL und wird **nie
nachgezogen** — der alte Stand ist der halbe Zweck. Beim Review-Gate
sind diese Seiten deshalb zu überspringen.

### 🎓 Dein Weg · Semester 1 bis 3
```
URL      https://claude.ai/artifact/MPFvgcTrhGzFTZn363v8ke
Datum    2027-01-01 — Überblick auf Isors Zuruf, kein volles Zeugnis nach
         ASSESSMENT_RULES; wird nie nachgezogen
Quelle   keine eigene .md — Abgaben Semester 1, Kern/Zeugnisse/,
         Kern/LERNLOG.md, Gutachten vom 2027-01-01
Seite →  keine
Seite ←  keine
```

### 🎓 Zeugnis · 2026-10-09, Model-Viewer-Abgabe
```
URL      https://claude.ai/artifact/GXchyhwg1LAGJ6qmELRA7R
Datum    2026-10-09 — in der Nacht des Viewer-Uploads, 21 Tage vor
         der Frist (Isors Zuruf); fünftes Zeugnis, wird nie
         nachgezogen
Quelle   Kern/Zeugnisse/2026-10-09.md
Seite →  keine
Seite ←  keine
```

### 🎓 Zeugnis · 2026-09-30, Lane Defender
```
URL      https://claude.ai/artifact/2PCvp9a5HBxQQvEXYStJBZ
Datum    2026-09-30 — zwei Tage vor der Abgabe, Gegenstand Lane
         Defender (Isors Zuruf); viertes Zeugnis, wird nie
         nachgezogen
Quelle   Kern/Zeugnisse/2026-09-30.md
Seite →  keine
Seite ←  keine
```

### 🎓 Zeugnis · 2026-09-04, Semesterstart
```
URL      https://claude.ai/code/artifact/90fec556-66a8-41ef-90ec-fa959bd5ad6b
Datum    2026-09-04 — nach Phase 0 und Baustein B, Schritt 4; drittes
         Zeugnis, wird nie nachgezogen
Quelle   Kern/Zeugnisse/2026-09-04.md
Seite →  keine
Seite ←  keine
```

### 🎓 Zeugnis · 2026-08-16, Politur-Wochenende
```
URL      https://claude.ai/code/artifact/dfb56399-a0ac-467c-8efb-feb88940678e
Datum    2026-08-16 — Zeugnis-Datum, kein Prüfstand; wird nicht nachgezogen
Quelle   Kern/Zeugnisse/<Datum>.md, Kern/ASSESSMENT_RULES.md
Skripte  keine — die Seite bewertet den Projektstand, nicht Code
Seite →  keine
Seite ←  keine
```

### 🎓 Zwischenzeugnis 11.08.2026
```
URL      https://claude.ai/code/artifact/b9f54327-8f46-4d25-b667-ff66852adc6f
Datum    2026-08-11 — Zeugnis-Datum, kein Prüfstand; wird nicht nachgezogen
Titel    weicht vom Namensschema ab und bleibt so: Die Seite entstand vor
         dem Schema, und ein Zeugnis wird nie neu veröffentlicht
         (ASSESSMENT_RULES). Hier steht der Titel, der tatsächlich
         draußen steht — Abgleich am Pflegetag 2026-08-23.
Quelle   Kern/Zeugnisse/<Datum>.md, Kern/ASSESSMENT_RULES.md
Skripte  keine — die Seite bewertet den Projektstand, nicht Code
Seite →  keine
Seite ←  keine
```

---

## ⚙️ System  — Schicht: Projekt (Isor's Tower)

### ⚙️ System · Terrain & Gras
```
URL      https://claude.ai/code/artifact/14256389-ed13-4e83-9fe1-e590b96b56d4
Stand    2026-08-24 — nachgezogen, im Paar mit GPU-Instancing:
         Hausfarbwelt (Neubau aus der blaugrauen Fassung), die
         OnEnable-Aussage durch EnsureHeightCurveLookup ersetzt,
         Gras-Zellen-Zeile auf 32 m / LOD-Einheit korrigiert,
         GrassInteraction und GrassLodLevel ergänzt, Ladebalken als
         gebaut markiert, ShoreMargin-0-Hinweis, 190.000 als Messstand
         datiert und gegen die 211.000-Baseline abgegrenzt.
Ruht     seit 2026-09-11
Quelle   Projekte/Isor_Tower/LOG.md und .../DECISIONS/
Skripte  TerrainConfig, HeightmapGenerator, PlateauModifier, MeshBuilder,
         CurveLookup, Placeable, ObjectPlacer, Placement, PlacementMetrics,
         DensityStrategy, PlacementExclusion, ExclusionArea,
         PlacementExclusionFilter, PlaceableRenderMode,
         RuntimePlacementSpawner, GrassCellBuilder, GrassCell,
         GrassRenderProfile, GrassLodSelector, GrassLodLevel,
         GrassInteraction, InstancedRenderer,
         FpsDisplay, TerrainToolWindow, TerrainToolPresenter
Seite →  Lernstück Multithreading, Poisson-Disc-Sampling, GPU-Instancing,
         EditorWindow & MVP
Seite ←  keine direkt; terrain-pipeline.md und prozedurales-mesh-grundlagen.md
         zeigen auf die Offline-Kopie des Vorgängers
         (Seiten/2026-07-18-terrain-architektur.html)
```

### ⚙️ System · Grundgerüst
```
URL      https://claude.ai/code/artifact/761467e7-ed2e-48a9-a237-e208526fae48
Stand    2026-08-24 — Neubau nach der Teilung: behält Spielablauf,
         Szenen, Input und Interaktion; Tag-Nacht, Herde und Kampf
         wohnen jetzt auf „Welt & Überleben". Alle Pfade und Klassen
         gegen den Code gebaut; Player.cs ist ehrlich als leere Hülle
         ausgewiesen, der Audio-Plan (AudioManager/SceneMusic) ist
         raus — gebaut wurde Audio anders (FootstepPlayer u.a.).
Überholt Schritt 5 (2026-09-06) erweitert den Menüfluss: MainMenuController
         füttert jetzt LobbyPanel (Zähler, Rollen, Gast-Name); neu sind
         LobbyPlayer, LobbyPlayerSpawner, LobbyPlayerRow, LobbyPanel und
         ISessionService.MaxPlayers. Beim Nachziehen mit aufnehmen.
Ruht     seit 2026-09-11
Quelle   Projekte/Isor_Tower/LOG.md und .../DECISIONS/
Skripte  SceneLoader, LoadingScreenController, GameController,
         MainMenuController, Player, PlayerMotor, PlayerLook,
         PlayerInteractor, PlayerControls (.inputactions),
         PlayerInputReader, FootstepPlayer, RigidbodyPusher,
         IInteractable, SheepInteractable, TorchInteractable, Torch,
         GameSettings, SelectOnHover, InteractionPromptView,
         TargetStatusDisplay
Seite →  System · Welt & Überleben, System · Nur ein Schaf zähmbar,
         System · Terrain & Gras, Lernstück Input-Reader
Seite ←  keine
```

### ⚙️ System · Welt & Überleben
```
URL      https://claude.ai/code/artifact/2efff1de-8063-4824-9a96-4589e2e82899
Stand    2026-08-24 — neu, abgespalten aus „Grundgerüst" (Entscheidung
         Kern/DECISIONS.md, 2026-08-24). Ehrlich ausgewiesen: Goblin
         ist Platzhalter, das Schadenssystem hat Verträge, aber noch
         keinen Angreifer; Verhungern ist der einzige laufende
         Schadensweg.
Ruht     seit 2026-09-11
Quelle   Projekte/Isor_Tower/LOG.md und .../DECISIONS/
         (Entities.md, Welt.md)
Skripte  IngameTime, DayNightCycle, DayNightCycleEventManager,
         SkyController, TimeFastForward, NightVfx, IDayNightListener,
         Sheep, SheepSense, SheepHunger, SheepHealth,
         SheepMoveBehaviour, SheepDodgeBehaviour, DodgeBehaviourBase,
         SheepFSM, SheepStateBase, SheepStateSettings,
         SheepAnimatorParameters, die elf Zustands-Klassen unter
         SheepFSM/States, HerdManager, Health, IDamageable, DamageType,
         HealthBarDisplay, Goblin, Timer, IResumeTargetState,
         RandomIntervalSound, DayTimeDisplay, TamedSheepDisplay,
         FpsDisplay, Torch
Seite →  System · Grundgerüst, System · Nur ein Schaf zähmbar
Seite ←  keine
```

### ⚙️ System · Nur ein Schaf zähmbar
```
URL      https://claude.ai/code/artifact/12ef2f34-c7f5-4e79-9798-a60edab85c02
Stand    2026-08-24 — nachgezogen: Hausfarbwelt (Neubau aus der
         moosgrünen Fassung), vierte Frage (IsAsleep) in Flow, Code und
         Durchspiel-Tabelle samt der Nacht-Zeile, die belegt, warum die
         Reihenfolge trägt; FSM-Lesestellen auf vier korrigiert;
         neu StatusText/Zähm-Laut und der Commander als Herdenanker
         (HerdManager); Fußzeilen-Pfade auf die echten Orte.
Ruht     seit 2026-09-11
Quelle   Projekte/Isor_Tower/LOG.md und .../DECISIONS/
Skripte  TamedSheepReference (SO), SheepInteractable, Sheep, PlayerInteractor,
         IInteractable, FollowPlayerState, HerdManager
Seite →  (noch nicht erfasst)
Seite ←  Patterns/validierung-beim-lesen.md
```

### ⚙️ System · Multiplayer
```
URL      https://claude.ai/code/artifact/cc012a9e-ec18-46ba-a4b3-14d294bbbdee
Stand    2026-08-26 — neu aus der Design-Session vom 25./26.08.
Zustand  **geplant** — die Seite beschreibt Absicht, nicht Zustand;
         gebaut ist davon nichts. Seit dem 2026-08-26 ist das kein
         Behelf mehr, sondern geregelt: `(geplant)` ist ein Zustand,
         kein eigener Typ (`ARTIFACT_RULES.md` → „Die Typen"). Im
         Turnus würde sie gegen die führende Quelle geprüft statt gegen
         Code. Pflegetag 2026-09-11: Die Absicht ist von der
         Stack-Entscheidung überholt (`Uni/DECISIONS.md`, 2026-09-07) —
         sie plant NGO in Unity; die engine-neutralen Design-Fragen
         daraus stehen in `Projekte/Isor_Tower/ROADMAP.md`.
Ruht     seit 2026-09-11
Titel    Draußen steht nur `Multiplayer` — ohne Symbol, Typwort und
         Klammer (Abgleich 2026-09-11; der frühere Vermerk nannte
         `⚙️ System · Multiplayer`, das stimmte nicht). Nachgezogen beim
         nächsten inhaltlichen Anfassen: Ein Neubau der ganzen Seite
         allein für den Titel lohnt nicht.
Quelle   Projekte/Isor_Tower/DECISIONS/Multiplayer.md, .../ROADMAP.md,
         .../GDD.md
Skripte  beschreibt keinen gebauten Code. Gemessen wurde gegen den
         Bestand: PlayerInputReader, PlayerMotor, PlayerLook,
         PlayerInteractor, GameController, TimeFastForward,
         RuntimePlacementSpawner, InstancedRenderer, TerrainConfig
Seite →  Lernstück Netzwerkgrundlagen, Lernstück NGO-Bausteine
Seite ←  keine
```

### ⚙️ System · Lobby-Tafel
```
URL      https://claude.ai/code/artifact/c57234c7-9e7c-4e9c-b49d-1ced0ccbf5b9
Stand    2026-09-04 — gebaut am 01.09. für die Layout-Entscheidung der
         Lobby, am 04.09. um den Maßstabsvergleich gegen 1920×1080
         ergänzt. Offline-Kopie: Knowledge/Seiten/2026-09-01-lobby-tafel.html
Zustand  **teils geplant** — die Host-Optionen-Tafel ist seit dem 04.09.
         gebaut und getestet; die Lobby-Ansicht (Spielerliste, Chat mit
         Scroll-Verlauf) ist Entwurf und Bauvorlage für Schritt 5.
Überholt Schritt 5 ist am 2026-09-06 gebaut (LOG.md) — die Spielerliste
         existiert jetzt als Code und weicht im Detail ab (Host-Zeile,
         Haken per Sichtbarkeit, Rollen-Knopfpaar); der Chat bleibt
         Entwurf. Nachziehen beim nächsten Anfassen bzw. Pflegetag.
Titel    Draußen heißt sie „Die Lobby-Tafel" — benannt, bevor die Seite
         ins Register kam. Nachgezogen beim nächsten inhaltlichen
         Anfassen (Schritt 5), wie beim Multiplayer-Präzedenzfall.
Bekannt  Die Veröffentlichungsliste nennt den 01.09. als letzten Stand,
         nicht den 04.09. Der Maßstabsvergleich gegen 1920×1080 steht
         trotzdem auf der Seite (abgerufen 2026-10-07) — nur das Datum
         weicht ab, der Inhalt nicht. Bleibt so.
Ruht     seit 2026-09-11
Quelle   Projekte/Isor_Tower/DECISIONS/UI.md (Einträge vom 29.08. und
         01.09.)
Skripte  beschreibt UI-Entwurf, keinen Code. Die Maße sind gegen
         HostOptionsPanel.cs und die Szene geprüft (szene_pruefen.py).
Seite →  keine
Seite ←  keine
```

### ⚙️ System · Szenenwechsel & Lobby
```
URL      https://claude.ai/code/artifact/19033944-8b4c-4308-a19d-f59c169df3bf
Stand    2026-08-30 — Baustand des Kerns von Baustein B (Design am
         29.08., gebaut und getestet am 30.08.). Nachgetragen am
         2026-09-11: Beim Abgleich stand die Seite in keinem Register.
Titel    Draußen heißt sie „Szenenwechsel & Lobby" — ohne Symbol und
         Typwort. Nachgezogen beim nächsten inhaltlichen Anfassen, wie
         bei der Lobby-Tafel.
Ruht     seit 2026-09-11
Quelle   Projekte/Isor_Tower/DECISIONS/UI.md, .../DECISIONS/Multiplayer.md
Skripte  laut Seite: MultiPlayerPanel, JoinPanel, LobbyPanel, LobbyPlayer,
         ISessionService, LoadingScreenController, SelectOnHover
Seite →  keine
Seite ←  keine direkt; Unity/ngo-szenenwechsel-ladebalken.md und
         Unity/ngo-lobby-objekt-je-spieler.md nennen die Design-Session
         vom 2026-08-29 ohne Link
```

---

## 💡 Lernstück  — Schicht: Kern (übertragbar)

### 💡 Lernstück · Multithreading in Unity
```
URL      https://claude.ai/code/artifact/f9d2635f-431b-4f60-90fc-dca3151cd51f
Stand    2026-08-24 — nachgezogen: Hausfarbwelt (Neubau aus der hellen
         Fassung, jetzt eine Fassung ohne Hell-Modus), fünfte Falle
         (SO-OnEnable-Reihenfolge, gegen TerrainConfig.cs und
         ObjectPlacer.cs verifiziert) samt geschärftem Merksatz,
         Anzahl aus der Fallen-Überschrift entfernt, Fußzeile nennt
         LOG.md statt FEATURE_LOG und die führende Quelle.
Ruht     seit 2026-09-11
Quelle   Projekte/Isor_Tower/TDD_NOTES.md, Knowledge-Ordner
Beispiel ObjectPlacer, CurveLookup, ExclusionArea, PlacementExclusionFilter,
         GrassCellBuilder
Seite →  (noch nicht erfasst)
Seite ←  keine
```

### 💡 Lernstück · Poisson-Disc-Sampling
```
URL      https://claude.ai/code/artifact/2a5340fb-b4de-4326-be1a-c330767d8fdb
Stand    2026-10-07 — gründliche Prüfung des Pflegetags, vier Befunde
         nachgezogen: Gras-Radius 0,6 → 0,5 m samt Gitter (5793², 134 MB;
         je Kachel 725², 2,1 MB — die Korrektur aus TDD_NOTES vom 08.08.
         war am 24.08. nicht übernommen worden), Messtabelle als Spalte
         „Erzeugen + Filtern" benannt und um die 10,1-s-Zeile ergänzt
         (die 8,8 s enthalten den entschärften Ausschlussfilter), Kopf-
         Kacheln auf Birke 9,47 m je 256-m-Kachel statt 5 m global,
         Seed-Satz auf „je Kachel ein Generator" geschärft.
         Vorher: 2026-08-24, Hausfarbwelt und Projekt-Kasten.
Geprüft  2026-10-07 — gegen ObjectPlacer.cs, TerrainConfig_Default.asset,
         TDD_NOTES.md und TDD.md (Messreihe)
Quelle   Projekte/Isor_Tower/TDD_NOTES.md, Knowledge-Ordner
Beispiel ObjectPlacer
Seite →  (noch nicht erfasst)
Seite ←  ProcGen/poisson-disc-verteilung.md
         (dort auch Offline-Kopie Seiten/2026-07-23-poisson-disc.html)
```

### 💡 Lernstück · GPU-Instancing
```
URL      https://claude.ai/code/artifact/0183966d-3132-4804-af82-83591ffe5f09
Stand    2026-08-24 — nachgezogen, im Paar mit Terrain & Gras: beide
         Widersprüche aufgelöst. Die 143-m-Herleitung bleibt als
         datierte Rechnung stehen, ein neuer Kasten erklärt die
         gebauten 32 m über den Engpass-Wechsel zu Dreiecken
         (TDD_NOTES 04.08.) und die Zelle als LOD-Einheit; 211.000 und
         190.000 sind als verschiedene Messstände ausgewiesen. LOD- und
         Render-Distanz stehen jetzt auf der Seite. Hausfarbwelt, die
         vier Diagramme über Klassen-Variablen mitgefärbt; Quellenzeile
         ergänzt.
Geprüft  2026-08-24 — Durchsicht des Altbestands vom 23.08., Befunde am
         24.08. nachgezogen. Beispiel-Code seitdem unverändert (git,
         Abgleich 2026-10-07)
Quelle   Projekte/Isor_Tower/TDD_NOTES.md, Knowledge-Ordner
Beispiel InstancedRenderer, GrassCellBuilder, GrassCell, GrassRenderProfile,
         GrassLodSelector, PlaceableRenderMode
Seite →  (noch nicht erfasst)
Seite ←  ProcGen/seed-statt-serialisieren.md,
         Unity/instancing-culling-zellengroesse.md
         (beide über die Offline-Kopie Seiten/2026-08-04-gras-instancing.html)
```

### 💡 Lernstück · Terrain-Fallen
```
URL      https://claude.ai/code/artifact/6241c560-1893-45ab-9f4f-aa71dbc01da6
Stand    2026-08-24 — nachgezogen: Hausfarbwelt (Palettentausch, SVGs
         über CSS-Variablen mitgefärbt), Regel-Kopf mit Stand-Stempel,
         Überholt-Kasten trägt die heutigen Asset-Werte samt der
         Wasser-Absicht (DECISIONS/Terrain_Mesh.md), Fußzeile nennt die
         führende Quelle. Erste Altbestand-Seite im Hausstil.
Geprüft  2026-08-24 — wie GPU-Instancing; Beispiel-Code seitdem
         unverändert (git, Abgleich 2026-10-07)
Quelle   Projekte/Isor_Tower/TDD_NOTES.md, Knowledge-Ordner
Beispiel MeshBuilder, HeightmapGenerator
Seite →  (noch nicht erfasst)
Seite ←  ProcGen/chunk-nahtlose-normalen.md
```

### 💡 Lernstück · Input-Reader
```
URL      https://claude.ai/code/artifact/20be8fc5-f9bf-4d49-8af5-bab3247bb6e3
Stand    2026-08-24 — nachgezogen: Hausfarbwelt (Neubau aus der hellen
         Fassung), die canceled-Aussage umgedreht und als Korrektur-
         Kasten mit dem echten EnableUI-Code belegt, Kette zeigt beide
         Maps, neu die gehaltene Taste (ReadValueAsButton) und der
         Beleg des normalized-Beispiels in PlayerMotor.Move().
Ruht     seit 2026-09-11
Quelle   Projekte/Isor_Tower/TDD_NOTES.md, Knowledge-Ordner
Beispiel PlayerInputReader, PlayerControls (.inputactions), GameController
Seite →  (noch nicht erfasst)
Seite ←  keine
```

### 💡 Lernstück · EditorWindow & MVP
```
URL      https://claude.ai/code/artifact/415afd2f-e1f4-4e9d-9517-0b8585f74ac6
Stand    2026-09-11 — erste gründliche Prüfung des Pflegetags, danach
         Neubau im Hausstil: „niemals `using UnityEditor`" auf „nur
         hinter `#if UNITY_EDITOR`" korrigiert (Beleg
         `GameController.QuitGame`), der direkte Blick der View aufs
         Model in Tafel und Text, der Prefab-Painter als lockerer
         gesetzter Schnitt ausgewiesen, die Model-Zeile um ObjectPlacer,
         PlacementExclusionFilter und InstancedRenderer ergänzt.
Ruht     seit 2026-09-11
Quelle   Projekte/Isor_Tower/TDD_NOTES.md, Knowledge-Ordner
Beispiel TerrainToolWindow, TerrainToolPresenter,
         PrefabPainterWindow, PrefabPainterPresenter, GameController
Seite →  System · Terrain & Gras
Seite ←  Patterns/mvp-model-view-presenter.md,
         Unity/editor-scripting-editorwindow.md
```

### 💡 Lernstück · Netzwerkgrundlagen
```
URL      https://claude.ai/code/artifact/1cb76a6f-f73f-420b-9781-35135354eb16
Stand    2026-08-26 — umbenannt (hieß „Multiplayer von Null") und um
         einen Nachtrag-Kasten ergänzt. Inhalt vom 2026-08-23,
         ungeprüft geblieben.
Herkunft Entstand am 2026-08-23 in einem Vorlauf **ohne Harness** und
         war deshalb bis heute in keinem Register. Titel und Nachtrag
         nachgezogen, der Lehrstoff unverändert.
Überholt Zwei Punkte, im Nachtrag-Kasten benannt: die Annahme eines neu
         aufgesetzten Projekts (entschieden wurde: gleiches Repo) und
         die Zeitschätzung, die nur die Netzwerkschicht rechnet.
Stil     Steht weiter in ihrer eigenen blaugrauen Fassung, nicht in der
         Hausfarbwelt — bewusste Abweichung von ARTIFACT_RULES →
         „Der Altbestand": Ein Neubau von 100 KB Lehrtext war der
         Umbenennung nicht angemessen. Fällig beim nächsten
         inhaltlichen Anfassen.
Bekannt  Gründlich geprüft am 2026-10-07, nicht nachgezogen (Isor: ruht
         wie NGO-Bausteine). Der Lehrstoff hält (UDP/TCP, Authority,
         Topologien, Relay, die meisten Zahlen). Offen:
         - Rechenfehler: „40 Objekte mehr, die Verbindung bricht" —
           tatsächlich ≈ 3,7 Mbit/s, 37 % von 10 Mbit/s.
         - Fall A ohne die 30 B Verpackung gerechnet (≈ 0,09 statt
           0,06 Mbit/s).
         - Der Nachtrag-Kasten nennt Punkte der NGO-Seite und die Seite
           `⚙️ Multiplayer` als führend.
         - Prediction, Determinismus, async-Backend und öffentliche
           Lobby sind vom Design 25.–28.08. überholt.
         - Unity/NGO ist von der Stack-Entscheidung überholt.
         Am Kontrollpunkt 02.11. mitentscheiden.
Ruht     seit 2026-10-07
Quelle   Projekte/Isor_Tower/DECISIONS/Multiplayer.md → „Verhältnis zum
         Vorlauf vom 2026-08-23/24"
Beispiel erklärt Netzwerktechnik allgemein: Latenz, Tick, UDP gegen TCP,
         Authority, Topologien, Relay und Lobby
Seite →  (noch nicht erfasst)
Seite ←  keine
```

### 💡 Lernstück · NGO-Bausteine
```
URL      https://claude.ai/code/artifact/7fa5f368-d3ee-4635-8e08-f87ce1b230a9
Stand    2026-08-26 — umbenannt (hieß „Multiplayer bauen") und um einen
         Nachtrag-Kasten ergänzt. Inhalt vom 2026-08-24, ungeprüft
         geblieben.
Herkunft wie die Seite darüber: Vorlauf ohne Harness, bis heute in
         keinem Register.
Überholt Der Umbauplan in Etappe 14 geht von einem neu aufgesetzten
         Projekt aus; entschieden wurde ein Neustart **im selben Repo**.
         Im Nachtrag-Kasten benannt.
Stil     wie die Seite darüber — eigene Fassung, nicht Hausfarbwelt.
Ruht     seit 2026-09-11
Quelle   Projekte/Isor_Tower/DECISIONS/Multiplayer.md → „Verhältnis zum
         Vorlauf vom 2026-08-23/24"
Beispiel vierzehn Etappen durch die NGO-Bausteine: NetworkObject,
         Ownership, NetworkVariable, RPC, Session, Determinismus
Seite →  Lernstück Netzwerkgrundlagen
Seite ←  keine
```

---

## 💡 Lernstück  — Schicht: Uni

### 💡 Lernstück · SAE-C++-Konventionen
```
URL      https://claude.ai/code/artifact/5ea67ac8-e377-46ba-8920-d21ef5508131
Stand    2026-10-07 — gründlich geprüft und nachgezogen (Zeile Geprüft).
         Vorher 2026-09-08 — neu, gebaut im Zug der Guidelines-Einpflege; Inhalt
         aus dem SAE-PDF (Version 05.09.2022) und den C++-Abschnitten
         der CODE_GUIDELINES vom selben Tag. Geltung am 2026-09-11
         nachgezogen (Pflegetag): auch der 3D-Model-Viewer
         (Dozenten-Auskunft vom 10.09.); der L1-Kasten „Heute Abend" ist
         durch eine Geltungstafel ersetzt.
Quelle   Kern/CODE_GUIDELINES.md → „C++ — welche Konvention wo gilt" und
         „C++ · Konsolenprojekt — SAE-Konvention (Pflicht)"; Original-PDF
         im Datenbaum unter 01_Uni\_Regelwerk\ (Kern/PFADE.md → DATENBAUM)
Beispiel keine Projekt-Klassen — die Code-Beispiele der Seite (CPlayer)
         sind synthetisch nach SAE-Muster. Angewandt: Lane Defender,
         Abgabestand (Release-Build 1.0.0, Repo V 0.0014), und Model-Viewer
Geprüft  2026-10-07 — gegen CODE_GUIDELINES, das SAE-PDF und Stichproben
         im Code; nachgezogen: Englisch gilt auch für Ausgaben,
         Debug-Kachel abgeschwächt (0xCC oder 0)
Seite →  keine
Seite ←  Cpp/sae-cpp-konventionen.md
         (dort auch Offline-Kopie Seiten/2026-09-08-sae-cpp-konventionen.html)
```

### 💡 Lernstück · Pointer & Referenzen
```
URL      https://claude.ai/code/artifact/38a61247-8221-4115-a5af-79822f94c5e9
Stand    2026-10-07 — gründlich geprüft und nachgezogen (Zeile Geprüft).
         Vorher 2026-09-13 — neu, gebaut nach Abschluss des Lern-Vorlaufs L3
         (Lane Defender): zwei Tafeln — Zettel tauschen gegen Haus
         besuchen, by value gegen const-Referenz — dazu nullptr-Wächter,
         die drei Pointer-Einsatzfälle und die Kostenregel als Tabelle.
         Offline-Kopie: Seiten/2026-09-13-cpp-pointer-referenzen.html
Quelle   Knowledge-Ordner: Cpp/pointer-hat-nie-den-wert.md und
         Cpp/referenz-reicht-die-hausnummer-durch.md
Beispiel Lane Defender, Abgabestand (Release-Build 1.0.0, Repo V 0.0014)
         — Output.h (PrintMessage auf const std::string&), Player.h
         (CSkill* m_pSkill), GameScene.cpp (vector<CEnemy*>, Wächter im
         Feuer-Zweig); dazu die L3-Übungen vom 12./13.09.
Geprüft  2026-10-07 — acht Befunde nachgezogen, darunter einer falsch:
         Der Skill-Slot hieß SpecialAttack* und galt als „vor dem ersten
         Boss-Sieg leer"; tatsächlich CSkill*, gefüllt per [4]-Kauf
Seite →  Lernstück C++-Funktionen & Überladung,
         Lernstück SAE-C++-Konventionen
Seite ←  Cpp/pointer-hat-nie-den-wert.md,
         Cpp/referenz-reicht-die-hausnummer-durch.md
```

### 💡 Lernstück · C++-Funktionen & Überladung
```
URL      https://claude.ai/code/artifact/1a3f534c-2b97-4f84-a81e-13ca4211f227
Stand    2026-10-07 — gründlich geprüft und nachgezogen (Zeile Geprüft).
         Vorher 2026-09-11 — neu, gebaut beim Abschluss von L2 Ü3 (Lane
         Defender): drei Tafeln — Wertübergabe by value, Prototyp gegen
         Definition (Semikolon), Überladungswahl mit der bool→1-Falle;
         dazu Default-Argumente und die double-Literal-Falle.
         Offline-Kopie: Seiten/2026-09-11-cpp-funktionen-ueberladung.html
Quelle   Knowledge-Ordner: Cpp/funktionen-bekommen-kopien.md und
         Cpp/ueberladung-nimmt-den-billigsten-weg.md
Beispiel Lane Defender, Abgabestand (Release-Build 1.0.0, Repo V 0.0014)
         — Output.h/Output.cpp; der LoseLives-Kasten und Tafel 3 als
         historischer Ü3-Stand (Commit e822709, 11.09.) gekennzeichnet
Geprüft  2026-10-07 — sieben Befunde nachgezogen: Code-Ort, Referenz-
         Ausnahme bei by value, Ränge nach dem Standard (Exact Match /
         Promotion / Conversion), Default-Argumente zählen bei der
         Anzahl mit. Der Überholt-Vermerk vom 13.09. ist damit erledigt
Seite →  Lernstück SAE-C++-Konventionen
Seite ←  Cpp/funktionen-bekommen-kopien.md,
         Cpp/ueberladung-nimmt-den-billigsten-weg.md
```

### 💡 Lernstück · Tick-Kollision
```
URL      https://claude.ai/artifact/VavXTzq3k7XjqsaaXm2QD9
Stand    2026-10-07 — gründlich geprüft und nachgezogen (Zeile Geprüft).
         Vorher 2026-09-29 — neu, gebaut als Erklär-Runde vor der
         M4-B2-Abnahme (Lane Defender): Tick-Reihenfolge mit beiden
         Prüfungen (Tafel 1), HandleCollisions als Treffer-Kette
         samt echtem Code (Tafel 2), die Platztausch-Falle gefangen
         gegen durchgetunnelt (Tafeln 3a/3b), Zahlen-Kacheln und
         der F5-Testbogen der Abnahme
Quelle   Knowledge-Ordner: Cpp/in-ticks-tunnelt-die-kollision.md
Beispiel Lane Defender, Abgabestand (Release-Build 1.0.0, Repo V 0.0014)
         — GameScene.cpp (HandleCollisions, Tick-Doppelruf) und Balance.h
Geprüft  2026-10-07 — Tafel 1 auf zwölf Stationen, Durchbruch-Preis je
         Gegner (Boss 5), Takt aus der Level-Tabelle, Tafel 3b neu: Sie
         zeigte einen Fall, den Prüfung 2 fängt, statt des echten
         Platztauschs, den nur Prüfung 1 fängt. Knowledge-Notiz: das
         Stepper-Versprechen auf feste Tafeln korrigiert
Seite →  📍 Status · Lane Defender M4-Design (Fußzeile)
Seite ←  Cpp/in-ticks-tunnelt-die-kollision.md
```

### 💡 Lernstück · Kompiliervorgang & Präprozessor
```
URL      https://claude.ai/artifact/2uiZN5dDKHy7qBzV1HEX1g
Stand    2026-10-07 — gründlich geprüft und nachgezogen (Zeile Geprüft).
         Vorher 2026-10-05 — neu, gebaut im Kurz-Konsult zu C++-Unterricht 2
         (Folien 4.1/4.2): Pipeline-Tafel mit Fehlerpräfixen (C…
         gegen LNK…, Anker LNK4098 aus Model-Viewer V1), die drei
         #define-Formen, Include-Schutz, MULTIPLY-Klammer-Falle als
         Zahlenbeispiel (2,67 gegen 0,67), drei Folien-Korrekturen
         (#elif, #pragma once, Leerzeichen-Regel), Unreal-Ausblick
         (UPROPERTY & Co. als Macros) und die Parken-Liste
         (Lexer/Parser/AST, .obj-Hexdump, STRINGIFY, Engine-DLL)
Quelle   Kern/LERNLOG.md (Eintrag vom 2026-10-05); Stoffgrundlage
         sind die SAE-Folien von Unterricht 2 — eine Knowledge-Notiz
         gibt es nicht (Knowledge-Frage am 2026-10-06 gestellt,
         Auswahl fiel auf die zwei OpenGL-Themen; der Stoff lebt auf
         der Seite und im LERNLOG)
Beispiel Model-Viewer V1 (LNK4098, GLFW als DLL) — Commit c5bcf1c,
         Update V 0.0001, 2026-10-04; Unterrichts-Code CppLesson2 liegt
         nicht im Bestand (gesucht 2026-10-07)
Geprüft  2026-10-07 — LNK4098 ist eine Warnung (LNK4xxx), kein Fehler;
         UHT und TOWER_API im Unreal-Ausblick ergänzt, #elseif
         präzisiert, Dateinamen main.cpp / Window.cpp
Seite →  💡 Lernstück · SAE-C++-Konventionen (Fußzeile)
Seite ←  💡 Marken statt Zeiger und
         💡 Shader-Pipeline & Fehlertexte (beide Fußzeile)
```

### 💡 Lernstück · Marken statt Zeiger
```
URL      https://claude.ai/artifact/HvvNAzt3vEW4KeGjsk5DNj
Stand    2026-10-07 — gründlich geprüft und nachgezogen (Zeile Geprüft).
         Vorher 2026-10-06 — neu, gebaut beim Sichern der V2-Session des
         Model-Viewers: Grenz-Tafel RAM gegen GPU, Marken-Kacheln
         (uint32_t, 0 als Flagge), Plural-API-Tabelle, Tafel „Weg
         der 36 Bytes" (Anschluss und Bind), RAII-Tabelle
         CShader/CMesh
Quelle   Knowledge/Grafik/opengl-zwei-welten-und-marken.md
Beispiel Model-Viewer V2 (Commit e428f94) — CShader und CMesh; V3
         (Commit 44302a5) ergänzt CTexture und die Kugel (8 floats je Ecke)
Geprüft  2026-10-07 — zwei Aussagen falsch: „immer im Plural" (Shader
         und Programme entstehen per Rückgabewert) und „eine Ressource je
         Klasse" (CMesh hat zwei). Dazu 36 Bytes als V2-Beispiel, keine
         Lücken-Garantie, CTexture. Knowledge-Notiz mitkorrigiert
Seite →  💡 Shader-Pipeline & Fehlertexte und
         💡 Kompiliervorgang & Präprozessor (Fußzeile)
Seite ←  Grafik/opengl-zwei-welten-und-marken.md
```

### 💡 Lernstück · Shader-Pipeline & Fehlertexte
```
URL      https://claude.ai/artifact/WsY2ratacwT59ZQp2Ux4xE
Stand    2026-10-07 — gründlich geprüft und nachgezogen (Zeile Geprüft).
         Vorher 2026-10-06 — neu, gebaut beim Sichern der V2-Session des
         Model-Viewers: Pipeline-Tafel mit fünf Stationen und den
         Läufe-Kacheln (3 gegen ~115.000), beide triangle-Dateien
         als Rezept, Compiler-Tabelle MSBuild gegen Treiber,
         Anatomie-Tafel „0(5)" samt Stolperzeilen-Merksatz,
         Wächterkette bis exit −1
Quelle   Knowledge/Grafik/shader-pipeline-und-fehlertexte.md
Beispiel Model-Viewer V2 (Commit e428f94) — CShader und
         Shaders/triangle.vert|.frag; ein Kasten zeigt, was V3 (Commit
         44302a5) am Rezept ändert
Geprüft  2026-10-07 — Rezept als V2-Stand gekennzeichnet, w-Division vor
         dem Rasterizer, Fragments statt Pixel samt Per-Fragment-Tests.
         Knowledge-Notiz: aPos → a_Position
Seite →  💡 Marken statt Zeiger und
         💡 Kompiliervorgang & Präprozessor (Fußzeile)
Seite ←  Grafik/shader-pipeline-und-fehlertexte.md
```

### 💡 Lernstück · Datenbanken-Grundlagen
```
URL      https://claude.ai/artifact/G3sXWTg2XCiQ7pgEKUBmvM
Stand    2026-12-08 — neu, gebaut direkt nach der Privatstunde zur
         SAE-Einheit 1 („Datenbanken für Games I"): sieben Tafeln
         (SQLite gegen Server, Tabelle beschriftet, SELECT-Satzbau,
         Transaktion mit Absturz, Dungeon-Loot-Schema, Chen-Legende,
         Übungs-ER-Diagramm gelöst), dazu Constraint-, ACID- und
         ON-DELETE-Tabellen und die DB-Browser-Anleitung
Quelle   SAE-Folien „Datenbanken für Games I", Einheit 1 + Live-Session
         vom 2026-12-08 — eine Knowledge-Notiz gibt es noch nicht
         (Knowledge-Frage kommt beim Sichern dieser Session)
Beispiel dungeon_loot.db im Datenbaum unter
         01_Uni\Semester_3\Unterricht\Datenbanken\
         (Kern/PFADE.md → DATENBAUM) —
         Endstand der Stunde (items 3/4/5 mit Lücken 1+2, Brakus
         600 Gold gildenlos, Gilde „Order By Chaos", zwei Slots)
Seite →  keine
Seite ←  keine
```

---

## ⚙️ System  — Schicht: Kern (der Harness selbst)

### ⚙️ System · Harness
```
URL      https://claude.ai/code/artifact/42f2b4ac-aacb-45eb-8911-55eb7769c459
Stand    2026-09-11 — nachgezogen auf Version 2.1.0 (Pflegetag, fällig
         seit dem 2026-08-27): Erststart, Prüfung 9 samt Hinweisen,
         sechster Befehl, Auslieferung ohne fremde Geschichte,
         Revier-Regel, Zahlen neu gezählt; dazu ein Abschnitt, was seit
         2.1.0 ohne neue Nummer dazukam.
Überholt Sammelstelle bis zur nächsten Harness-Version (Regel unten):
         - 2026-10-07, Pflegetag: Die gründliche Prüfung wählt nicht
           mehr nach ältestem Stand, sondern nie geprüfte Seiten oder
           solche mit geänderter Quelle.
         - Neue Index-Zeilen `Geprüft`, `Bekannt` und `Abgeschlossen`.
         - Lernstücke nennen ihren Beispiel-Code mit Versionsstand.
         - Der Kontrollpunkt für die ruhenden Seiten liegt am 02.11.
         Quelle: DECISIONS 2026-10-07.
Quelle   CLAUDE.md, Kern/WORKFLOW.md, DOC_RULES.md, VERSIONIERUNG.md,
         DECISIONS.md
Skripte  keine Unity-Skripte; die Seite beschreibt die Harness-Dateien,
         die Befehle unter Kern/Befehle/ und Kern/Werkzeuge/pruefen.py
Bilder   Tafel 5 gibt Kern/Bilder/hook_sessionstart.svg wieder —
         hochkant und in der Hausfarbwelt neu gezeichnet, weil die
         Originalskizze quer und hell ist. Original bleibt die Datei.
Seite →  keine
Seite ←  keine
```
Die Seite beschreibt den Harness in seinem **aktuellen** Zustand und wird
**bei jeder neuen Harness-Version nachgezogen** — sie ist damit die
einzige Seite, deren Stand an der Versionsnummer hängt statt am
Sonntagsabgleich (`Kern/VERSIONIERUNG.md`). Gebaut wird sie erst, wenn
der Kern nach der Abnahme steht; vorher beschriebe sie eine Baustelle.

**Was ohne neue Versionsnummer passiert** *(ergänzt 2026-08-26)*: Der
Harness ändert sich auch, ohne dass die Versionsnummer steigt — sie misst
Verträglichkeit, nicht Umfang. Die Seite wird dafür **nicht** neu gebaut;
stattdessen sammelt die Zeile `Überholt` oben jede bekannte Abweichung,
sobald sie entsteht. Die nächste Nachziehung bekommt so eine Liste statt
einer Suche. Ausgelöst wird der Eintrag vom Review-Gate
(`CODE_GUIDELINES.md` → Artifact-Check), das beim Anfassen eines Skripts
ohnehin fragt, welche Seite dadurch veraltet. Anlass: Prüfung 8 am
2026-08-26 — das Review-Gate verlangte Nachziehen, die Regel darüber
verbot es, und für den Zwischenfall gab es keinen Weg.

---

## ⚙️ System  — Schicht: Stream (Datenbaum)

### ⚙️ System · Discord RosiDev
```
URL      https://claude.ai/artifact/EMow8xUF2Bjg7Fr8MivbWz
Stand    2026-11-29 — neu, gebaut am Ende der Discord-Bau-Session
         (Isors Wunsch nach einer Überblicksseite): Kanalbaum mit
         Sichtbarkeiten (Tafel 1), Rollen-Tabelle, Neulings-Weg
         (Tafel 2), Automatik-Karten (carl-bot, Streamcord,
         Twitch-Sync → Rosi Club, AutoMod, Impressum-Webhook),
         Betriebs-Handgriffe und die offenen Punkte der Session.
Quelle   06_Stream\STREAMLOG.md im Datenbaum (Kern/PFADE.md →
         DATENBAUM), Abschnitt „Discord-Server — Design" samt
         Bau-Stand 2026-11-29
Skripte  keine — die Seite beschreibt den Discord-Server, nicht Code;
         sie veraltet, wenn Struktur, Rollen oder Bots sich ändern
Seite →  keine
Seite ←  keine
```

---

## 🎨 Muster  — Schicht: Kern

Keine eigene Gattung, sondern eine Seite, die zufällig als Beleg dient:
`ARTIFACT_RULES.md` → „Gestaltung" verweist auf sie als Herkunft der
Farbwelt. Sie wird deshalb **nicht** nachgezogen und bleibt als Stand vom
2026-08-16 stehen.

### Isor's Tower Menü-Politur
```
URL      https://claude.ai/code/artifact/5d644461-e354-41e5-be11-9bfbed6c6f7d
Stand    2026-08-16 — Entwurfsstand, wird nicht nachgezogen
Quelle   Projekte/Isor_Tower/DECISIONS/UI.md, .../LOG.md
Skripte  MainMenuController, PauseMenuController, GameSettings, HudRoot
Seite →  keine
Seite ←  Kern/ARTIFACT_RULES.md, Abschnitt „Gestaltung"
```

---

## Nicht geführte Seiten

Veröffentlicht, aber kein Teil des Harness. Sie stehen hier nur, damit
der Abgleich gegen die Veröffentlichungsliste sie nicht jede Woche neu
meldet — ein Register muss vollständig sein (`DOC_RULES.md`,
Abschnitt 8).

| ID | Titel | seit | Grund |
|---|---|---|---|
| `fc15275b-…` | Fenominal Duftliste | 2026-08-31 | privat, ohne Projektbezug — beim Abgleich am 2026-09-11 aufgefallen |
| `aa76bbca-…` | R50 Rogue Layout | 2026-10-05 | privat, Aufstellung in einem Handyspiel — beim Abgleich am 2026-10-07 aufgefallen |

---

## Gelöschte Seiten

Damit nachvollziehbar bleibt, warum eine ID ins Leere zeigt.

| ID | war | gelöscht | Rest |
|---|---|---|---|
| `cd2c6331-…` | Village spielbar | 2026-08-09 | Offline-Kopie `Seiten/2026-07-30-village-spielbar.html` |
| `0dd96ec7-…` | große Uni-Seite der Session 2026-07-16/17 | unbekannt | keine Kopie; kein Nachfolger (Isor, 2026-08-25) — nichts zeigt auf die ID, der Stoff lebt in den Lernstück-Seiten |
| `d5e30d97-…` | 🗑 Löschen · Wo das Projekt steht (Stand 2026-08-23, seit 2026-09-11 auf 🗑) | zwischen 2026-09-11 und 2026-10-07 | keine Kopie; Nachfolger `📍 Status · Semester 3`. Beim Abgleich am 2026-10-07 nicht mehr erreichbar, nichts im Knowledge zeigt auf die ID |

---

Offene Punkte zu diesem Bestand stehen in `Kern/ROADMAP.md` — ein
Verzeichnis besitzt den Bestand, nicht die Arbeit daran.

Kein Stand-Stempel für den Index als Ganzes: Er hätte keine Prüfung, die
ihn kontrolliert, und war zuletzt zehn Tage falsch (`DOC_RULES.md`,
Abschnitt 7). Die Stempel der einzelnen Seiten bleiben — die prüft der
Sonntagsabgleich.
