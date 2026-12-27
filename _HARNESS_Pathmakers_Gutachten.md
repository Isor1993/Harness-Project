# _HARNESS_Pathmakers_Gutachten.md — Neutrales Gutachten Pathmakers TD

Ownership: Nur die Befunde des neutralen Gutachtens vom 2026-12-27 über
den Code von Pathmakers TD — temporäre Befundliste, bis jeder Punkt
entschieden ist und als Aufgabe in `Projekte/Pathmakers_TD/ROADMAP.md`
steht oder verworfen wurde. Danach ins Archiv.
Format: Kürzel, Schwere, Befund, Stelle im Code, Stand der Nachprüfung.

**Herkunft:** Ein unabhängiger Agent (Fable) hat am 2026-12-27 alle 70
`.cs`-Dateien unter `Assets/Scripts/` und das Editor-Werkzeug unter
`Assets/Editor/` ganz gelesen (`Kern/PFADE.md` → `PROJEKT_PATHMAKERS`),
ohne den Harness, die DECISIONS oder Claudes Urteil zu kennen. Nichts
ausgeführt, nichts geändert. Anlass: Isors Zuruf — der Harness ist beim
eigenen Code befangen. Stand des Codes: nach dem Slow-Baustein vom
selben Tag (On-Hit-Liste, `DealHit`, Stapelgrenze). Szenen, Prefabs
und Assets hat der Agent nicht gelesen.

**Nachprüfung:** „bestätigt" heißt von Claude am Code gegengelesen,
„bekannt" heißt schon in ROADMAP oder DECISIONS der Schicht geführt,
„offen" heißt noch nicht gegengelesen.

**Behoben am 2026-12-27** (Code geändert, Isor tippt die Logik; B2
von Isor im Spiel nachgestellt und bestätigt, die übrigen ohne
eigenen Test): B1 (Enum `MonsterState` mit Alive
und Gone statt eines bool, Isors Vorschlag), B2 (Turm auf der Weg-Zelle
weicht beim Rollback, Erstattung 70 % wie beim eigenen Abriss, Isors
Entscheid; Kachel-Fehlbestand wird geloggt), B5 (`HasTile`), B6
(Limit 4; die gemeinsame Konstante kommt mit B3). Alle übrigen Punkte
sind noch nicht entschieden.

## Gesamturteil des Gutachters

Architektur für die Projektgröße tragfähig und an den wichtigen
Stellen bewusst gebaut: Daten, Sicht und Netz getrennt, Host-Autorität
durchgehend richtig (Request prüft, Announce schreibt), Definition und
Laufzeit bei den ScriptableObjects sauber getrennt, keine God-Class.
Methoden gut lesbar. Größte Risiken: kein Rig-Objekt (B3), Turm-Netzweg
kennt nur einen Typ (B4), Grid und Türme leben nur als Ereignisse (B8).
Die Lesbarkeit drücken die Kommentare, nicht der Code (B13).

## Befunde

