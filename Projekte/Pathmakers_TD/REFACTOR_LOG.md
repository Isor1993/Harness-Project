# REFACTOR_LOG.md — Protokoll der Refactor-Runde

Ownership: Nur das Protokoll der Prototyp-Refactor-Runde (gestartet
2026-11-19) — die Rundenregeln und je Skript die Befunde, die
Entscheidung dazu und was geändert wurde: das Rohmaterial für die
Fragerunde am Rundenende. Große Architektur-Entscheidungen besitzen
weiterhin `DECISIONS.md`, datierte Ereignisse `LOG.md`, die offenen
Posten `ROADMAP.md` → „P-R · Refactor-Merkliste".
Format: `## Block <Nr> · <Titel>` in Bearbeitungsreihenfolge, darunter
je Skript `### <Skriptname>` mit **Befunde**, **Entschieden**,
**Geändert** — geschrieben direkt nach dem Skript, nicht am Ende.

## Rundenregeln (entschieden 2026-11-19)

- **Gegenstand:** nur die Gameszene. Menü und Join bleiben unangetastet
  (die Systeme UI, GameFlow sowie Lobby/Relay in Networking).
- **Reihenfolge: Datenkern zuerst** — dem Datenfluss von unten nach
  oben folgend, damit Umbenennungen unten auf alles Spätere wirken:
  1. Weg-Datenkern — PathGrid, CellContent, PathTileView,
     PathConnectivity, DefaultPathBuilder, WanderRouter
  2. Netz & Match — PathGridNet, MatchSetup, PlayerSpawner
  3. Bau-Werkzeug — BuildModeController, BuildOrderQueue, TileGhost
  4. Player — ClickCommandInput, PlayerMotor, StrategyCamera,
     ClickMarker
  5. Monster — MonsterDefinition, Monster, MonsterSpawner; dabei die
     16 Monster als Kapseln und die Verhaltens-Schnittstelle
  6. Türme — VillageArcher, TowerNet, TowerDefinition; dabei
     Basisklasse „Sucher" plus Austeil-Verhalten (Strategy)
  7. Spielzustand — GameClock, LivesBoard, ResourceBoard; dabei
     Wellenende-Kriterium tauschbar, Diamanten-Quelle als Komponente,
     Statistik-Sammelstelle
  8. Anzeige & Senden — SendBuilding, SendBuildingSelector, die
     HUD-Panels, ActiveUiMode
- **Arbeitsteilung:** Umbenennen macht Isor selbst in der IDE (die
  zieht die Abhängigkeiten mit); Fleißarbeit schreibt Claude; ob neuer
  Code gemeinsam oder von Isor entsteht, wird je Skript spontan
  entschieden. Ablauf je Skript: Isor geht es durch und benennt, was
  er ändern will → Diskussion → Änderung → Eintrag hier.
