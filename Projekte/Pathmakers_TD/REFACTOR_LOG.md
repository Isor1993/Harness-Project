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

## Zeiten (Schätzungen, bis Grindstone nachgeprüft ist)

- 2026-11-19: ~3 h (Isors faire Schätzung, davon ~2 h aktiv) —
  PathGrid-Durchgang samt Rename, GameLog-Grundstein, TileView.
  **Nicht in Grindstone getrackt** — Nachtrag prüfen, bevor die
  Zeiten in `ABGABE_NOTIZEN.md` wandern.
- 2026-11-21: ~4 h (15:45–19:47, provisorisch gestoppt, enthält etwas
  Mikrofon-Nebenzeit) — PathConnectivity, RoutePlanner,
  DefaultPathBuilder, Schlussprüfung und Fragerunde. **Block 1 damit
  gesamt ≈ 7 h.**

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
2026-11-19 (Kopfzeile im Editor geprüft). Merkposten für den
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