| Kürzel | Schwere | Art | Befund | Stelle | Nachprüfung |
|---|---|---|---|---|---|
| B1 | hoch | Korrektheit | Monster hat keinen Tot-Zustand: `Die` und `ReachGoal` können im selben Frame zweimal laufen (zwei Türme, oder Ziel plus Treffer) — doppeltes Kopfgeld, `_livingMonsters` zweimal verringert, die Kampfphase endet dann falsch oder hängt. Richtung: ein Gone-Flag, das `TakeDamage`, `ApplyStatusEffect` und `Update` zuerst prüfen. | `Monster.cs` (`TakeDamage`, `Die`, `ReachGoal`), `GameClock.cs` (`ReportMonsterGone`) | bestätigt am Code; ob NGO den Fall nach `Despawn` zufällig abfängt, ist ungetestet |
| B2 | hoch | Korrektheit | Rollback legt Kacheln zurück, ohne zu prüfen, was dort inzwischen steht: Ein Turm auf einer früheren Weg-Zelle wird überschrieben (steht weiter, `HasTower` falsch, nie mehr abreißbar). Dazu wird das Ergebnis von `TryPayTiles` verworfen — Gratis-Kacheln bei leerem Vorrat. | `BuildGridNetMessenger.cs` (`RestorePath`, `AnnouncePlaceTileRpc`) | bestätigt |
| B3 | mittel | Architektur | Kein Rig-Objekt: Die Zuordnung Rig → Grid, View, Connectivity, RoutePlanner, SpawnPoint liegt in sechs parallelen Inspector-Arrays über fünf Klassen, gleiche Reihenfolge nur per Konvention; `rigId - 1` in sechs Klassen. Richtung: Komponente `Rig` je Rig-Wurzel, MatchSetup hält ein `Rig[]`. | `MatchSetup.cs`, beide Messenger, `MonsterSpawner.cs`, `PlayerSpawner.cs`, `SendBuilding.cs` | offen |
| B4 | mittel | Architektur | Turm-Netzweg auf einen Typ verdrahtet: Request trägt keinen Typ, Preis, Prefab, `Initialize` und Erstattung hängen an `_archerDefinition`. Richtung: Turm-Katalog mit Index wie bei den Monstern, platzierte Definition je Zelle merken. | `TowerNetMessenger.cs`, `BuildModeController.cs` | bestätigt; als Ausbau bekannt (M4, vier Rollen) |
| B5 | mittel | Korrektheit | Kachel-Abriss prüft host-seitig „belegt" statt „Kachel": Ein Remove-Request auf eine Turm-Zelle erstattet eine Kachel und leert die Zelle, der Turm bleibt stehen. Über die eigene UI nicht erreichbar. Richtung: `HasTile`. | `BuildGridNetMessenger.cs` (`RequestRemoveTileRpc`) | bestätigt |
| B6 | mittel | Korrektheit | Spielerlimit bis 6 (Rest aus dem Vorprojekt), das Spiel hat vier Rigs: Spieler 5 und 6 bekämen kein Grid und keinen SpawnPoint. Richtung: eine Konstante für die Rig-Zahl, auch für `MatchSnapshot`. | `HostOptionsPanel.cs` (`MAX_PLAYER_LIMIT`), `MatchSnapshot.cs` (`MAX_SEATS`) | Konstanten bestätigt; Array-Längen in der Szene offen |
| B7 | mittel | Architektur | Session-Dienst gehört dem MainMenuController und stirbt mit der Menü-Szene: Quit ruft nur `Shutdown`, `LeaveAsync` wird nie erreicht; Host-Abgang wird in der GameWorld von niemandem behandelt; der Ladebildschirm bleibt je Runde als Duplikat liegen (`DontDestroyOnLoad`, Kommentar überholt). | `MainMenuController.cs`, `IngameMenuPanelUI.cs`, `LoadingScreenController.cs`, `RelaySessionService.cs` | offen |
| B8 | mittel bei Rejoin, sonst niedrig | Architektur | Kacheln und Türme entstehen nur durch Announce-RPCs, die Boards sind replizierter Zustand — ein Wiederkehrer hätte Boards, aber leere Grids. Für den heutigen Stand in Ordnung. | beide Messenger, `MatchSetup.cs` | offen; Rejoin-Entscheid steht für den 05.02. (ROADMAP M5) |
| B9 | mittel | Konsistenz | Namensfamilien nicht zu Ende gezogen: `gameId` noch in `ResourceBoard`, `LivesBoard`, `ResourceHudUI`, `SendBuilding`, `SendBuildingSelector`, `Tool_MapLayout`; `seatIndex`; Felder `_net`, `_towerNet`, `_pathGridNet` für NetMessenger-Klassen; `_rigRouters` für RoutePlanner; „archer" in der generischen Turmschicht. | viele | offen; als Rest bekannt (ROADMAP P-R) |
| B10 | mittel | Konsistenz | Drei Wege zur selben Abhängigkeit (Inspector-Feld, `Instance`, Szenensuche) ohne Regel, teils gemischt in einer Klasse. Die vier `Instance`-Zeiger selbst sind vertretbar. Richtung: Regel aufschreiben, Ausreißer angleichen. | `BuildModeController.cs`, `SendBuildingSelector.cs`, `IngameMenuPanelUI.cs`, `LobbyPlayer.cs` | offen |
| B11 | mittel bis niedrig | Architektur | BuildModeController (523 Zeilen) trägt Hotkeys, drei Werkzeuge, zwei Raycast-Arten, Vorprüfung, Panels, Ghost; `UpdateTileTool` und `UpdateTowerTool` wiederholen dieselbe Kette. Keine God-Class, aber die Klasse, die als erste kippt. | `BuildModeController.cs` | offen |
| B12 | mittel bis niedrig | Architektur | Stapel-Identität ist die C#-Klasse, nicht das Asset: zwei verschiedene Slow-Assets teilen einen Stapel, es gilt die Grenze des ankommenden Assets; `BuildEffect` läuft vor der Prüfung. Richtung: Instanz merkt sich ihre Definition, verglichen wird das Asset. | `Monster.cs` (`ApplyStatusEffect`) | offen (Code vom selben Tag, Befund plausibel) |
| B13 | mittel | Lesbarkeit | Kommentare: wechselnde Metaphern für dieselbe Sache (letter, mail, drawer, till, purse …), Verweise auf Harness-Kürzel und -Dokumente (P-B7, „refactor round", DECISIONS, ROADMAP), deutsche Begriffe im englischen Code, Lernnotizen, rund ein Dutzend veraltete Aussagen (Liste im Bericht). Richtung: ein Begriff je Sache, keine externen Verweise, „later/today/old" löschen. | quer | offen |
| B14 | niedrig bis mittel | Architektur | Statischer UI-Zustand überlebt Szenenwechsel (`ActiveUiMode._currentMode`, `IngameMenuPanelUI.IsOpen`), aufgeräumt wird nur im Quit-Weg. | `ActiveUiMode.cs`, `IngameMenuPanelUI.cs` | offen |
| B15 | niedrig | Lesbarkeit | ResourceBoard: siebenmal derselbe Methodenrumpf. Richtung: ein privater Helfer `TryGetRow`. | `ResourceBoard.cs` | offen |
| B16 | niedrig | Konsistenz | Zwei Logging-Welten: neuer Code über `GameLog`, übernommener über `#if UNITY_EDITOR Debug.LogError` (16 Stellen, im Build stumm); TowerNetMessenger lehnt fünfmal ohne Log ab. | `SceneLoader.cs`, `LoadingScreenController.cs`, `MainMenuController.cs`, `RelaySessionService.cs` u. a. | Turm-Teil bestätigt und bekannt (ROADMAP P-R); Rest offen |
| B17 | niedrig | Lesbarkeit | Toter oder ungenutzter Code: `MonsterSpawner._rigConnectivities`, Parameter `senderClientId` samt TODO, `CanReachExit` mit `blockedCells`, `TowerBase.Range`, `IsValidDestination` (immer true), Mausempfindlichkeit in `GameSettings`, `WorldName`, `StartGame()`, `Tool_BuildIngameMenu.cs`. | quer | offen; `IsValidDestination` bekannt (ROADMAP P-R, Block 4) |
| B18 | niedrig | Konsistenz | Kleine Konventionsbrüche: fehlende Tooltips und Summaries, drei if-Stile, `var` an drei Stellen, alter RPC-Stil in `LobbyPlayer`, Shift hart verdrahtet, Magic Numbers (`RequestSendMonsterRpc(0)`, `_maxPlayers = 4`), Projektname im Kopf dreifach geschrieben. | quer | offen |
| B19 | niedrig | Performance | `GameClockUI` baut drei Strings je Frame; `TileView` erzeugt per `.material.color` je Kachel eine Material-Kopie, die `RemoveTile` nicht zerstört. | `GameClockUI.cs`, `TileView.cs` | offen |

## Was laut Gutachter gut ist und bleiben soll

Request/Announce-Paar mit einem Schreibpfad · BuildGrid als reine
Datenklasse · PathConnectivity und RoutePlanner (Distanzfeld mit
Dirty-Zähler) · Definition gegen Laufzeit · Turm-Design (ein
`TowerBase`, zustandslose Strategie, `DealHit` mit „erst Effekte, dann
Schaden") · Status-Effekt-Grundform (abgeleitetes Tempo) · GameClock
(End-Zeitstempel auf Serverzeit) · ResourceBoard-Ereignis ·
UI-Modus-System im Kern · `ISessionService`/`RelaySessionService`
(„sauberste Klasse im Projekt") · GameLog · Owner-Muster der
Spielfigur · `TryXxx`-Muster, `BuildTool`-Enum.

## Vom Gutachter nicht beurteilt

Szenen, Prefabs, Inspector-Verdrahtung; Laufzeitverhalten (nichts
ausgeführt); Balancing und Spielgefühl; `ResourceHudUI` löst die eigene
Rig-Nummer nur einmal in `Start` auf (Muster uneinheitlich, Wirkung
offen).
