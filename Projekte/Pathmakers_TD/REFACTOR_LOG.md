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
- 2026-11-21 (Abend): ~2 h (Isors Schätzung, bis ~22:45; mit
  Nebenthemen eher 3) — Block 2 komplett: BuildGridNetMessenger,
  MatchSetup, PlayerSpawner, GameLog-Stempel, Schlussprüfung und
  Fragerunde. **Nicht in Grindstone getrackt.**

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