- **Build-Marke:** Kein Zwischenbuild vor dem Refactor — die Marke
  V 0.0.005 übernimmt der Abgabe-Build (klärt den offenen Punkt aus
  `PLAN.md` → „Für die nächste Session").
- **Abschluss:** eine Fragerunde (Quiz) aus diesem Protokoll als
  Verständnis-Test.
- **Block 6 im Solo-Modus** *(ergänzt 2026-12-07)*: Abweichend von
  der Arbeitsteilung oben baut Isor in Block 6 allen Code selbst von
  der leeren Datei; Claude liefert vorab den visuellen Bauplan und
  danach Hilfe nur auf Zuruf in Stufen, Review je fertig gemeldeter
  Station. Zuschnitt und Begründung: DECISIONS → „2026-12-07 —
  Block 6 im Solo-Modus".

## Zeiten (Schätzungen, bis Grindstone nachgeprüft ist)

- 2026-11-19: ~3 h (Isors faire Schätzung, davon ~2 h aktiv) —
  PathGrid-Durchgang samt Rename, GameLog-Grundstein, TileView.
  **Nicht in Grindstone getrackt** — Nachtrag prüfen, bevor die
  Zeiten in `ABGABE_NOTIZEN.md` wandern.
- 2026-11-21: ~4 h (15:45–19:47, provisorisch gestoppt, enthält etwas
  Mikrofon-Nebenzeit) — PathConnectivity, RoutePlanner,
  DefaultPathBuilder, Schlussprüfung und Fragerunde. **Block 1 damit
  gesamt ≈ 7 h.**
- 2026-11-21 (Abend): ~2 h (Isors Schätzung, bis ~22:45; mit
  Nebenthemen eher 3) — Block 2 komplett: BuildGridNetMessenger,
  MatchSetup, PlayerSpawner, GameLog-Stempel, Schlussprüfung und
  Fragerunde. **Nicht in Grindstone getrackt.**
- 2026-11-22: 2 h 44 (Isors Messung) — Block 3 komplett:
  BuildModeController samt Stationen-Durchgang, BuildOrderQueue,
  beide Boten auf Instance, TowerNet-Rename vorgezogen, TileGhost,
  Schlussprüfung und Fragerunde.
- 2026-11-22: 1 h 11 (Isors Messung) — Block 4 komplett: vier
  Player-Skripte, Kamera-Zerlegung, Marker-Leak, Sichttest und
  Fragerunde.
- 2026-11-22: ~1 h (Isors Messung) — Block 5 komplett: Monster-Trio,
  16 Platzhalter-Assets, Grau/Gold netzweit, Naht, Sichttest und
  Fragerunde. Schneller, weil die Schreibarbeit planmäßig bei Claude
  lag.
- 2026-12-11: 0 h 50 (Grindstone) — Block-6-Einstieg: Bauplan-Tafel,
  Regler bestätigt, Architektur-Gespräch, erste Klassen-Hüllen.
- 2026-12-12: 3 h 00 (Grindstone) — Block 6 Muster-Phase komplett:
  TowerBase, Obertyp, SingleTarget-Erbe, Umstöpseln samt Sichttest,
  Review-Pass. **Block 6 bisher ≈ 3 h 50**; die Solo-Posten kommen
  noch dazu.
- 2026-12-12: 0 h 43 + 0 h 44 (Grindstone, zwei Slices) — Area-Station
  solo samt Gizmo-Hook und Review; Chain-Station (Umbenennung
  MultiShot→Chain, Raycast-Versuch und Debugging solo, Fertigbau
  Claude), Startgold-Handgriff, Unity-Neustart-Falle.
  **Block 6 bisher ≈ 5 h 17.**
- 2026-12-13: 3 h 07 (Grindstone) — Slow-Vorbau: Design-Runde
  Status-Effekte, Stationen 1–4 (Instanz-Basis, SlowEffect,
  Steckbrief-Basis, Slow-Steckbrief samt Asset), nach dem
  Überlast-Gespräch im geführten Einzel-Handgriff-Format.
  **Block 6 bisher ≈ 8 h 24.**

## Querschnitt — Posten außerhalb der Block-Folge

### GameLog.cs (neu, 2026-11-19)

**Anlass** (Isor): Fehlerquellen sollen ab jetzt im Hintergrund
geloggt werden — Datei auf dem Client, je Spielstart neu, zum
Schicken in den Playtests; der Grundstein jetzt, das richtige System
später.

**Entschieden:** Eigene statische Klasse `GameLog` in
`Scripts/Diagnostic/` statt `Debug.Log` (die Guidelines verbieten
Debug-Logs im Build — die Datei ist der regelkonforme Weg) und statt
Unitys `Player.log` (ungefiltert, im Editor leer). Zuschnitt:
`persistentDataPath/game.log`, eine Vorgänger-Generation
`game-prev.log` (Absturz-plus-Neustart-Falle), Kopfzeile mit Version/
Datum/Plattform, Stufen Info/Warn/Error mit Zeitstempel,
`Application.logMessageReceived`-Haken fängt alle Exceptions und
Errors app-weit, Start automatisch per `RuntimeInitializeOnLoadMethod`
(deckt Menü und Lobby mit ab, kein Szenen-Wiring). **Statisch als
benannte Ausnahme** von „keine Statics": reiner Querschnitts-Abfluss
ohne Spielzustand — Eintrag dazu beim Sichern in die DECISIONS.
Benennung Claude-deklariert (Werkzeug-Politik), Isor nimmt per
Code-Durchgang ab.
**Nachtrag 2026-11-19** (Isors Einwand „gut versteckt"): Ablageort
geändert auf `Logs/` **neben dem Spiel** — über
`Application.dataPath + /../Logs` landet das im Editor in der
Projektwurzel (gitignoriert; `Assets/` ist tabu, Unity würde die
Datei importieren) und im Build neben der EXE. `persistentDataPath`
bleibt als Rückfallebene für schreibgeschützte Installationsorte
(Program-Files-Fall).

**Geändert** (Claude): Klasse komplett neu geschrieben. **Offen:**
eigene Info-/Error-Zeilen werden je Skript beim Refactor-Durchgang
verdrahtet (Netz-Kontext Host/Client + Game-Id als Info-Zeile, sobald
Block 2 am MatchSetup vorbeikommt); späterer Ausbau (Log-Knopf,
Client-Logs zum Host) erst bei Bedarf. Erster Lauf bestanden am
2026-11-19 (Kopfzeile im Editor geprüft).
**Nachtrag 2026-11-21** (Block 2): Absender-Stempel eingebaut — jede
Zeile trägt `[Klassenname]`, vom Compiler über `[CallerFilePath]`
gefüllt, Helfer `TagSender`; kein Aufrufer geändert. Die
Netz-Kontext-Zeile ist mit dem MatchSetup-Durchgang erledigt (siehe
Block 2). Endabnahme der Klasse am Rundenende als ROADMAP-Posten
notiert (P-R). Merkposten für den
Abgabe-Build: Das Versions-Feld in den Player Settings steht noch auf
0.0.003 und muss beim Bauen auf 0.0.005 — die Kopfzeile meldet sonst
den falschen Build.

## Block 1 · Weg-Datenkern

Quer zum Block, am 2026-11-19 festgehalten: Die Artifact-Seite
„⚙️ System · Code-Lageplan" führt alle Skripte dieser Runde — der
Nachzug passiert **gesammelt am Rundenende**, nicht je Skript, weil
die Umbenennungen erst nach und nach landen.

### PathGrid.cs

**Befunde** (Isors Durchgang): `OnDrawGizmos` zu dicht, Schleifen ohne
benannte Trennung; `CellSize` als Block-Property statt einzeilig; der
Klassenname passt seit dem CellContent-Umbau nicht mehr („ist unser
Spielbrett, nicht nur der Path"); Frage, ob die Sperre als
CellContent-Wert vereinfachbar ist; Idee, Kacheln als eigene Klasse
mit Daten zu führen.

**Entschieden** (2026-11-19):
- **Umbenennung → `BuildGrid`** (Isor per IDE). „GameBoard" bewusst
  verworfen: „Board" ist die Familie der netz-weiten Bretter
  (LivesBoard, ResourceBoard), dieses Objekt gibt es viermal und
  lokal. Nebeneffekt: Die Path*-Namensfamilie (P-R-Posten) entzerrt
  sich — übrig bleiben Path-Namen, die wirklich Weg bedeuten;
  `PathGridNet` zieht in Block 2 nach.
- **Sperr-Liste bleibt.** Ein CellContent-Wert `Locked` bräche
  `HasTile` an Ein-/Ausgangszelle (tragen Kachel UND Sperre) und
  damit das Distanzfeld; „was steht da" und „darf es weg" sind zwei
  Fragen mit zwei Besitzern.
- **Kachel-Daten-Naht benannt statt gebaut:** Kommen Kacheln mit
  eigenen Daten (Upgrade-Stufe, Slow-Fläche — laut GDD-Entwurf
  2026-11-18 Erweiterung nächstes Semester), entsteht eine eigene
  Tabelle Zellindex → Kachel-Daten neben der Bau-Tabelle; das Enum
  bleibt die Netz-Wahrheit.
- `_tileHeight` behält den Namen — er benennt die Sache (physische
  Höhe), die Verwendung als Versatz trägt `TranslateToSurfacePos`.
  Merkposten für die ganze Runde: Feld-Umbenennungen brauchen
  `[FormerlySerializedAs]`, sonst verliert der Inspector den Wert.

**Geändert** (Claude, 2026-11-19): `OnDrawGizmos` in die Helfer
`DrawGridLines`/`DrawOccupiedCells` zerlegt; `CellSize`
expression-bodied; `LockCell` fängt doppeltes Locken ab;
Header-History nachgezogen. **Rename erledigt am 2026-11-19** —
Isor hat Datei und Klasse in Unity und der IDE umbenannt, Claude den
Datei-Header nachgezogen. Offen bleibt nur der `PathGridNet`-Namenszug
in Block 2; Kommentar-Erwähnungen von „PathGrid" in den übrigen
Block-Skripten werden beim jeweiligen Durchgang mitgezogen.

### PathTileView.cs

**Befunde** (Isors Durchgang, 2026-11-19): `PlaceTile` zu dicht —
die Skalier- und Positions-Rechnung verdeckt den Ablauf; Namensfrage
„ist das noch eine View, und stimmt das Path noch?"; die
SetInvalidTint-Logik (Early-Out) beim Lesen selbst aufgelöst.
Korrektur dabei: `_invalidStrength` ist der Lerp-Mischfaktor Richtung
Warnfarbe, kein Alpha.

**Entschieden** (2026-11-19):
- **Umbenennung → `TileView`** (Isor per IDE). Das „View" bleibt —
  die Klasse ist reine Anzeige nach dem MVP-Denkmodell: keine eigene
  Wahrheit, keine Entscheidung, immer von außen gerufen, damit es
  genau einen Schreibweg auf Tabelle + Anzeige gibt. Nur das
  „Path"-Präfix trägt seit dem BuildGrid-Rename nichts mehr;
  „BuildGridView" verworfen, weil die Klasse nur Kacheln zeigt,
  nicht die Türme der Tabelle.
- Keine GameLog-Zeilen hier: Die stillen No-Ops (doppeltes Place,
  Remove ohne Kachel) sind gewollte normale Antworten.

**Geändert** (Claude, 2026-11-19): Skalieren/Positionieren aus
`PlaceTile` in den Helfer `FitToCell` gezogen; Methoden-Reihenfolge
auf die Guidelines gebracht (public oben, private unten —
`GetInvalidTintColor` stand mittendrin); Header-Erwähnungen von
PathGrid auf BuildGrid nachgezogen. **Rename erledigt am
2026-11-19** (Isor, Unity + IDE); Header von Claude nachgezogen.
Festgehalten dazu der GameLog-Maßstab je Skript: Exceptions fängt
der Haken, eigene Zeilen nur wo das Spiel Probleme leise verkraftet,
reine Anzeige/Mathe loggt nicht.

### PathConnectivity.cs

**Befunde** (Isors Tiefen-Durchgang 2026-11-21): BuildDistanceField,
CollectReachableCells und CanReachExit zu dicht, der
Vier-Nachbarn-Block stand dreimal wortgleich im Code; die Clamp in
GetEntryCell/GetExitCell verschiebt ohne Nachprüfung (Isors eigener
Fund); CanReachExit recycelt den Parameter `from` als Laufzeiger
(Isors Verwirrung war das Symptom); die Rückgabe „leeres Dictionary
statt null" wurde hinterfragt; OnDrawGizmos-Schleife als
Helfer-Kandidat. Die BFS-Kernzeile (`distances[cell] + 1`) über die
Paar-Invariante samt Zahlenbeispiel geklärt; den Doppel-Check am
Schleifenende hat Isor selbst aufgelöst.

**Entschieden** (2026-11-21):
- **Directions-Offsets statt Nachbar-Arrays** — der beste Schnitt
  war Löschen, nicht Auslagern (Muster aus dem WanderRouter).
- **FloodFrom als einziger Flut-Kern** (Isors Entscheid nach
  Folgen-Abwägung): CollectReachableCells und CanReachExit werden
  dünne Fragen davor. Preis bewusst bezahlt: Der frühe Abbruch von
  CanReachExit entfällt — bei ein paar hundert Zellen je Rig und
  Einzelereignis-Aufrufern unmessbar; zurückholen, falls die Methode
  je in einen Frame-Takt wandert. Nebeneffekt: der P3-Posten
  „CollectReachableCells List → HashSet" ist miterledigt.
- **Clamp mit Nachprüfung + GameLog.Warning** (verschobener Marker
  wird im Log beweisbar); zweite Warning am Exit-ohne-Kachel-Guard
  in BuildDistanceField (gesperrte Zelle dürfte nie kachellos sein).
- Name **PathConnectivity bleibt** — hier bedeutet Path wirklich Weg.

**Geändert** (Claude, 2026-11-21): Directions-Array; BuildDistanceField
auf Offsets; FloodFrom neu, CanReachExit als Einzeiler davor,
CollectReachableCells als HashSet-Einzeiler; DrawReachableOverlay aus
OnDrawGizmos gezogen; Methoden-Reihenfolge auf die Hausregel
(Unity-Event oben, Privates unten); Header nachgezogen. **Sichttest
bestanden am 2026-11-21** (Abriss → Overlay reißt ab und Kacheln
färben rot, Wiederaufbau → blau); dabei als Nebenfund geklärt: Die
blauen Flächen in der Game-View waren die NavMesh-Anzeige des
Navigations-Systems, kein Gizmo unserer Skripte (per
Einzeln-Ausschalten isoliert). **Offen:** nur noch die
Directions-Dopplung mit dem WanderRouter — bei dessen Durchgang
entscheiden, ob BuildGrid sie zentral besitzt. *(Entschieden beim
RoutePlanner-Durchgang, siehe dort: zentral als
`BuildGrid.NEIGHBOR_DIRECTIONS`.)*

### WanderRouter.cs → RoutePlanner.cs

**Befunde** (Isors Durchgang, 2026-11-21): Klassenname konserviert das
abgelöste Wander-Modell (Lauf-Regel-Entscheid 2026-11-08); BuildRoute
zu lang; Schreibweise des Richtungs-Arrays konventionslos (PascalCase
neben `_noBlockedCells` — Isors Frage „warum großgeschrieben?");
dazu Verständnis-Durchgang ForkMemory/Modulo und Minus-1-Sieb.

**Entschieden** (2026-11-21):
- **Umbenennung → `RoutePlanner`** (Isor per Unity + IDE; benennt die
  heutige Tätigkeit — kürzeste Routen planen — statt des alten
  Modells).
- **Richtungs-Array zentral ins BuildGrid** als
  `NEIGHBOR_DIRECTIONS` (nach Folgen-Erklärung auf Isors Zuruf):
  Die Nachbar-Frage gehört dem Gitter; eine Wahrheit statt zwei
  Kopien. SCREAMING_SNAKE, weil Konstante dem Sinn nach (ein Array
  kann kein `const` sein, `static readonly` ist der Ersatz). Erst
  `CARDINAL_DIRECTIONS`, auf Isors Einwand umbenannt — „cardinal"
  kann er nicht verteidigen, und der Verteidigungs-Maßstab schlägt
  den Fachbegriff.
- **BuildRoute-Schnitt, Isors Benennung** (mit Schärfung):
  `CollectRouteCells` (Zellen-Lauf; sein „CandidateList" benannte
  die Zutat statt des Ergebnisses — die Collect-Familie des
  Projekts übernommen) und `ConvertToSurfaceWaypoints` (sein
  „BuildWaypointsList Surface Position", entschlackt). BuildRoute
  ist jetzt ein Zweizeiler; die Gerade-Linie-Regel wohnt im
  Zellen-Lauf und hängt die Ausgangs-**Zelle** an (gleiche Wirkung
  wie vorher der Wegpunkt).
- **GameLog.Warning an der Gerade-Linie-Regel** (Route erreicht den
  Ausgang nicht → Abbruch-Zelle steht im Log).

**Geändert** (Claude, 2026-11-21): Schnitt, Umzug des Arrays samt
Umbenennung in drei Dateien, Warning, Header. Rename-Prüfung nach
Isors Versehen: Bestand sauber — eine Klasse, MonsterSpawner-Referenz
vom IDE-Refactor mitgezogen. **Sichttest bestanden am 2026-11-21**
(Monster läuft normal, Gabelung splittet, nach Abriss laufen laufende
Monster ihre geplante Route zu Ende — erwartet, Routen entstehen beim
Spawn). Dabei Isors eigener Design-Fund: Abriss während lebender
Monster = Exploit-Kandidat (Erstattung kassieren, Route läuft
trotzdem) — als Prüf-Merkposten an `ROADMAP.md` → „P2 · Playtests
und Erkenntnis-PDF" übergeben.

### DefaultPathBuilder.cs

**Durchgang Isor, 2026-11-21: kein Befund** — Name „passt perfekt",
Zuschnitt (Startweg einmalig in `Start`, keine Befehls-Steuerung
nötig) bestätigt, Klasse bleibt unangefasst. Kein Befund ist auch
ein Ergebnis. Der Rig-Vertrag (Marker auf derselben Zeile, x-Achse)
ist über die Clamp-Warnings in PathConnectivity bereits abgesichert.

**Damit ist Block 1 · Weg-Datenkern abgeschlossen (2026-11-21):**
BuildGrid, TileView, PathConnectivity, RoutePlanner umgebaut und
sichtgeprüft, DefaultPathBuilder bewusst unverändert, CellContent
unangetastet. Querschnitt-Gewinne des Blocks: GameLog verdrahtet
(vier Warning-Stellen), NEIGHBOR_DIRECTIONS zentral, Flut-Kern
vereinheitlicht.


**Schlussprüfung + Fragerunde Block 1 (2026-11-21):** Claude hat alle
sechs Dateien gegengelesen — fünf sauber, im RoutePlanner fünf
Kosmetik-Stellen bereinigt (Leerzeilen, Leerzeichen in
Dictionary-Typen, `distance`→`distances`, `wayPoints`→`waypoints`).
Fragerunde (3 Fragen): Distanzfeld-Richtung und Gabelungs-Gedächtnis
saßen, bei der Grenzfrage (IsOccupied/HasTile außerhalb) rutschte die
Begründung in den Rig-Vertrag der Spawn-Marker — Unterscheidung
„sichere Antwort je Fragesteller" nachgeschärft. Block-2-Start
(PathGridNet, MatchSetup, PlayerSpawner) in neuer Session.

## Block 2 · Netz & Match

Zeitlage beim Blockstart entschieden (2026-11-21, Auftrag aus
`PLAN.md`): weiterarbeiten und kurzfristig steuern statt jetzt kürzen.
Fixpunkt ist die Abgabe Fr 27.11. mit GDD und Pitch-Präsentation —
Beginn dafür spätestens Mi 25.11.; der Build darf nachrutschen
(Wochenend-Reserve 27.–29.11. als Notfall benannt).

### PathGridNet.cs → BuildGridNetMessenger.cs

**Befunde** (Isors Durchgang, 2026-11-21): Klassenname trug doppeltes
Alt-Erbe — „PathGrid" (seit dem BuildGrid-Rename falsch) und ein
„Net", das die Rolle nicht sagt; Verständnis-Durchgang
Request/Announce samt NetworkObject-Modell und Rpc-Namenszwang;
Stolperstelle `List<Vector2Int>[]` (Array **aus** Listen — Typ von
hinten lesen) und `<=` in der Rollback-Schleife als `<` gelesen; Idee,
die Guards in eine Prüf-Methode zu ziehen; Frage nach der Reihenfolge
AddTiles vor Announce; Leerzeilen Prüfen/Ausführen selbst gesetzt;
nach dem ersten Sichttest die Log-Zeilen als zu kryptisch befunden.

**Entschieden** (2026-11-21):
- **Umbenennung → `BuildGridNetMessenger`** (Isor per Unity + IDE).
  „NetMessenger" benennt die Rolle Netz-Bote; das „Net" bleibt
  bewusst drin, weil es gegen künftige Message-Sorten abgrenzt
  (Ingame-Chat, Steam) und den späteren Transport-Tausch zu Steam
  überlebt. Verworfen: `BuildGridNet` (Rolle zu dünn), `BuildNet`/
  `BuildMessenger` (Isors Lese-Stolperer bzw. Chat-Kollision),
  `GridBuildNetMessenger` (Familienname `BuildGrid` muss am Stück
  suchbar bleiben). **Folgeposten Block 6: `TowerNet` →
  `TowerNetMessenger`**, eine Konvention statt zwei.
- **Guard-Extraktion verworfen** („overengineert"): Guard Clauses
  bleiben inline, `TryPayTiles` ist Buchung, kein Check. Reihenfolge
  Kasse-vor-Ansage bleibt — funktional egal (gleiche Server-Methode),
  Symmetrie Place/Remove.
- **ID-Wort ist `rigId`** (konkret, kollidiert weder mit clientId
  noch mit dem Match als „Game"): `GetGameId` → `GetRigId` (Isor per
  IDE, Aufrufer mitgezogen). Restliche gameId-Vorkommen (142 in 13
  Dateien gezählt) wandern je Block-Durchgang; MatchSetup (25) und
  PlayerSpawner als Nächste.
- **GameLog ausführlich** (Isors Maßstab: das Log soll Playtests
  lesbar erklären, nicht nur Katastrophen zeigen). Zwei Regeln für
  den Rest der Runde: **Ereignis ja, Takt nein** (nie
  Frame-/Takt-Logs) und **eine Zeile hat einen Besitzer** (der Bote
  loggt Verkehr, die Boards loggen ihre Buchung — kommt je
  Block-Durchgang). Zeilen-Muster einheitlich:
  `Ereignis: rig N, cell (x, y) - Grund`.

**Geändert** (Claude, 2026-11-21): Header (Dateiname, Beschreibung
„Net messenger of the build grid", zwei History-Zeilen); GameLog
verdrahtet — vier Warnings an Darf-nie-Stellen (Territory-Verletzung,
fehlendes Grid, je Place/Remove), Info je Ablehnung mit Grund, Info
je Announce (läuft auf jeder Maschine, Host-/Client-Log
vergleichbar), Rollback-Summenzeile mit zwei Zählern in RestorePath;
Tooltips/Kommentare game id → rig id. Sichttest bestanden am
2026-11-21 (Log-Datei im Editor geprüft; Format danach auf das
Muster nachgeschärft). Die Szenen tragen noch
`m_EditorClassIdentifier: PathGridNet` — harmlos, nur Unitys
Erinnerungsnotiz, wird beim nächsten Szenen-Speichern umgeschrieben.
**Offen:** Ablageort — die Datei liegt in `Scripts/Building/`, nicht
in `Networking/`; ob sie umzieht, ist nicht entschieden.

### Querschnitt-Nachträge zwischen den Skripten (2026-11-21)

Aus Isors zweitem Log-Test (Pleite-Klicks erzeugten keine Zeilen) und
der Diskussion dazu:

- **Zwei-Tore-Erkenntnis:** Der Client lehnt vorn ab
  (BuildModeController rechnet `freeTiles` vor dem Senden — ein
  Pleite-Klick erzeugt **keinen** Request), der Server-Guard ist nur
  die Rückfalllinie für Überholmanöver (Vorrat ändert sich zwischen
  Klick und Ankunft, etwa durch den Wellenstart-Rollback). Die
  Log-Zeilen des vorderen Tors gehören BuildModeController/
  BuildOrderQueue (Block 3) und SendBuilding (Block 8).
- **Stufen-Hausregel** (aus Isors Einwand, Ablehnungen müssten WARN
  sein): INFO = legitimer Ausgang, auch wenn selten · WARN = es gibt
  **keinen ehrlichen Weg** zu dieser Zeile · ERROR = kaputt
  (Exception, Datenverlust). Die Alarmstufe seltener INFO-Zeilen
  steckt in ihrer Häufigkeit, nicht im Level.
- **Absender-Stempel im GameLog** (Isors Wunsch „aus welcher
  Klasse?"): jede Zeile trägt `[Klassenname]`, vom Compiler per
  `[CallerFilePath]` gefüllt — kein Aufrufer geändert, Nachtrag am
  GameLog-Eintrag im Querschnitt oben.
- **Methoden-Reihenfolge ist Standard je Durchgang** (Isor): jedes
  Skript wird am Ende seines Durchgangs auf die Hausreihenfolge
  gezogen (Events oben, Publics, Privates unten) — ohne je Datei zu
  fragen.
- Zwei neue ROADMAP-Posten notiert: GameLog-Endabnahme am Rundenende
  (verstanden oder KI-deklariert — Isors Entscheid dann) unter P-R,
  Cheat-Tool für Playtests als P-T (ohne Termin).

### MatchSetup.cs

**Befunde** (Isors Durchgang, 2026-11-21): SeatState-Inhalt nicht
mehr präsent (Enum Empty/Active/Eliminated; liegt als int in der
NetworkList, weil Netcode schlichte Werttypen synct); Instance als
Singleton-Frage — Muster ja, Erzwingung nein: die Szene garantiert
die Einzigkeit, der Code ist nur Zeiger (gesetzt bei Spawn, null bei
Despawn); „OnNetworkSpawn läuft beim ersten Initialisieren" zu
„läuft auf **jeder Maschine** einmal" präzisiert (daher das
`IsServer`-Tor); die GetSendTarget-Modulo-Mathematik über ein
Zahlenbeispiel geklärt (Ring-Lauf, Sender als letzter Kandidat —
solo for free); Wunsch nach Spawn-Logs samt Dopplungs-Frage zu den
Awake-Guards. Code-Befunde am Bestand: keine — Claudes Funde waren
die gameId-Texte, die editor-gezäunten Guards und die
Methoden-Reihenfolge.

**Entschieden** (2026-11-21):
- **rigId-Zug komplett:** Parameter `rigId`/`senderRigId` (Isor per
  IDE), alle Texte nachgezogen (Claude) — die Datei ist gameId-frei,
  25 Stellen vom P-R-Posten abgetragen.
- **Awake-Guards auf `GameLog.Error`, `#if UNITY_EDITOR`-Zaun weg:**
  Kaputtes Wiring soll gerade im Tester-Build beweisbar sein; Timing
  sicher, weil GameLog.Init per RuntimeInitializeOnLoadMethod vor
  jedem Szenen-Awake läuft. Keine Dopplung mit der Spawn-Zeile —
  Guards melden Wiring (Error), Spawn meldet Normalbetrieb (Info).
- **Netz-Kontext-Zeilen** (wartender Posten aus Block 1 erledigt):
  Rollen-Zeile auf jeder Maschine in OnNetworkSpawn
  (role=host/client + clientId), Lotterie-Zeile nur beim Host
  (ganzes Brett in einer Zeile). Eigene Rig-Nummer beim Client-Spawn
  bewusst nicht geloggt: Die NetworkList kann dort noch leer sein,
  GetRigId gäbe fälschlich 0 — die eigene Rig steht ohnehin in jeder
  Verkehrszeile.

**Geändert** (Claude, 2026-11-21): Texte game id → rig id (Header,
zwei Tooltips, Summaries); Guards auf GameLog.Error; Rollen-Zeile +
Helfer `LogLotteryResult`; Methoden-Reihenfolge auf die Hausregel
(Events · Publics · Privates in Aufruf-Reihenfolge); zwei
History-Zeilen. **Sichttest bestanden am 2026-11-21** (Host-Lauf:
Spawn- und Lotterie-Zeile stehen am Log-Anfang, Absender-Stempel auf
jeder Zeile).

### PlayerSpawner.cs

**Befunde** (Isors Durchgang, 2026-11-21): MonoBehaviour statt
NetworkBehaviour selbst erkannt und richtig begründet (Fabrik, die
Netz-Funktionen nur benutzt — kein eigener Netz-Zustand, keine
RPCs); `FindAnyObjectByType`-Herkunft hinterfragt, die eigene
Erklärung („existiert davor noch nicht") hielt nicht — das
MatchSetup ist Szenenobjekt; `SpawnWithOwnership` als fertige
NGO-Methode eingeordnet (spawnt überall und setzt den Besitzer);
sonst keine Code-Befunde. Claudes Funde: gameId-Reste,
Error-Zäune wie im MatchSetup, nie beschriebenes
`_floorSearchRadius`, möglicher Index-Crash bei zu kurzem
Spawn-Punkt-Array.

**Entschieden** (2026-11-21, alle vier mit Isors Go):
- **Brett über `MatchSetup.Instance`** statt Szenensuche — der
  Zeiger ist genau dafür gebaut („new code reaches the board here");
  der Null-Guard bleibt und fängt Offline-Gym und Wiring-Fehler.
- **Drei Error-Stellen auf `GameLog.Error`** ohne Editor-Zaun
  (NavMesh-Fehlschlag ist im Tester-Build die Erklärung für „mein
  Spieler fehlt"); dazu nach der Stufen-Regel eine **Info je
  gelungenem Spawn** — der Match-Start steht damit als Dreiklang im
  Log: Rolle → Lotterie → Spawns.
- **rigId-Zug:** lokale Variable und Tooltips; die lokale Variable
  diesmal von Claude mit der Fleißarbeit (keine Abhängigkeiten),
  datierte History-Zeilen bleiben als Chronik unangetastet.
- **Kleinkram:** `_floorSearchRadius` → Konstante
  `FLOOR_SEARCH_RADIUS` (dem Sinn nach const, Muster
  NEIGHBOR_DIRECTIONS); Längen-Guard vor dem Spawn-Punkt-Zugriff
  (Error statt Index-Crash); Header-Projektname vereinheitlicht.

**Geändert** (Claude, 2026-11-21): alle vier Punkte umgesetzt;
`SpawnFor` nimmt jetzt `rigId` statt des Transforms und holt den
Punkt selbst, damit die Erfolgszeile den Rig kennt; History-Zeile.
**Sichttest bestanden am 2026-11-21** (Host-Lauf: Dreiklang
MatchSetup-Rolle → Lottery → Player spawned im Log, alle Stempel
korrekt).

**Schlussprüfung Block 2 (2026-11-21):** Claude hat alle drei
Dateien gegengelesen. Im Messenger Kosmetik bereinigt: lokale
`pathTileView` → `tileView` (drei Stellen, TileView-Rename-Rest),
Parameter `senderClientID` → `senderClientId` (Hausschreibweise),
Leerzeilen-Struktur der Announce-Körper und nach den
Territory-Guards vereinheitlicht, Methoden-Reihenfolge auf die
Hausregel gezogen (Publics Request/Request/Enforce oben, Privates
Announce/Announce/Restore/Tint unten — der Preis: die
Request/Announce-Paare stehen nicht mehr nebeneinander, die Regel
schlägt die Paar-Optik). Im MatchSetup `var` → `ulong` (explizite
Typen wie überall). PlayerSpawner ohne Befund. Dazu geprüft und
für sicher befunden: `RestorePath` ignoriert das
`TryPayTiles`-Ergebnis — trägt trotzdem, weil der Tile-Vorrat nur
über Place/Remove/Rollback fließt und jede wiederherzustellende
Kachel ihre Erstattung beim Abriss bereits eingezahlt hat.

**Fragerunde Block 2 (2026-11-21, 3 Fragen):** Stufen-Regel saß
komplett (occupied/foreign rig/no grid richtig einsortiert, inkl.
„soll nicht passieren"-Begründung — als Prüfsatz nachgeschärft:
*gibt es einen ehrlichen Weg zu dieser Zeile?*). Zwei-Tore-Mechanik
saß, der Besitzer des vorderen Tors nicht (durch BuildOrderQueue und
ResourceBoard gewandert statt BuildModeController) — Merkhilfe
nachgereicht: Board = Kasse (Daten), Queue = Laufbursche
(Transport), Controller = Torwächter (Entscheidung). Send-Ring:
Ziel und Uhrzeigersinn richtig, die Prüfreihenfolge (Kandidat 3
übersprungen, bei 4 Schluss, Rest nie geprüft) fehlte.

**Damit ist Block 2 · Netz & Match abgeschlossen (2026-11-21):**
BuildGridNetMessenger umbenannt und GameLog-verdrahtet, MatchSetup
rigId-frei mit Netz-Kontext-Zeilen, PlayerSpawner auf Instance und
GameLog gezogen — alle drei sichtgeprüft. Querschnitt-Gewinne:
Absender-Stempel im GameLog, Stufen-Hausregel, Log-Besitzregel,
Reihenfolge-Standard je Durchgang. Als Nächstes Block 3 ·
Bau-Werkzeug (BuildModeController, BuildOrderQueue, TileGhost);
dort warten die vorderen Tor-Logs, die Werkzeug-Bools und die
restlichen gameId-/PathGridNet-Erwähnungen.

## Block 3 · Bau-Werkzeug

Blockstart 2026-11-22 mit dem verabredeten Gegenmittel: Klick-Kette
vor dem Lesen aus dem Kopf erzählt (Ergebnis im Lern-Log — Stationen
richtig, Request-Zeitpunkt und Eingabe-Besitzer daneben).

### BuildModeController.cs

**Befunde** (Isors Durchgang, 2026-11-22): Serialisierte Felder nicht
mehr gruppiert (die TowerDefinition steckt seit P-B7 zwischen den
Action-Referenzen); gameId-Rest und das `_pathGrid`-Feld; MatchSetup
noch per Szenensuche statt `Instance` (Block-2-Entscheid); die drei
Werkzeug-Bools; Update 122–217 „versteht keine Sau" — zu viele
If-Zweige, Wunsch nach Trennung, ohne den Schnitt schon zu sehen;
UpdateDemolishTool/UpdateTowerTool ebenfalls zu dicht;
TryResolveOwnGrid zugemüllt; GameLog fehlt. Offene Verständnisfrage
Event vs. Action geklärt: die Klasse arbeitet rein pollend
(`WasPressedThisFrame` je Frame), `Enable()` schließt kein Abo — das
Abo-Muster (`performed +=`) kommt gar nicht vor; `EventSystem` ist
Unitys UI-Klickverwaltung, ein drittes System. Claudes Funde: die
Asymmetrie als Ursache der Update-Länge (Demolish und Tower haben
Frame-Methoden, der Kachel-Frame wohnt im Update); das
Ray-zu-Zelle-Muster fünfmal in zwei Spielarten (`hitInfo.point` auf
Boden, `hitInfo.transform.position` auf Gelegtem); Demolish feuert
bei gehaltener Taste jeden Frame denselben Remove-Request — seit den
Block-2-Ablehnzeilen wäre das Log-Spam im Frame-Takt.

**Entschieden** (2026-11-22, Paket mit Isors Go):
- **Ein Werkzeug-Zustand:** Enum `BuildTool` (None/Tile/Demolish/
  Tower, eigene Datei in `Enums/Building/`) ersetzt die drei Bools —
  „genau ein Werkzeug" garantiert der Typ statt Disziplin. Außenkante
  Enum statt Bool-Hüllen: `ActiveTool`-Property, die BuildBarUI
  vergleicht selbst (vier Zeilen im HUD mitgezogen).
- **Update wird Verteiler:** Kachel-Frame in `UpdateTileTool()`
  (Spiegel der zwei vorhandenen), Hotkeys in `HandleToolHotkeys()`,
  danach `switch` über den Zustand plus Leerlauf-Zweig.
- **Zwei Ray-Helfer statt fünf Kopien:** `TryGetGroundCell` (Boden,
  Auftreffpunkt) und `TryGetLaidCell` (Gelegtes, Objektposition samt
  IsInside) — die zwei Panel-Methoden bleiben als benanntes
  Spiegelpaar stehen (Guard-Lektion aus Block 2: nicht zusammenlegen).
- **Vordere Tor-Logs:** Info je abgelehntem Klick mit Grund
  (occupied/no free tiles/not enough gold) — Ereignis ist der Druck,
  nie der Frame. Dazu Demolish-Reparatur: Werkzeug merkt sich die
  zuletzt angefragte Zelle (`NO_CELL`-Sentinel), ein Request je
  Zelle und Wischzug statt je Frame.
- **Renames per IDE** (Isor): `_gameId` → `_rigId`, `_pathGrid` →
  `_buildGrid` — sein Name, schlägt Claudes `_grid`-Vorschlag.

**Geändert** (Claude, 2026-11-22): Alles oben plus Fleißarbeit —
Felder gruppiert (Objekte · Datenblatt · Masken · Eingabe),
`MatchSetup.Instance` statt Suche, `GameLog.Error` statt der zwei
`#if UNITY_EDITOR`-Zäune, PathGridNet-Fehlertext auf
BuildGridNetMessenger, Doppelblock der Sweep-Release-Regel in den
Helfer `HandleSweepRelease()` gezogen, Header und Summaries
nachgezogen. Drei Angleichungen über den Beschluss hinaus, je
benannt: (1) Maus-über-UI versteckt den Ghost jetzt auch im
Kachel-Modus (vorher blieb er stehen — Demolish/Tower taten es
schon); (2) die drei Toggles sind Einzeiler auf ein privates
`ToggleTool(BuildTool)`; (3) `MatchSetup.Instance == null` heißt
jetzt „zu früh, weiter fragen" statt Error+Disable — die Instance
entsteht erst beim Netz-Spawn, der alte Szenensuche-Pfad fand das
Objekt schon davor; eine Szene ganz ohne MatchSetup meldet sich
über dessen eigene Guards. **Sichttest bestanden (2026-11-22)** —
alle drei Werkzeuge liefen, Isor hat die privaten Laufzeit-Felder
danach selbst per IDE umsortiert (bleibt so).

Nach dem Sichttest meldete Isor Verständnisverlust an der
umgebauten Klasse — gemeinsamer Stationen-Durchgang (Slot-Druck,
Wischzug, Loslassen) direkt angeschlossen, Details im Lern-Log.
Hausmuster ab jetzt: nach einem Fließband-Schub kommt der Durchgang,
bevor Neues anfängt.

### BuildOrderQueue.cs (+ Netz-Boten)

**Befunde** (Isors Durchgang, 2026-11-22): Kopf und Fehlertext
reden noch von PathGridNet (der wartende P-R-Posten); `_gameId` und
`_grid` — beim Lesen gleich selbst per IDE auf `_rigId`/`_buildGrid`
gezogen; `_rigId` steckt zwischen den Referenzfeldern; Update-Ablauf
erst beim zweiten Anlauf flüssig erzählt („sollte man besser lesen
können"); Scale-Block in EnqueueOrder als Helfer-Kandidat;
TryResolveOwnRig: MatchSetup noch per Suche, und die Kernfrage —
die Boten haben keinen Instance-Zeiger wie MatchSetup, vereinheit-
lichen oder nicht? CountPending-Startwert erklärt (der Auftrag in
Arbeit ist aus der Queue schon raus und wird extra gezählt).

**Entschieden** (2026-11-22, Paket mit Isors Go):
- **Beide Boten kriegen den Instance-Zeiger** (Spiegel von
  MatchSetup: gesetzt in OnNetworkSpawn, geräumt in
  OnNetworkDespawn, privater Setter). Null heißt überall „zu früh,
  weiter fragen" — die Error+Disable-Pfade gehen mit den
  Szenensuchen weg; eine Szene ohne Boten fällt durch fehlende
  Announce-Zeilen auf.
- **Namensrichtung lang:** `TowerNet` → `TowerNetMessenger` (Rolle
  im Namen, passt zu Doku und Glossar) statt Kürzung des
  BuildGridNetMessenger — der Block-6-Posten ist damit vorgezogen.
- **Update zerlegt:** `TryStartNextOrder()` und `HandleArrival()`,
  gleicher Schnitt wie der Controller-Verteiler.
- **Stumme Würfe in EnqueueOrder bleiben stumm:** das Dedupe feuert
  bei gehaltener Taste jeden Frame auf derselben Zelle — Takt, kein
  Ereignis; die Ablehnzeile gehört dem vorderen Tor im Controller.
  Als Kommentar im Code festgehalten.

**Geändert** (Claude, 2026-11-22, in zwei Schüben mit Go): Boten
zuerst — Instance-Blöcke in BuildGridNetMessenger und
TowerNetMessenger, dort auch PathGridNet-/game-id-Altlasten in Kopf,
Tooltip und Kommentaren gezogen (Rename selbst per IDE durch Isor;
die IDE-Panne `_towerNetMessanger` hat Isor selbst auf `_towerNet`
begradigt). Dann die Queue: Auflöser liest die drei Zeiger,
Update-Zerlegung, `ScaleToCell()`-Helfer, Dedupe-Kommentar,
`_rigId` ans Ende der Laufzeit-Felder, Kopf und History. Gleicher
Zug im Controller-Auflöser (Suche raus, Error-Zeile weg). Eine
Falle je benannt: Der Update-Wächter schlüsselt auf `_buildGrid` —
darum wird das Grid im Auflöser **zuletzt** gesetzt, sonst könnte
der Wächter bei halb aufgelöstem Zustand (Grid da, Bote noch nicht)
für immer durchwinken und bei Ankunft auf null laufen.
**Sichttest bestanden (2026-11-22)** — Wischen, Turm, Abriss liefen
wie vorher, Console sauber. Posten für Block 6 ergänzt: der
TowerNetMessenger hat gar keine GameLog-Zeilen — alle Abweisungen
stumm.

Am Rand des Sichttests kam Isors Frage, ob der Instance-Zeiger eine
zweite Instanz verhindert — geklärt: nein, `static` heißt ein Feld
pro Klasse, der letzte Spawn überschreibt. Unser Muster ist die
Abmachung (Dienst mit bekanntem Zeiger), der volle Singleton wäre
die Erzwingung; bewusst nicht gebaut, die handgebaute Szene macht
den Doppel-Fehler praktisch unmöglich.

### TileGhost.cs

**Befunde** (Isors Durchgang, 2026-11-22): sauber gelesen
(Materialwechsel, SetActive, Anheben um die halbe Höhe) — und kein
Befund: keine Altlasten, keine Umbau-Kandidaten. Die Klasse ist das
Vorbild der Runde, nicht ein Patient — sie entscheidet nichts,
alles wird ihr von außen gesagt. Claudes Ergänzung: Der Kopf nannte
nur den Controller als Nutzer; seit P-B7 pflanzt auch die Queue je
Auftrag einen Ghost als stehende Quittung.

**Entschieden:** Kein Umbau.

**Geändert** (Claude, 2026-11-22): Nur der Kopf — beide Nutzer samt
Betriebsart benannt (Handpuppe im Frame-Takt vs. Quittung einmal
gezeigt, am Ende zerstört) — plus History-Zeile. Kein Sichttest
nötig, reine Kommentaränderung.

**Schlussprüfung Block 3 (2026-11-22):** Claude hat alle Dateien
gegengelesen. Block-Skripte und Boten sauber; verbliebene
PathGridNet-/game-id-Treffer sind History-Zeilen (bleiben als
Chronik) oder gehören späteren Blöcken (GameState, Monsters,
Sending, Tool_MapLayout; SendBuildingSelector sucht MatchSetup noch
per Szene — fällig in Block 8). Ein Streuner außerhalb des Blocks
gefixt: TileInfoPanelUI-Beschreibung sagte noch PathGridNet. Isors
zweite Feldsortierung im Controller bleibt (Referenzen vorn,
Property neben dem Feld).

**Fragerunde Block 3 (2026-11-22, 3 Fragen):** Release-vor-UI-Check
halb — der Mechanismus saß (UI-Buttons feuern beim Loslassen), das
Schadensbild nicht (richtig: der UI-Return schluckt den
Release-Frame, `_isDragging` und `_lastRemoveRequest` bleiben
gesetzt, das Werkzeug klebt). Vorrechnung daneben (5 statt 4): der
Auftrag in Arbeit wurde „noch in der Queue" verortet — tatsächlich
fliegt er beim **Losgehen** raus (Dequeue in TryStartNextOrder)
und wird von CountPending über den Ternary-Start extra gezählt;
dritter Kontakt mit dieser Stelle. Auflöser-Schlüssel nicht
abgerufen („Rechenfehler/Datenverlust, glaube ich" — richtig:
halb aufgelöster Zustand, Wächter winkt für immer durch,
Null-Referenz beim ersten Brief; Fenster ist der Matchstart).

**Damit ist Block 3 · Bau-Werkzeug abgeschlossen (2026-11-22):**
BuildModeController auf einen BuildTool-Zustand und Verteiler-Update
umgebaut (mit Stationen-Durchgang danach), BuildOrderQueue zerlegt
und samt beiden Boten auf Instance-Zeiger gezogen, TowerNet →
TowerNetMessenger vorgezogen, TileGhost als Vorbild bestätigt,
BuildBarUI mitgezogen — alles sichtgeprüft. Querschnitt-Gewinne:
vordere Tor-Logs mit Grund, NO_CELL-Sentinel gegen RPC-Spam,
Boten-Singleton als Abmachung erklärt, Auflöser-Regel „Schlüssel
zuletzt setzen". Als Nächstes Block 4 · Player (ClickCommandInput,
PlayerMotor, StrategyCamera, ClickMarker).

## Block 4 · Player

Blockstart 2026-11-22, Zeit Block 3: 2 h 44 (siehe Zeiten).
Tagesziel Isors: Runde heute abschließen; wegen der Neubauten in
Block 5/6 entschieden: **Block für Block entscheiden**, nach jedem
Block Kopf-Check. Abfrage vor dem Lesen (Bewegungs-Kette, diesmal
mit Wann-Fokus): bester Abruf der Runde — Eingabe-Besitzer selbst
korrigiert (PlayerMotor-Ansatz → ClickCommandInput), CancelAllOrders
sofort beim Klick, Bewegung im selben Frame. Nur die
ClickMarker-Mechanik halb (vermutet „übermittelt" — er wird am
Treffpunkt geboren und weiß nichts). Details im Lern-Log.

### ClickCommandInput.cs

**Befunde** (Isors Durchgang, 2026-11-22): Felder, Owner-Gate und
Update-Zweige flüssig erzählt (Hold-Intervall selbst als Drossel
gedeutet); drei eigene Punkte — Update-Zweige evtl. zusammenfassen,
`0.02f` als Magic Number, Territorial-Check-Stub hinterfragt (sein
Argument: der Fluss trennt die Gebiete im NavMesh, Rüberlaufen geht
ohnehin nicht). Nachschlag ergab: P-B3 ist seit 31.10. erledigt,
der Check dabei nie entstanden — der Code-Kommentar zeigte auf
einen abgeschlossenen Baustein. Begriffs-Nachschärfung: „Enable =
zuhören" korrigiert — Enable stellt nur scharf, die Klasse pollt
(Block-3-Thema). Claudes Ergänzung: bewusst keine GameLog-Zeilen
(Haltetakt wäre Takt-Spam, abgewiesene Klicks sind legitime stille
Ausgänge).

**Entschieden** (2026-11-22): Update-Zweige bleiben (Doppelung ist
zwei Zeilen, die Zweige sind die Aussage Einzelbefehl vs.
Nachsteuern); `MARKER_LIFT`-Konstante statt Magic Number;
Territorial-Check **nicht** gebaut (Feature-Stopp 20.11., NavMesh
entschärft) — als Design-Frage mit NavMesh-Argument in die ROADMAP
(P-R, „Neu aus Block 4"), Code-Kommentar zeigt jetzt dorthin.

**Geändert** (Claude, 2026-11-22): `MARKER_LIFT = 0.02f` als
Konstante samt Z-Fight-Kommentar, veralteter P-B3-Verweis im
Stub-Kommentar ersetzt, History. Sichttest fällig mit dem
Block-Ende (reine Kleinteile).

### PlayerMotor.cs

**Durchgang Isor, 2026-11-22: kein Befund** — Klasse bleibt
unangefasst. Erzählt: Agent im Awake, Owner-Gate, WarpToSpawnRpc
als Host-Brief („platzieren ist Host-Sache, laufen ist lokale
Owner-Entscheidung" — das Spiegelbild der Server-Autorität beim
Bauen), HasArrived/HasFullPath-Paar inhaltlich richtig hergeleitet
(Teilweg: ankommen am falschen Ort, voller Weg entlarvt es — die
„dropped order"-Mechanik der Queue). Ein verdrehtes Wort korrigiert
(Agent bei Nicht-Ownern **dis**abled — two hands on one wheel) und
zwei Feinheiten nachgereicht: Warp als einziger legaler Weg aufs
NavMesh; die Properties sichern mit `_agent.enabled` auch die
Kopien-Seite ab. Kein GameLog nötig (Bewegung ist Takt).

### StrategyCamera.cs

**Befunde** (Isors Durchgang, 2026-11-22): Alle sechs
Update-Absätze richtig verortet (Start-Snap, WASD, Edge-Ring, Zoom,
Fokus-Halten, Clamp) — „Update zugemüllt", Wunsch nach Zerlegung;
Feld-Reihenfolge als „nicht optimal" gefühlt (konkreter Täter: das
Laufzeit-Bool `_hasSnappedToStart` mitten im Inspector-Block);
Aktionen selbst im Input-Asset nachgeschlagen statt geraten.
Verwechslung geklärt: `_focusOffset` ist der Kamera-Standplatz
relativ zur Figur, nicht der Zoom. Suchauftrag aufgelöst:
`TryGetOwnFigure` = dasselbe Muster wie TryResolveOwnerQueue — und
**bewusst kein** Instance-Kandidat: die Figur gibt es viermal.
Merksatz der Runde: Einmal-Dienste kriegen Zeiger, Mehrfach-Dinge
werden gesucht.

**Entschieden** (2026-11-22, Isors Vorschlag + Go): Update wird
Verteiler mit einem benannten Schritt je Bewegungsquelle
(HandleStartSnap, HandleMovePan, HandleEdgePan, HandleZoom,
HandleFocusHold, ClampToBounds); die Schalter-Guards (_useEdgePan/
_useBounds) wandern als erste Zeile in ihre Methoden; Laufzeit-Bool
runter zu `_ownFigure`. Kein Log (alles Takt), sonst keine Funde.

**Geändert** (Claude, 2026-11-22): Genau das — Logik unverändert,
Kommentare mitgezogen, History. Sichttest fällig mit dem Block-Ende.

### ClickMarker.cs

**Befunde** (Isors Durchgang + Claude, 2026-11-22): Ablauf erzählt
(Awake-Startgröße, Elapsed/Lifetime-Verhältnis), Richtung verdreht
(der Ring **schrumpft**, 0.1 → 0.05). Claudes Fund: `.material`
erzeugt beim ersten Zugriff eine private Material-Kopie je Ring
(gewollt — sonst verblasst das geteilte Asset mit), aber
`Destroy(gameObject)` räumt nur Komponenten ab, nie diese Kopie —
**jeder Klick leakte ein Material** bis zum Szenenwechsel, bei
gehaltener Taste eins je 0,15 s.

**Entschieden/Geändert** (Claude, 2026-11-22): Kopie einmal in
Awake gemerkt (`_material` ersetzt das `_renderer`-Feld), Update
schreibt auf die gemerkte Kopie, neues `OnDestroy` zerstört sie mit
— drei Zeilen, Verhalten unverändert. History-Zeile.

**Sichttest Block 4 bestanden (2026-11-22)** — Kamera (WASD, Zoom,
Fokus tippen/halten), Rechtsklick-Lauf samt Ring und Nachsteuern,
Console sauber. Isor hat dafür die Kamera-Bounds grob eingestellt;
Feintuning (Winkel, Grenzwerte) als Posten in der ROADMAP.

**Fragerunde Block 4 (2026-11-22, 3 Fragen):** Zeiger-oder-Suche
voll (Boten gibt es einmal, Figuren viermal — Merksatz saß).
Feindgebiets-Klick fast voll, inklusive sofortigem Queue-Clear und
Ufer-Stopp (nur der mitspawnende Marker fehlte; nachgeschärft: der
Agent „bricht" nicht ab, er baut von vornherein nur den Teilweg).
Material-Leak halb: Aufräum-Hälfte richtig gedacht (Objekt tot ≠
Material tot), die Warum-Hälfte fehlte (geteiltes Asset — ohne
Kopie verblasst alles gleichzeitig) und „die Variable erstellt den
Container" korrigiert: die Variable ist nur ein Zeiger, die Kopie
erzeugt Unity beim ersten .material-Zugriff.

**Damit ist Block 4 · Player abgeschlossen (2026-11-22):**
ClickCommandInput (MARKER_LIFT, Stub-Kommentar, Territorial-Posten
in die ROADMAP), PlayerMotor und TileGhost-artig unangefasst,
StrategyCamera-Update in sechs benannte Schritte zerlegt,
ClickMarker-Material-Leak gefixt — alles sichtgeprüft.
Querschnitt-Gewinne: Merksatz „Einmal-Dienste kriegen Zeiger,
Mehrfach-Dinge werden gesucht", Material-Kopie-Mechanik, Wann-Abfrage
greift (bester Abruf der Runde beim Blockstart). Als Nächstes nach
Tagesplan: Block 5 · Monster — Umfang (Refactor-Anteil vs. samt
Kapsel-Neubau) je nach Kopf entschieden.

## Block 5 · Monster

Blockstart 2026-11-22 (Abend), Zeit Block 4: 1 h 11. Isors
Umfangs-Entscheid: komplett, aber als Platzhalter — alle 16 Typen
anlegen, einfache Nummern-Namen, grobe Werte, kein Fertig-Design.
Deckt sich mit dem Beschluss vom 18.11. (Kapsel-Platzhalter mit
Grob-Balancing, Formel-Kurve statt Handtabelle).

### Design-Gespräch Platzhalter-Zuschnitt (2026-11-22)

**Entschieden:** (1) Namen `Monster_01`–`12` + `Boss_01`–`04`,
nullgepolstert, echte Namen zur Alpha. (2) Werte per Formel:
Preis × 1,35 je Stufe ab Grunt (25), Income 20 % / Kopfgeld 80 %
vom Preis (Bosse 25 %/100 %, Preis × 4 und Leben × 6 der
Ankerstufen 3/6/9/12, Lebensabzug 5, Endboss 10). (3) **Tempo
überall 2,0** (Isor: Überlapp-Sorge, Design offen) — Konsequenz
gezogen: die geplanten Rollen flink/zäh sterben, bei Einheitstempo
wäre mehr Leben zum gleichen Preis strikt besser; Leben folgt stur
dem Preis (30 → 815, Bosse 330/800/2000/5000). (4) Verhaltens-
Schnittstelle nur als Naht (abstrakte `MonsterSkill`-Basisklasse +
optionales Steckbrief-Feld, null = kein Skill; konkrete Skills zur
Alpha). (5) Sichtbarkeit zweifarbig: Grau normal, Gold Boss, über
neues Farb-Feld. Send-UI für 16 Typen ausdrücklich nicht heute
(Block 8/Abgabe-Woche).

### MonsterDefinition.cs · Monster.cs · MonsterSpawner.cs

**Befunde** (Isors Durchgang, 2026-11-22): Steckbrief als reines
SO sicher erklärt; Monster-Kette (Initialize vor Spawn, Server-
Update, TakeDamage/Die/ReachGoal) weitgehend flüssig, offene Frage
selbst beantwortet (Definition kommt per Initialize aus dem
Katalog); Spawner-Kette inklusive Sendepool und Wellen-Snapshot
erzählt, IEnumerator halb erinnert („für Listen" → Coroutine, die
Pause zwischen Kolonnen-Spawns); gameId-Reste als Rename benannt.
Drei Editor-Zaun-Debug.Logs im Monster, Spawner ganz ohne GameLog.

**Entschieden** (2026-11-22): Treffer-Log ersatzlos weg (feuert je
Schuss — Takt), Tod und Zieleinlauf als GameLog.Info; Spawner-Tor
nach Messenger-Muster (Katalog-Fehler und Sitz-los WARN — kein
ehrlicher Weg —, Pleite-Send INFO, eine Zeile je Wellen-Release);
MonsterSpawner bekommt den Instance-Zeiger (Einmal-Dienst) samt
`GetDefinition` als Katalog-Auskunft; **Typnummer reist als
NetworkVariable** im Spawn-Brief, damit jede Maschine ihre lokale
Kopie selbst aus dem Katalog tönt (Gäste sehen sonst nur die graue
Hülle — die Tönung wäre Host-exklusiv gewesen).

**Geändert** (Claude, 2026-11-22): Steckbrief + BodyColor- und
SpecialSkill-Feld; `MonsterSkill.cs` neu (nur die Naht); Monster:
NetworkVariable-Index, OnNetworkSpawn tönt per Katalog,
Material-Kopie gemerkt und in OnDestroy zerstört (ClickMarker-
Lektion direkt angewandt), Skill-Aufruf nach dem Setup, GameLog
statt der drei Zäune; Spawner: Instance/GetDefinition, Tor-Logs,
Release-Zeile, Tooltips auf rigId, Katalog-Tooltip auf 16 Typen;
Renames Isor per IDE (defenderRigId, senderRigId …), zwei
IDE-Reste von Claude mitgezogen. **16 Assets** nach Formel-Tabelle
in `Assets/SO_Settings/Monster/` (SO_Monster_01 ist der umbenannte
SO_Grunt, Verdrahtung erhalten; 15 neu per Skript erzeugt).
**Sichttest bestanden (2026-11-22)** — Katalog auf 16 gezogen,
Monster laufen grau getönt, Console sauber. Auf dem Weg dahin ein
Isor-Fang: CS0114-Warnung — `Monster.OnDestroy` verdeckte
`NetworkBehaviour.OnDestroy` (anders als beim nackten MonoBehaviour
ClickMarker); Fix: `public override` plus `base.OnDestroy()`, damit
Netcodes eigenes Aufräumen weiterläuft.

**Fragerunde Block 5 (2026-11-22, 3 Fragen):** Katalog-Weg voll
(Index reist, Array liegt überall, Gast schlägt selbst nach), das
Warum fehlte (InitializeMonster ist normaler C#-Aufruf, kein RPC —
nachgereicht). Rollen-Falle daneben: mit Tempo argumentiert, obwohl
Einheitstempo das Szenario war — Lehrsatz nachgereicht: eine Rolle
braucht eine zweite Achse, sonst ist sie nur ein schlechterer
Preis. Send-Zeitpunkte komplett richtig (zahlen beim Request,
spawnen beim Release, befüllen vor Spawn); das Vor-Spawn-Warum
nachgereicht (Wert fährt in der Spawn-Nachricht mit). Eigene gute
Frage: warum „Snapshot" — geklärt (Käufe während der gestaffelten
Ausschüttung gehören zur nächsten Welle).

**Damit ist Block 5 · Monster abgeschlossen (2026-11-22):** 16
Typen als Platzhalter nach Formel-Tabelle, Grau/Gold-Tönung
netzweit (NetworkVariable + Katalog-Auskunft), MonsterSkill-Naht,
GameLog an Send-Tor, Release und Monster-Enden, Renames und
Tooltips — sichtgeprüft. Querschnitt-Gewinne: „InitializeMonster
reist nicht"-Lektion, Rolle-braucht-zweite-Achse, Snapshot-Muster
benannt, OnDestroy-Override bei NetworkBehaviour (Isors
CS0114-Fang). Offen für später: konkrete Skills, echte Namen,
Send-UI für 16 Typen (Block 8/Abgabe), Kalibrierung in Messrunden.

## Block 6 · Türme (begonnen 2026-12-12)

Arbeitsmodell abweichend: Solo-Start, nach Isors Checkpoint-Ruf
nachjustiert auf „Muster gemeinsam, Wiederholungen solo"
(DECISIONS 2026-12-12). Die Muster-Phase lief in Häppchen: Isor
tippt, Claude gibt je Schritt Zuschnitt und nimmt ab;
Eigen-/Stütz-Anteile im Lern-Log (Einträge 2026-12-12).

### TowerBase.cs (neu) · TowerAttackStrategy.cs (neu) · SingleTargetAttackStrategy.cs (neu)

**Befunde** (am alten VillageArcher): Monolith — Suche und
Austeilen in einer Klasse, je Turm-Typ wäre eine Kopie der
Such-Logik fällig geworden.

**Entschieden** (2026-12-12, auf Basis „Wächter-Architektur"
2026-11-18): Trennlinie „Suchen gegen Austeilen" — TowerBase als
das eine Turm-Script aller Typen (Takt, First-Regel-Suche, Ziel
halten, Host-Gate), Austeilen als abstraktes ScriptableObject
`TowerAttackStrategy` mit Vertrag `Attack(focusTarget, tower)`;
der Turm reist selbst mit (statt Einzelparameter), Strategien
bleiben zustandslos (ein Asset wird geteilt); der Steckbrief
nennt das Verhalten (neues Feld + Getter in TowerDefinition);
Erben-Klassen nach Effekt benannt (SingleTarget/Area/MultiShot/
Slow), nicht nach Figur.

**Geändert**: die drei neuen Dateien; VillageArcher.cs gelöscht
(Vorlage hatte ausgedient); TowerDefinition um Strategie-Feld und
Getter; TowerNetMessenger-Announce initialisiert TowerBase;
Prefab auf TowerBase umgestöpselt, Assets Attack_SingleTarget
angelegt und gesteckt; Teardown-Guard im Update (Singleton-null
beim Stop — latente Kante schon der Vorlage). **Sichttest
bestanden (2026-12-12):** Bauen, Schuss-Takt, Kill samt Kopfgeld
über den Vertrag; Console bis auf die bekannte
NetworkVariable-vor-Spawn-Kante (P3-Merkliste) sauber.

### AreaTargetAttackStrategy.cs (neu, Solo-Station 2026-12-12)

**Gebaut** (solo): zweiter Erbe des Strategie-Vertrags —
OverlapBox um das gehaltene Ziel (Halbkanten als Asset-Feld
`_aoeRange`), Treffer-Schleife mit GetComponent-Weiche, Schaden
aus dem Steckbrief; das gehaltene Ziel liegt mit in der Box,
kein Doppelschaden. Dazu Debug-Gizmos als Hook (hook method):
virtuelles `DrawGizmo` im Obertyp, TowerBase reicht per
`OnDrawGizmos` durch (neuer Getter `FocusedTarget`), SingleTarget
zeichnet die Ziel-Linie, Area die Trefferbox (Halbkanten mal
zwei). **Sichttest bestanden (2026-12-12):** per
Steckbrief-Tausch am VillageArcher-Steckbrief, AoE-Schaden
bestätigt.

**Review-Befunde:** `_monsterLayer` doppelt im Strategie-Asset
(Besitz liegt beim Turm) — von Isor selbst auf
`tower.MonsterLayer` umgestellt; Namenshinweis `_aoeRange` trägt
Halbkanten (belassen, per Tooltip geklärt). Hilfe-Anteil der
Station: nur die Gizmo-Verdrahtung (Callback-Signatur,
Null-Wächter); Attack-Logik komplett solo. Kommentare und Header
von Claude nachgetragen (deklariert).

### ChainAttackStrategy.cs (Solo-Station 2026-12-12, Nachtrag 2026-12-13)

**Gebaut:** dritter Erbe des Strategie-Vertrags; Design-Umentscheid
MultiShot → Chain in der Station (DECISIONS → „2026-12-12 — Chain
statt MultiShot"). Raycast-Sprungsuche solo entworfen, gebaut und
selbst debuggt (Isolations-Test, Gizmo); der Sichtbefund kippte die
Suche auf OverlapSphere plus Distanzvergleich, Schadens-Sequenz als
Coroutine auf der TowerBase. Fertigbau nach Energie-Ende Claude
(deklariert, auf Isors Ansage im Header). Sichttest bestanden
(2026-12-12). *(Abschnitt nachgetragen am 2026-12-13 — der Eintrag
fehlte nach Session-Ende; Einzelheiten standen nur in den Zeiten und
im Lern-Log.)*

### Status-Effekt-Unterbau für Slow — Stationen 1–4 (2026-12-13)

**Entschieden:** fünf DECISIONS-Einträge vom 2026-12-13 (Erb-Säulen
auf Asset- und Laufzeit-Ebene · abgeleiteter Wert · Stack-Regel ·
On-Hit-Naht · Lern-Griffe im Vollpensum).

**Gebaut** (Isor tippt, geführte Einzel-Handgriffe; Kommentare und
Header Claude): `MonsterStatusEffect` (abstrakt, reines C#:
Restdauer, Tick mit gereichter Zeit, `IsEffectOver`, virtuelles
`GetSpeedMultiplier` Standard 1) · `SlowEffect` (Multiplikator,
Konstruktor-Kette über `: base`) · `StatusEffectDefinition`
(abstraktes ScriptableObject: `_duration`, `_stackable`, `Stackable`,
abstraktes `BuildEffect`) · `SlowEffectDefinition` (Regler,
`CreateAssetMenu`, Fabrik-Zeile) — alle in
`Scripts/Monsters/StatusEffect/`; Asset in `SO_Settings/Effects/`.

**Review-Befunde** (je Station behoben): invertierte
Abgelaufen-Grenze (`>` statt `<=`); Setz-und-Rücksetz-Reflex
(leeres `Finished()`/`Init()` — gelöscht, abgeleiteter Wert braucht
kein Aufräumen); `Tick` protected statt public (Rufer ist das
Monster); Stapelbar-Flag zunächst in der Instanz-Basis statt im
Steckbrief; geerbtes `_duration` im Erben neu deklariert
(Verdeckung) statt benutzt; Plauderton-Summaries und
Interna-History von Claude (Störung, `Kern/STOERUNGEN.md`
2026-12-13). Kein Sichttest — der kommt mit Station 7.

**Offen in Block 6 (Solo-Messstrecke):** Slow-Stationen 5–7 —
Monster-Anbau (Effekt-Liste, Annahme mit Stack-Regel,
Tempo-Rechnung), `SlowAttackStrategy`, Sichttest (Asset-Dauer vorher
auf 2 s); GameLog-Zeilen im TowerNetMessenger (alle Abweisungen
stumm); Demolish entfernt auch Türme (Remove-Brief + Turm-Layer im
Demolish-Frame); Fragerunde am Blockende (Wiedervorlage:
Position-gegen-Richtung, Wächter-Kette).

### Slow fertig, Abriss, Vorschau — Block 6 im Code zu (2026-12-27)

**Entschieden:** sechs DECISIONS-Einträge vom 2026-12-27 (Goldmaster-
Linie · On-Hit-Liste · Stapelgrenze · Monster-Zustand als Enum ·
Rollback mit Turm · Abriss, Markierung, Vorschau).

**Gebaut von Isor** (geführt, Kommentare und Header Claude):
Effekt-Schleife und `ApplyStatusEffect` im `Monster` (Stapelgrenze,
ältester weicht) · `MaxStacks` in der `StatusEffectDefinition` ·
`OnHitEffects` in der `TowerDefinition` · `TowerBase.DealHit`, alle
drei Strategien rufen es · `MonsterState` samt Wächtern ·
`RemoveTowerWithRefund` · Rollback reißt Türme ab ·
`RememberFirstGoodPath` · `TryDemolishTower` ·
`TowerBase.SetDemolishMark`.

**Gebaut von Claude** (deklariert im Datei-Kopf, auf Isors Ansage):
Log-Zeilen der Abweisungen im `TowerNetMessenger` · `GetTower` ·
`MarkTower` im `BuildModeController` · `TileGhost` zu `BuildGhost`
(mehrere Renderer, Pivot-Haken, geteilte Materialien) · Vorschau-Feld
im Steckbrief und Verdrahtung im Turm-Werkzeug · Turm-Vorschau für
wartende Bauaufträge in der `BuildOrderQueue` · Spieler-Obergrenze 4.

**Review-Befunde** (je Station behoben): `TakeDamage` in der
Effekt-Schleife von `DealHit` · fehlendes `Add` des neuen Effekts ·
Negation in `TryDemolishTower` an der falschen Zeile · Zustands-Zeile
in `ReachGoal` vergessen · `SetDemolishMark` ohne if/else · zweimal
ein verirrtes `using NUnit` im `Monster`.

**Offen in Block 6:** Gefühlsrunde (Single, Area, Chain mit und ohne
Slow), Fragerunde (Wiedervorlage: Position-gegen-Richtung,
Wächter-Kette).
