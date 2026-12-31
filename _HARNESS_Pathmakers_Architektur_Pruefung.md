# _HARNESS_Pathmakers_Architektur_Pruefung.md — Unabhängige Architektur-Prüfung Pathmakers TD

Ownership: Nur die Befunde der unabhängigen Architektur-Prüfung vom
2026-12-30 über Code, Szenen und Prefabs von Pathmakers TD. Temporäre
Befundliste, bis jeder Punkt entschieden ist. Ein Befund ist eine
Beobachtung, kein Auftrag.
Format: Kürzel, Stelle, Problem, Kosten, Vorschlag, Einordnung.

**Herkunft:** Ein frischer Agent (Fable) ohne Vorwissen. Nur lesend.
Am Unity-Repo wurde nichts geändert, nichts kompiliert, nichts gespielt.

**Stand des Codes:** `768a70c Update V 0.0028`. `git status --short`
zeigt keine offenen Änderungen (Arbeitsbaum sauber, zweimal geprüft).

**Was geprüft wurde:**

| Bereich | Umfang | Wie |
|---|---|---|
| `Assets/Scripts/` | 80 Dateien | jede Datei ganz gelesen |
| `Assets/Editor/` | 5 Dateien | jede Datei ganz gelesen |
| `Assets/Scenes/GameWorld.unity` | Hierarchie, Komponenten, Verdrahtung der eigenen Skripte, Prefab-Overrides | per Auswertung der YAML-Datei |
| `Assets/Scenes/MainMenu.unity`, `EndScene.unity`, `Testarea.unity` | Hierarchie bis Tiefe 2, Knopf-Methoden | per Auswertung |
| `Assets/Prefabs/` | 12 von 17 Prefabs (alle außer vier Menü-Prefabs) | Hierarchie und Skript-Felder |
| Karte „Code-Lageplan" (`scratchpad\lageplan\index.html`) | Text, Zahlen, Datenblock `architecture-data` | erst NACH dem eigenen Bild geöffnet |

**Was nicht geprüft wurde:** steht in Abschnitt 9.

**Lesart der Stellen:** Pfade sind relativ zu `Assets/`. Die Zahl nach
dem Doppelpunkt ist die Zeile in der Datei.

**Zahl der Befunde:** P 17 · S 11 · N 16 · H 13 · F 14 · K 15.

---

## 1. Kurzfassung

1. **Der Build bricht vermutlich ab (F1).** `Scripts/Towers/TowerBase.cs:26` bindet `UnityEditor.Experimental.GraphView` ein. Diesen Namensraum gibt es nur im Editor. Es gibt keine asmdef, die das abfängt.
2. **Verlässt der Host ein laufendes Match, bleiben die Gäste in der Szene stehen (F5).** Kein Skript in GameWorld reagiert auf einem Gast auf den Verbindungsverlust.
3. **Das Match-Ende geht an der Sitzungs-Schicht vorbei (F8, S7).** `MatchExit` ruft `NetworkManager.Shutdown()` direkt. `RelaySessionService.Leave` läuft nie. Die Sitzung beim Dienst wird für den Host nicht verlassen.
4. **Die Sitzzahl hat sechs Besitzer (P4, S1).** Fünf Bretter und `MatchSetup` leiten sie jeweils selbst aus `ConnectedClientsIds` ab. Dass Index = rigId − 1 überall passt, ist nur Abmachung.
5. **`Monster` bucht selbst auf drei Bretter, die Uhr und das Rig (P2, S2).** Die Abmeldung steht dreimal im Code.
6. **`BuildModeController` trägt Eingabe, Werkzeug-Zustand, Vorschau, Kosten-Vorprüfung und Panel-Öffnen (P1, S3).** 624 Zeilen, größte Datei.
7. **Das Rig ist nur halb ein Objekt (H4, S4).** Die Komponente `Rig` hängt nur in der Szene am Prefab. Sende-Gebäude und Spieler-Startpunkt liegen außerhalb. Turm-Register und Weg-Sicherung liegen in den Briefkästen.
8. **Ausscheiden wird nur am Host-Tor geprüft, und nur an drei von sechs Toren (P7, F9).** Kasse und Vorrat eines ausgeschiedenen Sitzes laufen weiter, obwohl zwei Kommentare „eingefroren" sagen.
9. **Im HUD-Prefab sind Ressourcen-Leiste und beide Uhren abgeschaltet, die Platzhalter sind an (H1, H2).** Ob das Absicht eines laufenden Umbaus ist, sagt die Datei nicht.
10. **Die Karte stimmt in ihren Zahlen und Zeilen.** Sie irrt bei „vier Bretter" (K1), bei der Schicht von `MatchExit` und `MatchSnapshot` (K2) und kennt alles nicht, was erst in Szene und Prefab sichtbar wird (K3, K13).

---

## 2. Die Architektur, wie der Prüfer sie liest

### 2.1 Vier Szenen, ein Weg

| Szene | Wer steuert | Was überlebt den Wechsel |
|---|---|---|
| MainMenu | `MainMenuController` + `RelaySessionService` (als `ISessionService`) | `NetworkManager`, `LoadingCanvas` (`DontDestroyOnLoad`), die `LobbyPlayer`-Objekte |
| GameWorld | Objekt `GameNetwork` (12 Komponenten) | statisch: `MatchSnapshot`, `ActiveUiMode`, `IngameMenuPanelUI.IsOpen`, `GameLog` |
| EndScene | `EndSceneController` liest `MatchSnapshot` | — |
| Testarea | alter Probe-Aufbau (H9) | — |

Weg: MainMenu → (NGO-Szenenwechsel über `SceneLoader.LoadNetwork`) → GameWorld → (`MatchExit.LeaveToEndScene`: Bühne räumen, Snapshot, Shutdown, lokaler Szenenwechsel) → EndScene → MainMenu.

### 2.2 Die Systeme und wem welcher Zustand gehört

| System | Klassen | Zustand | Schreiber |
|---|---|---|---|
| Sitzung | `ISessionService`, `RelaySessionService` | `_session`, `_isBusy` | nur der Dienst selbst; lebt als Feld in `MainMenuController` |
| Lobby | `LobbyPlayerSpawner`, `LobbyPlayer`, `LobbyPanel`, `LobbyPlayerRow`, `LobbyChat` | Name, Bereit, Ping je Spieler (3 NetworkVariable) | Host; Gäste bitten per `[ServerRpc]` |
| Sitz-Tafel | `MatchSetup` | `_assignedClients`, `_seatStates` (2 NetworkList), `_rigs` (Szene) | Host; `TryEliminateSeat` einziger Schreiber von Eliminated |
| Bretter | `LivesBoard`, `ResourceBoard`, `StatsBoard`, `SendStockBoard`, Ergebnis-Zeilen in `MatchReferee` | je eine NetworkList | Host |
| Runde | `GameClock` | Phase, Phasen-Ende, nächster Einkommens-Takt, Rundenzahl (4 NetworkVariable), `_livingMonsters` (nur Host) | Host; Zähler wird von `MonsterSpawner` und `Monster` gemeldet |
| Regel | `MatchReferee`, `MatchExit`, `MatchSnapshot` | `_matchState`, `_seatResults` | Host; `MatchSnapshot` schreibt jede Maschine für sich |
| Rig | `Rig`, `BuildGrid`, `TileView`, `PathConnectivity`, `RoutePlanner`, `DefaultPathBuilder` | Zellen-Tabelle, Kachel-Objekte, Distanzfeld, Gabel-Zähler | Tabelle: drei Schreiber (P5) |
| Bau-Netz | `BuildGridNetMessenger`, `TowerNetMessenger` | `_lastGoodPaths` (Host), `_spawnedTowers` (jede Maschine) | Host prüft, Announce schreibt überall |
| Bau-Eingabe | `BuildModeController`, `BuildOrderQueue`, `BuildGhost`, `BuildBarUI` | aktives Werkzeug, Auftrags-Schlange | lokal / Besitzer der Figur |
| Monster | `MonsterSpawner`, `Monster`, `MonsterDefinition`, `MonsterSkill`, Status-Effekte | Sende-Pools (Host), Katalog (Szene), Leben und Route je Monster (Host) | Host |
| Türme | `TowerBase`, `TowerDefinition`, drei `…AttackStrategy` | Ziel, Abklingzeit | Host; Turm ist kein NetworkObject |
| Spieler | `PlayerSpawner`, `PlayerMotor`, `ClickCommandInput`, `ClickMarker`, `StrategyCamera` | NavMeshAgent | Besitzer der Figur |
| HUD | `InfoPanelUI` + 3 Kinder, `DefeatPanelUI`, `IngameMenuPanelUI`, `ResourceHudUI`, `GameClockUI`, `PanelBlockerUI`, `ActiveUiMode` | wer „auf der Bühne" steht (statisch) | lokal |

### 2.3 Wer läuft wo

| Läuft auf | Was |
|---|---|
| nur Host | alle `Request…Rpc`-Körper, `GameClock.Update`, die Takte in `ResourceBoard` und `SendStockBoard`, `MonsterSpawner.ReleaseWave`/`SpawnColumn`, `Monster.Update`, `TowerBase.Update`, `MatchReferee`-Regel, `PlayerSpawner.Start`, `LobbyPlayerSpawner` |
| nur Besitzer der Figur | `PlayerMotor` (Agent an), `ClickCommandInput`, `BuildOrderQueue` |
| jede Maschine | alle `Announce…Rpc`-Körper, `DefaultPathBuilder.Start`, `UpdateValidityTint`, `Monster.OnNetworkSpawn` (Farbe), HUD, Kamera, `BuildModeController`, `MatchExit`, `MatchSnapshot.Capture` |

### 2.4 Netz-Inventar (selbst gezählt)

| Art | Anzahl | Wo |
|---|---|---|
| NetworkBehaviour | 15 | `BuildGridNetMessenger`, `BuildOrderQueue`, `GameClock`, `LivesBoard`, `MatchReferee`, `ResourceBoard`, `SendStockBoard`, `StatsBoard`, `Monster`, `MonsterSpawner`, `LobbyPlayer`, `MatchSetup`, `ClickCommandInput`, `PlayerMotor`, `TowerNetMessenger` |
| RPC | 15 | `BuildGridNetMessenger` 4 · `TowerNetMessenger` 4 · `LobbyPlayer` 4 · `ResourceBoard` 1 · `MonsterSpawner` 1 · `PlayerMotor` 1 |
| NetworkList | 7 | `MatchSetup` 2 · `LivesBoard` · `ResourceBoard` · `StatsBoard` · `SendStockBoard` · `MatchReferee` |
| NetworkVariable | 9 | `GameClock` 4 · `MatchReferee` 1 · `Monster` 1 · `LobbyPlayer` 3 |
| eigene Events | 7 | `LivesChanged`, `RowChanged`, `StockChanged`, `SeatStateChanged`, `MatchFinished`, `SessionEnded`; dazu die NetworkVariable von `LobbyPlayer`, die offen herausgegeben werden |
| statischer Zugriff | 8 | 4× `Instance` (`MatchSetup`, `BuildGridNetMessenger`, `TowerNetMessenger`, `MonsterSpawner`) · `IngameMenuPanelUI.IsOpen` · `ActiveUiMode` · `MatchSnapshot` · `GameLog` |
| Szenen-Suche zur Laufzeit | 12 Stellen | `MatchExit` 5 · `LobbyPlayer` 3 · `IngameMenuPanelUI` 1 · `SendBuildingSelector` 1 · `BuildModeController` 1 · `StrategyCamera` 1 |

### 2.5 Das tragende Muster

Request → Prüfkette auf dem Host → Announce auf jeder Maschine. Das Muster ist in beiden Briefkästen sauber durchgehalten. Bretter sind Zustand (NetworkList), Raster und Türme sind Ereignisse (RPC). Daten-Blätter (ScriptableObject) sind von Laufzeit-Kopien getrennt. Das ist die Stärke des Codes. Die Befunde unten liegen fast alle an den Rändern dieses Musters: wer zählt Sitze, wer bucht, wer kennt wen über Statik.

---

## 3. Problemstellen

### P1 — `BuildModeController` trägt fünf Aufgaben
- **Stelle**: `Scripts/Building/BuildModeController.cs:141-170` (Verteiler), `:208-240` (Werkzeug-Zustand), `:247-294`, `:301-363`, `:390-433` (je ein Werkzeug), `:441-464` (Vorschau), `:538-571` (Panels öffnen), `:578-623` (eigenes Rig und eigene Schlange suchen).
- **Was ist das Problem**: Eine Klasse fragt die Tasten ab, hält das aktive Werkzeug, führt zwei Vorschauen, rechnet freie Kacheln und freies Gold (`:272`, `:412`), öffnet zwei Panels und sucht sich Rig, Briefkasten und Schlange selbst.
- **Was es beim Programmieren kostet**: Jedes neue Werkzeug und jeder neue Bau-Typ ändert diese eine Datei an drei bis vier Stellen. Der Klick „Panel öffnen" steht in drei Zweigen (`:166`, `:249`, `:392`).
- **Vorschlag**: siehe S3.
- **Einordnung**: hoch — hier landet jede neue Bau-Funktion.

### P2 — `Monster` bucht selbst auf drei Bretter, die Uhr und das Rig
- **Stelle**: `Scripts/Monsters/Monster.cs:107` (neun Parameter), `:245-256`, `:262-272`, `:279-288`; `Scripts/Monsters/MonsterSpawner.cs:262`.
- **Was ist das Problem**: `InitializeMonster` bekommt `LivesBoard`, `GameClock`, `ResourceBoard`, `StatsBoard` und `Rig` durchgereicht. Jeder der drei Ausgänge setzt selbst `_state`, ruft `ReportMonsterGone`, `UnregisterMonster` und bucht dann.
- **Was es beim Programmieren kostet**: Ein vierter Ausgang oder eine neue Buchung heißt: drei Methoden gleich halten und die Parameterliste verlängern. Die Reihenfolge ist tragend: `ReachGoal` meldet sich ab, BEVOR `DeductLives` den Sitz ausscheiden lässt (`:282-284`). Das steht nirgends.
- **Vorschlag**: siehe S2.
- **Einordnung**: hoch — eine Welt-Figur kennt den halben Spielstand.

### P3 — `MatchSetup` hat vier Aufgaben und drei Zugangswege
- **Stelle**: `Scripts/Networking/MatchSetup.cs:45-49`, `:101`, `:136`, `:176`, `:192`, `:215-238`, Kommentar `:52-55`; Zugriff per Suche `Scripts/Sending/SendBuildingSelector.cs:78`; Zugriff per `Instance` in `BuildModeController.cs:601`, `BuildOrderQueue.cs:248`, `PlayerSpawner.cs:51`, `MatchExit.cs:126`.
- **Was ist das Problem**: Lotterie, Sitz-Zustände, Sende-Ziel-Ring und Rig-Register liegen in einer Klasse. Erreicht wird sie per `[SerializeField]` (9 Klassen), per `Instance` (4) und per `FindAnyObjectByType` (1). Der Kommentar `:54` schreibt beide Wege als gewollt fest.
- **Was es beim Programmieren kostet**: Wer `MatchSetup` ändert, findet die Abhängigen nicht mit einer Suche. `GetRigGrid` und `GetRigView` sind reine Durchreicher neben `GetRig(...).GetGrid()`. Beide Schreibweisen stehen im selben Briefkasten (`BuildGridNetMessenger.cs:104` und `:183`).
- **Vorschlag**: siehe S1 und S5.
- **Einordnung**: hoch — 14 Laufzeit-Klassen hängen daran.

### P4 — Die Sitzzahl hat sechs Besitzer
- **Stelle**: `GameState/LivesBoard.cs:49`, `GameState/ResourceBoard.cs:111`, `GameState/StatsBoard.cs:83`, `GameState/MatchReferee.cs:119`, `GameState/SendStockBoard.cs:56`, `Networking/MatchSetup.cs:80`; abweichend `MatchSetup.cs:271` (`_seatStates` hat `_rigs.Length` Einträge); feste 4 in `GameState/MatchSnapshot.cs:52`, `UI/HostOptionsPanel.cs:39`, `UI/LobbyPanel.cs:53`.
- **Was ist das Problem**: Jedes Brett füllt in `OnNetworkSpawn` so viele Zeilen, wie `ConnectedClientsIds` gerade lang ist. Keines fragt `MatchSetup`. Dass Zeile i zum Rig i+1 gehört, gilt nur, weil alle am selben Objekt im selben Moment spawnen.

| Liste | Länge bei 2 Spielern |
|---|---|
| `_assignedClients`, Leben, Ressourcen, Statistik, Ergebnis | 2 |
| `_seatStates` | 4 |
| Sende-Vorrat | 2 × 16 = 32 |

- **Was es beim Programmieren kostet**: Ein Nachzügler, ein Rejoin oder ein fünftes Brett verlangt, sechs Stellen gleich zu ändern. Sechsmal steht derselbe Index-Schutz in `ResourceBoard` (`:157`, `:177`, `:194`, `:230`, `:250`, `:268`, `:288`), `StatsBoard` löst ihn einmal über `TryGetRow` (`:189`).
- **Vorschlag**: siehe S1.
- **Einordnung**: hoch — stiller Vertrag ohne Besitzer.

### P5 — Die Zellen-Tabelle hat drei Schreiber
- **Stelle**: `Building/BuildGridNetMessenger.cs:257`, `:271`; `Towers/TowerNetMessenger.cs:143`, `:219`; `Building/DefaultPathBuilder.cs:46`.
- **Was ist das Problem**: `BuildGrid.SetContent` wird von beiden Briefkästen und vom Start-Weg gerufen. Beide „Empty"-Schreiber prüfen nicht, was vorher auf der Zelle stand. Der Kopf von `BuildGridNetMessenger` nennt sich „the single place that writes grid and view" (`:48-49`), der von `TowerNetMessenger` sagt dasselbe für sich (`:42-43`).
- **Was es beim Programmieren kostet**: Die Regel „eine Zelle trägt Kachel oder Turm" lebt nur in den Prüfketten der Requests. Ein dritter Bau-Typ bringt einen vierten Schreiber.
- **Vorschlag**: siehe S4.
- **Einordnung**: mittel — heute durch die Host-Prüfung gedeckt.

### P6 — Zwei Muster für „eigene rigId auflösen", eines mit Zeit-Annahme
- **Stelle**: einmal in `Start`: `HUD/ResourceHudUI.cs:55`, `HUD/DefeatPanelUI.cs:59`, `HUD/SendBuildingPanelUI.cs:122`, `Networking/PlayerSpawner.cs:51`. Jeden Frame nachfragen: `Building/BuildModeController.cs:146`, `:597-623`, `Building/BuildOrderQueue.cs:101`, `:245-264`, `Sending/SendBuildingSelector.cs:77-85`.
- **Was ist das Problem**: Die `Start`-Variante setzt voraus, dass `MatchSetup` schon gespawnt ist und die Sitz-Liste beim Gast schon angekommen ist. Die Nachfrage-Variante setzt nichts voraus. Liefert `GetRigId` in `Start` 0, filtert `HandleRowChanged` (`ResourceHudUI.cs:76`) für immer alles weg.
- **Was es beim Programmieren kostet**: Bei jedem neuen HUD-Teil muss man wissen, welches Muster gilt. Der Fehlerfall ist stumm.
- **Vorschlag**: Ein Besitzer der Antwort „mein Rig", die erst dann gültig gemeldet wird, wenn die Tafel da ist (ein Event oder eine Abfrage mit Ja/Nein an `MatchSetup`).
- **Einordnung**: mittel — ob die Annahme auf einem Gast immer hält, ist nicht geprüft (F11).

### P7 — Ausscheiden wird nur am Host-Tor geprüft, und nur an drei von sechs Toren
- **Stelle**: mit Türsteher: `BuildGridNetMessenger.cs:98`, `TowerNetMessenger.cs:101`, `MonsterSpawner.cs:156`. Ohne: `BuildGridNetMessenger.cs:131-167`, `TowerNetMessenger.cs:153-179`, `ResourceBoard.cs:303-317`. Revier-Prüfung viermal gleich: `BuildGridNetMessenger.cs:91`, `:136`, `TowerNetMessenger.cs:94`, `:158`.
- **Was ist das Problem**: Jeder Request baut seine Prüfkette selbst. Die Sitz-Prüfung fehlt bei beiden Abriss-Requests und beim Kachel-Kauf. Auf dem Client gibt es gar keine Sitz-Prüfung: `BuildModeController` und `BuildBarUI` laufen für einen ausgeschiedenen Spieler weiter.
- **Was es beim Programmieren kostet**: Jeder neue Request muss an zwei bis drei Prüfzeilen denken. Vergisst man eine, fällt es nicht auf.
- **Vorschlag**: siehe S5.
- **Einordnung**: mittel — die Lücke beim Kachel-Kauf wirkt sich aus (F9).

### P8 — Drei Bauarten für Panels, zwei Mechanismen für „Eingabe gesperrt"
- **Stelle**: `HUD/InfoPanelUI.cs:43-66`, `HUD/DefeatPanelUI.cs:102-128`, `HUD/IngameMenuPanelUI.cs:58-99`; `IsOpen` gelesen in `BuildModeController.cs:143`, `ClickCommandInput.cs:74`, `StrategyCamera.cs:73`; `UiMode/ActiveUiMode.cs:26-59`.
- **Was ist das Problem**: Drei Klassen bauen „Panel zeigen, Bühne beanspruchen, Panel verstecken, Bühne freigeben" je selbst. Die Sperre der Eingabe läuft über das statische `IngameMenuPanelUI.IsOpen`, nicht über `ActiveUiMode`. `CloseCurrent` (`:57`) verlässt sich darauf, dass jeder Modus in `ExitMode` selbst `Release` ruft.
- **Was es beim Programmieren kostet**: Ein viertes Panel mit Sperre braucht ein zweites statisches Flag oder einen Umbau in drei Eingabe-Klassen. Vergisst ein Modus `Release`, bleibt die Bühne belegt und Escape öffnet das Menü nie mehr.
- **Vorschlag**: siehe S8.
- **Einordnung**: mittel.

### P9 — Verdeckte Kopplung durch Szenen-Suche und Statik auf demselben Objekt
- **Stelle**: `GameFlow/MatchExit.cs:123-132`; `HUD/IngameMenuPanelUI.cs:81`; `GameState/MatchReferee.cs:213-216`.
- **Was ist das Problem**: `MatchExit` sitzt auf `GameNetwork` neben `LivesBoard`, `ResourceBoard`, `StatsBoard`, `MatchReferee`, `GameClock`, sucht sie aber mit fünf `FindFirstObjectByType`. `_referee` hat es zusätzlich als Feld (`:37`). `MatchReferee` hat drei Felder, greift für den Abbau aber auf drei `Instance`-Zeiger. `IngameMenuPanelUI` sucht `MatchExit`, `DefeatPanelUI` im selben Prefab bekommt es als Feld (Szenen-Override).
- **Was es beim Programmieren kostet**: Im Inspector ist nicht sichtbar, wovon `MatchExit` und `MatchReferee` abhängen. Fehlt ein Brett, kehrt `CaptureSnapshot` stumm zurück (`:128-130`).
- **Vorschlag**: Ein Weg je Klasse. Was auf demselben Objekt liegt, als Feld.
- **Einordnung**: mittel.

### P10 — Zwei-Wege-Paare im Host-Kern
- **Stelle**: `GameClock.cs:103` ↔ `MonsterSpawner.cs:204`, `:227`; `SendStockBoard.cs:57`, `:105`, `:154` ↔ `MonsterSpawner.cs:164`, `:176`; `Monster.cs:136` ↔ `MonsterSpawner.cs:261-264`.
- **Was ist das Problem**: Die Uhr ruft den Spawner, der Spawner meldet der Uhr die Größe. Das Vorrats-Brett fragt den Spawner nach der Katalog-Größe, der Spawner schreibt das Brett. Das Monster holt seine Farbe über `MonsterSpawner.Instance`.
- **Was es beim Programmieren kostet**: Keine der vier Klassen lässt sich einzeln ändern oder in einer Probe-Szene allein aufstellen.
- **Vorschlag**: siehe S6 (Katalog) und S2 (Meldungen).
- **Einordnung**: mittel.

### P11 — Vier Takte in drei Klassen, keiner kennt Match-Ende oder Sitz
- **Stelle**: `GameClock.cs:66-76` (Einkommen und Bau-Timer), `ResourceBoard.cs:128-145` (Diamanten-Tropf), `SendStockBoard.cs:73-93` (Auffüllen).
- **Was ist das Problem**: Drei Klassen führen eigene Zeitpunkte über `NetworkManager.ServerTime`. Keiner fragt `MatchReferee.GetMatchState()` oder den Sitz-Zustand.
- **Was es beim Programmieren kostet**: Pause, Match-Ende oder „ausgeschieden bekommt nichts mehr" muss an drei Stellen nachgezogen werden.
- **Vorschlag**: siehe S10.
- **Einordnung**: mittel.

### P12 — Das Turm-System kennt genau einen Typ, an drei Stellen
- **Stelle**: `Towers/TowerNetMessenger.cs:57`, `:60`, `:63`, `:129`, `:148`, `:193`; `Building/BuildModeController.cs:72`, `:412-414`, `:443-450`; `Building/BuildOrderQueue.cs:153`; `Towers/TowerDefinition.cs:53`.
- **Was ist das Problem**: Der Briefkasten hält `_archerDefinition` und `_archerPrefab`. `BuildModeController` hält ein zweites Feld `_archerDefinition` (zweite Quelle derselben Wahrheit). Die Vorschau hängt am Daten-Blatt, das echte Prefab am Briefkasten. Der RPC trägt keinen Typ.
- **Was es beim Programmieren kostet**: Ein zweiter Turm-Typ ändert RPC-Signatur, Briefkasten, Controller, Schlange und Erstattung zugleich.
- **Vorschlag**: Das Daten-Blatt besitzt Prefab und Vorschau. Ein Katalog besitzt die Typ-Nummer (siehe S6).
- **Einordnung**: mittel — im älteren Gutachten als B4 geführt, weiter offen.

### P13 — Eingabe-Aktionen werden an fünf Stellen nach fünf Regeln eingeschaltet
- **Stelle**: `BuildModeController.cs:125-139` (an/aus), `SendBuildingSelector.cs:48-56` (an/aus), `StrategyCamera.cs:64-69` (an in `Start`, nie aus), `ClickCommandInput.cs:69` (an in `OnNetworkSpawn`, nie aus), `IngameMenuPanelUI.cs:42-45` (an, nie aus).
- **Was ist das Problem**: `_placeAction` und `_leftClickAction` sind dieselbe Aktion (GameWorld.unity, beide Felder zeigen auf `-1218116378661361461`). Zwei Komponenten schalten sie unabhängig an und aus.
- **Was es beim Programmieren kostet**: Schaltet man eine der beiden Komponenten ab, verliert die andere ihre Aktion. Heute sitzen beide am selben Objekt `BuildMode`, darum fällt es nicht auf.
- **Vorschlag**: Ein Besitzer für das An- und Ausschalten der Aktions-Karte.
- **Einordnung**: niedrig.

### P14 — Zwei RPC-Schreibweisen, offene NetworkVariable, Suche bei jedem Chat-Satz
- **Stelle**: `Networking/LobbyPlayer.cs:131`, `:153`, `:164`, `:190` (`[ServerRpc]`/`[ClientRpc]`), `:68-78` (NetworkVariable als öffentliche Eigenschaft), `:87`, `:96`, `:193` (Suche).
- **Was ist das Problem**: Die Lobby stammt aus dem Vorprojekt. Sie nutzt die alte RPC-Form, gibt NGO-Typen nach außen und sucht `LobbyPanel` und `LobbyChat` in der Szene. Die Bretter tun das Gegenteil („NGO types stay inside this class", `LivesBoard.cs:96`).
- **Was es beim Programmieren kostet**: Zwei Regelwerke im selben Projekt. `LobbyPlayerRow` hängt direkt an NGO (`UI/LobbyPlayerRow.cs:77-79`).
- **Vorschlag**: Eine Form. Die Lobby meldet über eigene Events wie die Bretter.
- **Einordnung**: niedrig.

### P15 — Vorschau stellen und skalieren gibt es doppelt
- **Stelle**: `BuildModeController.cs:441-453`, `:617-621`; `BuildOrderQueue.cs:151-168`, `:215-221`; ähnlich `TileView.cs:114-126`.
- **Was ist das Problem**: Beide Klassen entscheiden selbst „Turm-Vorschau oder Kachel-Vorschau", beide skalieren selbst auf `CellSize`.
- **Was es beim Programmieren kostet**: Eine dritte Vorschau-Art wird an zwei Stellen eingebaut.
- **Vorschlag**: `BuildGhost` (oder das Daten-Blatt) besitzt „welche Vorschau für welchen Auftrag".
- **Einordnung**: niedrig.

### P16 — `DefaultPathBuilder` nimmt eine Lage der Marker an
- **Stelle**: `Building/DefaultPathBuilder.cs:38-52`; `Building/PathConnectivity.cs:118`, `:136`.
- **Was ist das Problem**: Die Schleife läuft von `exitCell.x` bis `entryCell.x` in der Zeile `exitCell.y`. Liegt der Eingang links vom Ausgang oder in einer anderen Zeile, entsteht kein oder ein falscher Weg. Gesperrt wird trotzdem `entryCell`. Die Annahme steht nur als „Rig contract" in zwei Kommentaren.
- **Was es beim Programmieren kostet**: Ein gedrehtes oder gespiegeltes Rig bricht still.
- **Vorschlag**: Die Annahme prüfen und melden, oder den Start-Weg aus dem Rig-Objekt ableiten.
- **Einordnung**: niedrig — die vier Rigs sind Instanzen desselben Prefabs.

### P17 — `GameClock` zählt Monster über drei Melder
- **Stelle**: `GameClock.cs:52`, `:118-148`; Melder `MonsterSpawner.cs:204`, `:227`, `Monster.cs:253`, `:265`, `:282`.
- **Was ist das Problem**: `_livingMonsters` wird von außen hoch- und heruntergezählt. Stimmt eine Meldung nicht, endet die Kampfphase nie oder zu früh. Die Uhr prüft nichts nach.
- **Was es beim Programmieren kostet**: Jeder neue Weg, auf dem ein Monster verschwindet, muss an die Meldung denken. `Rig._monsters` führt dieselbe Wahrheit ein zweites Mal (`Rig/Rig.cs:47`).
- **Vorschlag**: Ein Besitzer der Zahl „Monster unterwegs" (die Rigs zusammen plus die offenen Kolonnen), den die Uhr fragt.
- **Einordnung**: mittel.

---

## 4. Besserer Schnitt

### S1 — Die Sitz-Tafel besitzt die Sitzzahl, die Bretter fragen sie
- **Stelle**: wie P4.
- **Was ist das Problem**: Sechs Klassen entscheiden je selbst, wie viele Sitze es gibt.
- **Was es beim Programmieren kostet**: wie P4.
- **Vorschlag**: Genau eine Klasse weiß, welche Sitze besetzt sind. Die Bretter legen ihre Zeilen nach dieser Antwort an. Die 4 steht an einer Stelle. Der Zugriff „Zeile zu rigId" hat eine gemeinsame Form.
- **Einordnung**: hoch — der Vertrag Index = rigId − 1 trägt jedes Brett.

### S2 — Das Monster meldet, was ihm geschah; gebucht wird an einer Stelle
- **Stelle**: wie P2.
- **Was ist das Problem**: Die Figur kennt Leben, Gold, Statistik, Uhr.
- **Was es beim Programmieren kostet**: wie P2.
- **Vorschlag**: `Monster` besitzt nur Leben, Route, Effekte und den Zustand „weg, Grund: getötet / durch / entfernt". Eine Host-Stelle hört das und bucht. Das Monster darf sein Daten-Blatt kennen, nicht die Bretter.
- **Einordnung**: hoch.

### S3 — Bau-Eingabe nach Zuständigkeit schneiden
- **Stelle**: wie P1.
- **Was ist das Problem**: fünf Aufgaben in einer Klasse.
- **Was es beim Programmieren kostet**: wie P1.
- **Vorschlag**: Ein Besitzer für „welches Werkzeug ist aktiv" (das ist der `IUiMode`). Je Werkzeug ein eigener Besitzer seines Frames. Ein Besitzer für „Klick auf gebautes Ding öffnet Panel". Die Frage „kann ich mir das leisten" gehört dem, der den Vorrat kennt, nicht der Maus.
- **Einordnung**: hoch.

### S4 — Das Rig besitzt, was zum Rig gehört
- **Stelle**: `Rig/Rig.cs:31-50`; `Towers/TowerNetMessenger.cs:70`, `:249-256`; `Building/BuildGridNetMessenger.cs:67`; Szene: H4.
- **Was ist das Problem**: Turm-Register je Rig liegt im Turm-Briefkasten. Die Weg-Sicherung je Rig liegt im Kachel-Briefkasten. Sende-Gebäude und Spieler-Startpunkt liegen außerhalb des Rig-Objekts. Die Tabelle hat drei Schreiber (P5).
- **Was es beim Programmieren kostet**: „Rig abbauen" (`MatchReferee.cs:204-221`) muss fünf Stellen kennen.
- **Vorschlag**: `Rig` besitzt Tabelle, Kacheln, Türme, Monster, Figur, Sende-Gebäude und die letzte gültige Weg-Kopie. Die Briefkästen prüfen und rufen das Rig. Abbau ist dann eine Frage an das Rig.
- **Einordnung**: hoch — das Rig-Objekt ist am 29.12. begonnen und steht auf halbem Weg.

### S5 — Ein Tor für alle Anfragen
- **Stelle**: wie P7.
- **Was ist das Problem**: Sechs Requests, sechs handgebaute Prüfketten.
- **Was es beim Programmieren kostet**: wie P7.
- **Vorschlag**: Der Besitzer der Sitze beantwortet in einem Zug „welches Rig gehört diesem Absender, und darf es noch handeln". Jeder Request beginnt damit. Der Client fragt dieselbe Tafel, um Werkzeuge auszublenden.
- **Einordnung**: mittel.

### S6 — Der Katalog gehört nicht dem Spawner
- **Stelle**: `Monsters/MonsterSpawner.cs:46`, `:106-120`; Leser `SendStockBoard.cs:29`, `HUD/SendBuildingPanelUI.cs:38`, `:125-129`, `Monster.cs:136`.
- **Was ist das Problem**: Die Typ-Liste ist ein Inspector-Feld des Spawners. Brett, HUD und Monster müssen deshalb den Spawner kennen.
- **Was es beim Programmieren kostet**: Zwei der Zwei-Wege-Paare aus P10 entstehen nur daraus.
- **Vorschlag**: Ein eigenes Katalog-Asset besitzt die Reihenfolge der Typen. Spawner, Brett, HUD und Monster kennen den Katalog, nicht einander. Für Türme dieselbe Form (P12).
- **Einordnung**: mittel.

### S7 — Die Sitzung braucht einen Besitzer, der Szenen überlebt
- **Stelle**: `GameFlow/MainMenuController.cs:92`; `GameFlow/MatchExit.cs:86`; `Networking/RelaySessionService.cs:156`, `:175-208`.
- **Was ist das Problem**: Der Dienst lebt als Feld des Menüs. Nach dem Szenenwechsel hat ihn niemand mehr in der Hand. `MatchExit` fährt das Netz deshalb selbst herunter.
- **Was es beim Programmieren kostet**: Ein späterer Steam-Transport müsste an zwei Stellen eingebaut werden, obwohl `MainMenuController.cs:88-89` genau eine Zeile verspricht.
- **Vorschlag**: Der Dienst lebt dort, wo `NetworkManager` lebt. Menü und `MatchExit` rufen beide `Leave`. Auch „Host weg" (F5) gehört diesem Besitzer.
- **Einordnung**: hoch.

### S8 — Eine Bühne, eine Sperre, eine Panel-Basis
- **Stelle**: wie P8.
- **Was ist das Problem**: zwei Mechanismen, drei Bauarten.
- **Was es beim Programmieren kostet**: wie P8.
- **Vorschlag**: `ActiveUiMode` besitzt auch die Antwort „sperrt der aktuelle Modus die Eingabe". Eingabe-Klassen fragen die Bühne, kein Panel. Die Bühne räumt selbst ab, statt auf `Release` zu warten. Eine Basis für alle Panels.
- **Einordnung**: mittel.

### S9 — Der Snapshot bekommt seine Quellen gereicht
- **Stelle**: `GameFlow/MatchExit.cs:121-140`; `GameState/MatchSnapshot.cs:80-100`; `GameFlow/EndSceneController.cs:60`.
- **Was ist das Problem**: `MatchExit` sucht sechs Quellen und reicht sieben Parameter. Namen der Spieler fehlen (`"Player " + RigId`), obwohl `LobbyPlayer` sie hält.
- **Was es beim Programmieren kostet**: Jede neue Spalte in der Endszene ändert Suche, Signatur, Struktur und Text.
- **Vorschlag**: Jedes Brett liefert seine Zeile selbst an den Snapshot. `MatchExit` kennt die Bretter als Felder.
- **Einordnung**: niedrig.

### S10 — Ein Takt-Besitzer
- **Stelle**: wie P11.
- **Was ist das Problem**: Zeit lebt in drei Klassen.
- **Was es beim Programmieren kostet**: wie P11.
- **Vorschlag**: `GameClock` besitzt alle Takte und meldet sie. Bretter reagieren. Die Uhr hält an, wenn `MatchState` Finished ist.
- **Einordnung**: mittel.

### S11 — Ordner nach Zuständigkeit
- **Stelle**: `Scripts/Networking/MatchSetup.cs`, `Scripts/Building/BuildModeController.cs`, `Scripts/Building/BuildOrderQueue.cs`, `Scripts/Sending/SendBuildingSelector.cs`, `Scripts/GameFlow/SceneLoader.cs:28` (Enum `SceneId`), `Scripts/Interfaces/UiMode/` + `Scripts/UiMode/`, `Scripts/UI/` + `Scripts/HUD/`, `Scripts/Tools/Tool_MapLayout.cs`.
- **Was ist das Problem**: Der Ordner sagt etwas anderes als die Aufgabe.

| Datei | liegt in | arbeitet als |
|---|---|---|
| `MatchSetup` | Networking | Brett (GameState) |
| `BuildModeController`, `BuildOrderQueue`, `SendBuildingSelector` | Building, Sending | Spieler-Eingabe |
| `SceneId` | in `SceneLoader.cs` | Enum (Ordner Enums hat 7 andere) |
| `IUiMode` / `ActiveUiMode` | zwei Ordner | eine Sache |
| `UI` | — | nur Menü und Lobby |
| `Tool_MapLayout` | Scripts/Tools | Editor-Hilfe, die vier anderen `Tool_` liegen in `Editor/` |

- **Was es beim Programmieren kostet**: Suchen nach Ordner führt in die Irre.
- **Vorschlag**: Ordner = Besitzer-Gruppe aus Abschnitt 2.2.
- **Einordnung**: niedrig.

---

## 5. Benennungen

### N1 — `MatchSetup` heißt Aufbau, ist aber die Sitz-Tafel des ganzen Matches
- **Stelle**: `Networking/MatchSetup.cs:42`; „board" in `BuildGridNetMessenger.cs:53`, `HUD/ResourceHudUI.cs:32`, `HUD/DefeatPanelUI.cs:30`, `GameState/MatchReferee.cs:50`.
- **Was ist das Problem**: Die Klasse lebt das ganze Match und schreibt Sitz-Zustände. Fast alle Kommentare nennen sie „board". Die Namensfamilie „Board" ist laut `BuildGrid.cs:30-31` für genau solche Klassen reserviert.
- **Was es beim Programmieren kostet**: Wer „Setup" liest, erwartet einen Einmal-Schritt.
- **Vorschlag**: ein Name aus der Board-Familie (zum Beispiel `SeatBoard`).
- **Einordnung**: mittel.

### N2 — `_pathGridNet` in `GameClock`
- **Stelle**: `GameState/GameClock.cs:43`, `:101`; Tooltip `:42`.
- **Was ist das Problem**: Feld heißt nach `PathGridNet`. Die Klasse heißt seit 21.11. `BuildGridNetMessenger`.
- **Was es beim Programmieren kostet**: Suche nach dem Klassennamen findet das Feld nicht.
- **Vorschlag**: Feldname nach heutiger Klasse.
- **Einordnung**: niedrig.

### N3 — Vier Namen für denselben Briefkasten, `_tileGhost` für drei Zwecke
- **Stelle**: `_net` in `BuildModeController.cs:102` und `HUD/TileInfoPanelUI.cs:31`; `_buildGridNet` in `BuildOrderQueue.cs:60`; `_towerMessenger` in `BuildGridNetMessenger.cs:63`; `_towerNet` in `BuildOrderQueue.cs:61`, `HUD/TowerInfoPanelUI.cs:27`; `_tileGhost` in `BuildModeController.cs:60`, benutzt `:324` (Abriss) und `:445` (Turm-Ersatz).
- **Was ist das Problem**: Dieselbe Klasse heißt als Feld `_net`, `_buildGridNet`, `_pathGridNet`. Die Kachel-Vorschau dient auch als Abriss-Marke und Turm-Ersatz.
- **Was es beim Programmieren kostet**: Lesen verlangt jedes Mal den Blick auf den Typ.
- **Vorschlag**: ein Feldname je Klasse im ganzen Projekt.
- **Einordnung**: niedrig.

### N4 — „Archer" im allgemeinen Turm-Code
- **Stelle**: `Towers/TowerNetMessenger.cs:57`, `:60`, `:63`, `:68`, `:245`; `Building/BuildModeController.cs:72`; Prefab `P_VillageArcher`.
- **Was ist das Problem**: `TowerBase` ist seit 12.12. typ-frei. Briefkasten, Controller und Kommentare sagen weiter „archer".
- **Was es beim Programmieren kostet**: Es wirkt, als gäbe es eine Bogenschützen-Sonderlogik.
- **Vorschlag**: „Tower" im Code, „VillageArcher" nur im Asset.
- **Einordnung**: niedrig.

### N5 — Reste von „game id"
- **Stelle**: `GameState/ResourceBoard.cs:9`, `GameState/LivesBoard.cs:9`, `HUD/ResourceHudUI.cs:11`, `Sending/SendBuildingSelector.cs:11`, `Tools/Tool_MapLayout.cs:71`, `:100`, `:144` (Parameter `gameId`).
- **Was ist das Problem**: Die Umbenennung auf `rigId` (29.12.) hat Köpfe und das Karten-Werkzeug nicht erreicht.
- **Was es beim Programmieren kostet**: Zwei Wörter für eine Zahl.
- **Vorschlag**: überall `rigId`.
- **Einordnung**: niedrig.

### N6 — Reste von „Path…" aus der Zeit vor `BuildGrid`
- **Stelle**: `Building/PathConnectivity.cs:60` (Tooltip „PathGrid cubes"); `BuildModeController.cs:78` (`_pathTileLayers`); Prefabs `P_PathBuildingRig`, `P_PathTile`, `P_PathTileGhost`; Szenen-Objekt `PathTileGhost`.
- **Was ist das Problem**: Die Klassen heißen `BuildGrid`, `TileView`, `BuildGhost`, `Rig`. Prefabs und Felder tragen die alten Namen.
- **Was es beim Programmieren kostet**: Klasse und Prefab lassen sich nicht über den Namen zuordnen.
- **Vorschlag**: Prefab-Name = Klassen-Name der Wurzel.
- **Einordnung**: niedrig.

### N7 — `_spawnPoint` heißt zweimal gleich und meint zwei Dinge
- **Stelle**: `Rig/Rig.cs:44` (Start der Spieler-Figur), `Building/PathConnectivity.cs:48` (Monster-Eingang); Prefab-Kinder `EnemySpawnPoint`, `EnemyDespawnPoint`; Szenen-Objekte `PlayerSpawn_1…4`.
- **Was ist das Problem**: Im selben Rig gibt es zwei Felder `_spawnPoint` mit verschiedenem Sinn.
- **Was es beim Programmieren kostet**: Verwechslung beim Verdrahten.
- **Vorschlag**: Namen wie die Objekte (`_playerSpawnPoint`, `_enemySpawnPoint`).
- **Einordnung**: mittel.

### N8 — Kopf von `SeatState` widerspricht `MatchReferee`
- **Stelle**: `Enums/GameState/SeatState.cs:12-14`; `GameState/MatchReferee.cs:158-177`.
- **Was ist das Problem**: Der Enum-Kopf sagt: Ein getrennter Spieler bleibt Active. Seit 29.12. scheidet er aus.
- **Was es beim Programmieren kostet**: Wer nach dem Kopf baut, baut falsch.
- **Vorschlag**: Kopf an den Code anpassen.
- **Einordnung**: mittel.

### N9 — Kommentar und Methode sagen Gegenteiliges zur Turm-Höhe
- **Stelle**: `Towers/TowerNetMessenger.cs:145-146`; `Building/BuildGrid.cs:125-130`.
- **Was ist das Problem**: Kommentar: „Surface height, not tile height - the tower stands on bare ground". Aufgerufen wird `TranslateToSurfacePos`, das die Kachel-Höhe addiert.
- **Was es beim Programmieren kostet**: Unklar, ob der Turm 0,2 m schweben soll oder nicht.
- **Vorschlag**: klären, was gemeint ist; „Surface" im Methodennamen heißt hier „Oberkante Kachel".
- **Einordnung**: niedrig — ob es sichtbar ist, nicht geprüft.

### N10 — Endungen und Vorsilben ohne Regel
- **Stelle**: `HUD/*UI.cs` (alle mit `UI`), `UI/LobbyPanel.cs`, `UI/HostOptionsPanel.cs` (ohne); `UI/GameSettings.cs` (nur Lautstärke und Maus); `Tool_`-Vorsilbe; Prefab-Objekt `NeueHUD`.
- **Was ist das Problem**: Zwei Panel-Familien, zwei Namensformen. `GameSettings` klingt nach Spielregeln. `NeueHUD` ist seit dem Wegfall von `AlteHUD` die einzige HUD.
- **Was es beim Programmieren kostet**: Namen lassen sich nicht erraten.
- **Vorschlag**: eine Endung für alle Panels; `GameSettings` nach Inhalt benennen; `NeueHUD` ohne „Neue".
- **Einordnung**: niedrig.

### N11 — Feldnamen in den Strategien
- **Stelle**: `Towers/ChainAttackStrategy.cs:35` (`_shootJumpRange`), `:38` (`_chaincount`); `Towers/AreaTargetAttackStrategy.cs:29` (`_aoeRange`, ist halbe Kantenlänge).
- **Was ist das Problem**: `_chaincount` bricht die camelCase-Regel. `_aoeRange` ist kein Radius, sondern Halbmaße einer Box.
- **Was es beim Programmieren kostet**: Falsche Werte im Inspector.
- **Vorschlag**: `_chainCount`, `_jumpRange`, `_aoeHalfExtents`.
- **Einordnung**: niedrig.

### N12 — `Get…()`-Methoden neben Eigenschaften
- **Stelle**: `Rig/Rig.cs:70-109`; `Networking/MatchSetup.cs:205`, `:215-238`; `GameState/GameClock.cs:152-182`; dagegen `Building/BuildGrid.cs:72`, `Towers/TowerBase.cs:62-66`, `Monsters/MonsterDefinition.cs:70-81`.
- **Was ist das Problem**: Reine Lese-Zugriffe sind halb Methode, halb Eigenschaft.
- **Was es beim Programmieren kostet**: Man rät bei jedem Zugriff die Form.
- **Vorschlag**: eine Form für reine Leser.
- **Einordnung**: niedrig.

### N13 — Kommentare, die nicht mehr stimmen
- **Stelle**: `HUD/BuildBarUI.cs:86` („same path as Esc"); `GameFlow/MainMenuController.cs:197` („starter village"), `:259-260` („phase 1, part B"); `UI/LobbyPanel.cs:52` („until step 4"); `GameFlow/LoadingScreenController.cs:72-74` („no way back to the menu yet"); `GameState/GameClock.cs:151` („guards ask here" — kein Tor fragt die Phase); `Monsters/MonsterSpawner.cs:251` („old V1 instant-spawn"); `Building/BuildModeController.cs:53`; `Building/DefaultPathBuilder.cs:27` („marked occupied"); `Editor/Tool_BuildIngameMenu.cs:10-11`.
- **Was ist das Problem**: Zehn Stellen beschreiben einen früheren Stand.
- **Was es beim Programmieren kostet**: Der Kommentar wird zur falschen Auskunft.
- **Vorschlag**: beim nächsten Anfassen der Datei richtigstellen.
- **Einordnung**: niedrig.

### N14 — Klick-Methoden mit zwei Mustern
- **Stelle**: `HUD/SendBuildingPanelUI.cs:200` (`SendGruntOnClick`), `HUD/SendMonsterCardUI.cs:86` (`SendOnClick`); sonst `On…Clicked` (zum Beispiel `HUD/BuildBarUI.cs:64`).
- **Was ist das Problem**: Zwei Methoden folgen nicht dem Hausmuster.
- **Was es beim Programmieren kostet**: Im Inspector-Menü schwer zu finden.
- **Vorschlag**: `On…Clicked` überall.
- **Einordnung**: niedrig.

### N15 — Drei Schreibweisen des Projektnamens, `LoseLives`
- **Stelle**: Köpfe: „Pathmakers TD" (Mehrheit), „Pathmakers-TD" (zum Beispiel `GameFlow/SceneLoader.cs:2`), „PathmakersTD" (`Tools/Tool_MapLayout.cs:2`); `Monsters/MonsterDefinition.cs:74`.
- **Was ist das Problem**: Uneinheitlicher Kopf; `LoseLives` ist ein Verb als Zahl.
- **Was es beim Programmieren kostet**: wenig.
- **Vorschlag**: eine Schreibweise; `LivesCost`.
- **Einordnung**: niedrig.

### N16 — Asset-Namen ohne gemeinsame Regel
- **Stelle**: `SO_Settings/Monster/SO_Monster_01…12`, `SO_Boss_01…04`, `SO_Settings/Tower/SO_Tower_VillageArcher`, aber `SO_Settings/Effects/SlowEffectDefinition`, `SO_Settings/Tower/AreaTargetAttackStrategy` ohne `SO_`; `Prefabs/UI/GameWorld/SendMonsterCard.prefab` ohne `P_`; `Prefabs/Monster/P_Monster_Grunt.prefab` ist die Hülle für alle 16 Typen (`MonsterSpawner.cs:48`).
- **Was ist das Problem**: Vorsilben mal ja, mal nein. Ein Prefab heißt nach einem Typ, dient aber allen.
- **Was es beim Programmieren kostet**: Suche nach Vorsilbe findet nicht alles.
- **Vorschlag**: eine Regel; Hülle nach Aufgabe benennen.
- **Einordnung**: niedrig.

---

## 6. Hierarchie

### H1 — Ressourcen-Leiste und beide Uhren sind im HUD-Prefab abgeschaltet
- **Stelle**: `Prefabs/UI/GameWorld/P_HUD.prefab`, Objekte `ResourceStrip` (Zeile 3993/3998), `WaveClock` (1204/1209), `IncomeClock` (1665/1670), je `m_IsActive: 0`. `Scenes/GameWorld.unity`: Prefab-Instanz „HUD" hat keinen Override auf `m_IsActive`.
- **Was ist das Problem**: `ResourceHudUI` sitzt auf `ResourceStrip`. Ein abgeschaltetes Objekt ruft `Start` nie. Die Leiste und der Knopf „Kachel kaufen" erscheinen so nicht. `GameClockUI` (auf der Wurzel, aktiv) schreibt in Texte, die unsichtbar sind.
- **Was es beim Programmieren kostet**: Wer dem Code folgt, erwartet eine Anzeige, die die Datei nicht zeigt.
- **Vorschlag**: festhalten, ob das ein Zwischenstand des HUD-Umbaus vom 30.12. ist.
- **Einordnung**: hoch — entweder fehlt im Spiel die Anzeige, oder der Stand ist ein offener Umbau.

### H2 — Platzhalter sind aktiv, eine Zone ist leer, die Hülle heißt `NeueHUD`
- **Stelle**: `P_HUD.prefab`: je `Placeholder` und `PlaceholderLabel` unter `Zone_TopLeft`, `Zone_TopCenter`, `Zone_TopRight`, `Zone_Bottom` (alle `m_IsActive: 1`); `Zone_TopLeft` hat nur diese zwei Kinder; Objekt `NeueHUD` (Zeile 2433).
- **Was ist das Problem**: Die grauen Flächen mit Zonen-Namen aus `Editor/Tool_BuildHudSkeleton.cs:186-199` sind noch an.
- **Was es beim Programmieren kostet**: Reste im ausgelieferten HUD.
- **Vorschlag**: Platzhalter entfernen oder abschalten, wenn die Zonen gefüllt sind.
- **Einordnung**: mittel.

### H3 — Panel-Skripte sitzen an drei verschiedenen Orten
- **Stelle**: `P_HUD.prefab`: Wurzel `P_HUD` trägt `TileInfoPanelUI`, `SendBuildingPanelUI`, `GameClockUI`, `TowerInfoPanelUI`. `DefeatPanelUI` sitzt auf `Overlays/DefeatPanel`, `IngameMenuPanelUI` auf `Overlays/IngameMenuPanel`, `ResourceHudUI` auf `ResourceStrip`, `BuildBarUI` auf `BuildBar`.
- **Was ist das Problem**: Vier Skripte hängen an der Canvas-Wurzel, weit weg von ihrem Panel. Vier andere hängen an ihrem Teil.
- **Was es beim Programmieren kostet**: Im Inspector der Wurzel stehen vier fremde Skripte; beim Panel selbst steht keins.
- **Vorschlag**: ein Träger-Objekt je Panel (wie `DefeatPanel`), das immer an ist.
- **Einordnung**: mittel.

### H4 — `Rig` ist nur in der Szene am Prefab; Startpunkt und Sende-Gebäude liegen außerhalb
- **Stelle**: `Prefabs/Building/P_PathBuildingRig.prefab` (Wurzel: `BuildGrid`, `TileView`, `PathConnectivity`, `DefaultPathBuilder`, `RoutePlanner` — kein `Rig`); `Scenes/GameWorld.unity`: vier `m_AddedComponents` (Rig) an `PathBuildingRig_1…4`; `_spawnPoint` zeigt auf `PlayerSpawner/PlayerSpawn_1…4`; `SendBuilding_1…4` liegen unter `--- World ---` mit eigenem `_rigId`.
- **Was ist das Problem**: Vier der fünf Rig-Felder zeigen auf Komponenten derselben Prefab-Wurzel, stehen aber als Szenen-Zusatz viermal einzeln. Die rigId steht an zwei Stellen: Reihenfolge in `MatchSetup._rigs` und Zahl in `SendBuilding._rigId`.
- **Was es beim Programmieren kostet**: Eine fünfte Szene oder ein neues Rig verlangt Handarbeit an vier Stellen. Passen Reihenfolge und `_rigId` nicht, öffnet der falsche Spieler das Panel.
- **Vorschlag**: siehe S4.
- **Einordnung**: hoch.

### H5 — Verwaister Override in allen vier Rig-Instanzen
- **Stelle**: `Scenes/GameWorld.unity`, Prefab-Instanzen `PathBuildingRig_1…4`: Override `_tileInfoPanelUI` auf Ziel `8758409491181512607`. Diese ID kommt in `P_PathBuildingRig.prefab` nicht mehr vor.
- **Was ist das Problem**: Rest einer Komponente, die es im Prefab nicht mehr gibt.
- **Was es beim Programmieren kostet**: Erscheint im Inspector als „unused override"; verwirrt beim Aufräumen.
- **Vorschlag**: ungenutzte Overrides entfernen.
- **Einordnung**: niedrig.

### H6 — `PathTileGhost` trägt `BuildGhost` zweimal und ist keine Prefab-Instanz
- **Stelle**: `Scenes/GameWorld.unity`, Objekt `BuildMode/PathTileGhost`: Komponenten `6360350485740461088` und `8153419493627597196`, beide `BuildGhost`. `BuildModeController._tileGhost` zeigt auf die erste. Gleich in `Scenes/Testarea.unity`. Daneben existiert `Prefabs/Building/P_PathTileGhost.prefab` (das nutzt `BuildOrderQueue._queueGhostPrefab`).
- **Was ist das Problem**: Eine doppelte Komponente ohne Nutzer. Dieselbe Vorschau gibt es als Szenen-Objekt und als Prefab.
- **Was es beim Programmieren kostet**: Zwei Stellen, an denen Materialien zu pflegen sind.
- **Vorschlag**: eine Komponente; Szenen-Objekt als Instanz des Prefabs.
- **Einordnung**: niedrig.

### H7 — Leeres Objekt `MonsterSpawner`, Trenner ohne Regel
- **Stelle**: `Scenes/GameWorld.unity`: Wurzel-Objekt `MonsterSpawner` ohne Komponente (die Komponente sitzt auf `GameNetwork`); `--- UI ---` und `--- World ---` haben Kinder, `--- SYSTEM ---` hat keine, die System-Objekte liegen daneben auf Wurzel-Ebene.
- **Was ist das Problem**: Ein Rest und eine halbe Ordnung.
- **Was es beim Programmieren kostet**: Der Name führt zur falschen Stelle.
- **Vorschlag**: Rest entfernen; Trenner entweder alle als Eltern oder alle als Marke.
- **Einordnung**: niedrig.

### H8 — Alte und umgangene Knopf-Verdrahtung im HUD
- **Stelle**: `P_HUD.prefab:2858` — ein Knopf ruft `SendBuildingPanelUI.ShowPanel` direkt (in `HUD/InfoPanelUI.cs:43` als `protected` und „Family-only" beschrieben; die Tür wäre `OpenForBuilding`, `SendBuildingPanelUI.cs:191`). `Button_Send` (abgeschaltet) ruft `SendGruntOnClick` (`:200`). `_defaultPicture` ist leer.
- **Was ist das Problem**: Die Regel aus dem Kommentar wird im Inspector umgangen. Ein alter Knopf samt Methode ist übrig. Ohne Standard-Bild zeigt `ShowDefaultInfo` (`:112`) eine leere Bildfläche.
- **Was es beim Programmieren kostet**: Bekommt `OpenForBuilding` später Kontext, läuft der HUD-Knopf daran vorbei.
- **Vorschlag**: Knopf auf `OpenForBuilding`; Rest entfernen; Bild setzen.
- **Einordnung**: mittel.

### H9 — `Testarea` ist auf altem Stand
- **Stelle**: `Scenes/Testarea.unity` (zuletzt 04.11.): `GameNetwork` trägt nur `BuildGridNetMessenger` und `MatchSetup`; HUD-Instanz mit 47 Overrides; `SceneId.Testarea` in `GameFlow/SceneLoader.cs:31` und in `SO_Settings/SceneLoader/SO_SceneLoader.asset`.
- **Was ist das Problem**: Es fehlen `ResourceBoard`, `StatsBoard`, `TowerNetMessenger`, `GameClock` und andere, die der heutige Code als Felder erwartet.
- **Was es beim Programmieren kostet**: Die Szene läuft vermutlich nicht mehr fehlerfrei, steht aber noch in der Szenen-Liste.
- **Vorschlag**: entscheiden: nachziehen oder archivieren.
- **Einordnung**: niedrig.

### H10 — `GameNetwork` trägt zwölf Komponenten, darunter eine Nicht-Netz-Klasse
- **Stelle**: `Scenes/GameWorld.unity`, Objekt `GameNetwork`: `BuildGridNetMessenger`, NetworkObject, `MatchSetup`, `MonsterSpawner`, `LivesBoard`, `GameClock`, `ResourceBoard`, `TowerNetMessenger`, `MatchReferee`, `MatchExit`, `StatsBoard`, `SendStockBoard`. `PlayerSpawner` sitzt auf eigenem Objekt.
- **Was ist das Problem**: `MatchExit` ist `MonoBehaviour` und läuft auf jeder Maschine, sitzt aber zwischen elf Host-Klassen. Die Reihenfolge der Komponenten bestimmt die Reihenfolge von `OnNetworkSpawn`; `MonsterSpawner` und die Bretter hängen still daran.
- **Was es beim Programmieren kostet**: Ein langer Inspector; die Spawn-Reihenfolge ist unsichtbar.
- **Vorschlag**: Kinder-Objekte nach Gruppe (Bretter, Regel, Briefkästen) unter einem NetworkObject.
- **Einordnung**: niedrig.

### H11 — Editor-Ordner: vier Einmal-Werkzeuge, drei Kopien derselben Helfer
- **Stelle**: `Editor/Tool_BuildDefeatPanel.cs`, `Tool_BuildHudSkeleton.cs`, `Tool_BuildIngameMenu.cs`, `Tool_BuildRigs.cs` (alle „One-Shot"); Helfer `CreateUiObject`, `CreateLabel`, `CreateButton`, `BuiltinSprite`, `Stretch` in drei Dateien (`Tool_BuildDefeatPanel.cs:118-188`, `Tool_BuildIngameMenu.cs:131-197`, `Tool_BuildHudSkeleton.cs:238-259`).
- **Was ist das Problem**: Die Köpfe sagen selbst „safe to delete". Zwei passen nicht mehr zum Code (F2).
- **Was es beim Programmieren kostet**: Fünf Menü-Einträge „Pathmakers/…", von denen einer nützt.
- **Vorschlag**: erledigte Werkzeuge archivieren.
- **Einordnung**: niedrig.

### H12 — Zwei Wege zum `NetworkManager`, Test-Werte in der Szene
- **Stelle**: `Scenes/MainMenu.unity` (Prefab-Instanz `NetworkManager`); `Scenes/GameWorld.unity`, `SceneBootstrap._networkManagerPrefab`; `GameNetwork`: `_startLives: 3`, `_startGold: 1000`, `_refillSeconds: 3` (Code-Vorgaben: 20, 100, 5).
- **Was ist das Problem**: Nach einem Match liegt der alte `NetworkManager` in DontDestroyOnLoad, die Menü-Szene bringt einen zweiten mit. Die Szene trägt Probe-Zahlen.
- **Was es beim Programmieren kostet**: Welche Zahlen „echt" sind, steht nirgends.
- **Vorschlag**: Verhalten beim zweiten `NetworkManager` einmal prüfen; Probe-Werte kennzeichnen.
- **Einordnung**: niedrig — NGO-Verhalten nicht geprüft.

### H13 — Ebenen im HUD gemischt
- **Stelle**: `P_HUD.prefab`: Wurzel und Panels auf Layer 5 (UI), `NeueHUD`, Zonen, `Overlays`, `Panels`, `PanelBlocker`, `IngameMenuPanel` auf Layer 0.
- **Was ist das Problem**: Die vom Werkzeug gebauten Objekte erben die Ebene 0 von `NeueHUD`.
- **Was es beim Programmieren kostet**: Kamera-Masken nach Layer treffen das HUD nur halb.
- **Vorschlag**: alles auf UI.
- **Einordnung**: niedrig.

---

## 7. Echte Fehler

### Sicher (aus dem Code ablesbar)

### F1 — `TowerBase` bindet einen Editor-Namensraum ein
- **Stelle**: `Scripts/Towers/TowerBase.cs:26` — `using UnityEditor.Experimental.GraphView;`
- **Was ist das Problem**: `UnityEditor` gibt es im gebauten Spiel nicht. Die Datei liegt nicht in einem `Editor`-Ordner, es gibt keine `.asmdef` und keinen `#if UNITY_EDITOR` um die Zeile. Nichts in der Datei nutzt den Namensraum.
- **Was es beim Programmieren kostet**: Im Editor läuft alles. Der Build bricht mit einem Compiler-Fehler ab.
- **Vorschlag**: Zeile entfällt. **Bestätigen**: einen Build starten.
- **Einordnung**: hoch — sperrt jede Auslieferung.

### F2 — `Tool_BuildIngameMenu` würde abstürzen
- **Stelle**: `Editor/Tool_BuildIngameMenu.cs:88`, Schutz `:42`.
- **Was ist das Problem**: `FindProperty("_sceneLoader")` liefert null, weil `IngameMenuPanelUI` dieses Feld nicht mehr hat → NullReferenceException. Der Schutz „schon gebaut" sucht `IngameMenuPanel` direkt unter der Wurzel; das Panel liegt jetzt unter `NeueHUD/Overlays`. Der Schutz greift also nicht mehr.
- **Was es beim Programmieren kostet**: Ein Klick im Menü wirft einen Fehler. Gespeichert wird nichts (Ausnahme vor `:94`).
- **Vorschlag**: archivieren. **Bestätigen**: Code-Lesen genügt.
- **Einordnung**: niedrig.

### F3 — Jeder Rückweg ins Menü hinterlässt einen weiteren `LoadingCanvas`
- **Stelle**: `GameFlow/LoadingScreenController.cs:75`, Kommentar `:71-74`; `GameFlow/EndSceneController.cs:44`; `Scenes/MainMenu.unity`, Wurzel-Objekt `LoadingCanvas`.
- **Was ist das Problem**: `DontDestroyOnLoad` hält das Objekt. Die Menü-Szene bringt beim nächsten Laden ein neues mit. Der Kommentar sagt das voraus („no way back to the menu yet"); den Weg gibt es seit 05.12.
- **Was es beim Programmieren kostet**: Pro Runde ein Canvas mehr. Das alte hört nicht mehr zu, bleibt aber im Speicher.
- **Vorschlag**: ein Besitzer für überlebende Objekte. **Bestätigen**: Match spielen, zurück ins Menü, im Editor unter „DontDestroyOnLoad" zählen.
- **Einordnung**: mittel.

### F4 — Ein übersprungener Snapshot zeigt das vorige Match
- **Stelle**: `GameFlow/MatchExit.cs:128-134`; `GameState/MatchSnapshot.cs:84`.
- **Was ist das Problem**: Fehlt ein Brett, kehrt `CaptureSnapshot` zurück, ohne `Results` zu leeren. Der Kommentar (`MatchExit.cs:118-119`) verspricht die leere Notiz. `Results` ist statisch und hält das letzte Match.
- **Was es beim Programmieren kostet**: Falsche Endtafel nach Host-Verlust (F5) oder in einer Probe-Szene.
- **Vorschlag**: Snapshot vor der Prüfung leeren. **Bestätigen**: Match spielen, dann aus einer Szene ohne Bretter in die EndScene.
- **Einordnung**: niedrig.

### F5 — Verlässt der Host ein laufendes Match, reagiert auf dem Gast nichts
- **Stelle**: `GameState/MatchReferee.cs:113-116` (Abmelde-Listener nur auf dem Host); `Networking/RelaySessionService.cs:217-240` (meldet `SessionEnded`); `GameFlow/MainMenuController.cs:108-112` (meldet sich in `OnDestroy` ab); kein weiterer Leser von `OnClientDisconnectCallback` in `Scripts/`.
- **Was ist das Problem**: Der Host kann über „Quit" gehen (`HUD/IngameMenuPanelUI.cs:77-88` → `MatchExit.cs:81-88`). Dabei wird `_matchState` nicht Finished. Auf dem Gast lädt niemand eine Szene. Er bleibt in GameWorld und muss selbst Escape → Quit drücken; dann greift F4.
- **Was es beim Programmieren kostet**: Ein Koop-Match endet für drei Spieler ohne Ende-Bild.
- **Vorschlag**: siehe S7. **Bestätigen**: zwei Instanzen, Host drückt Quit, Gast beobachten.
- **Einordnung**: hoch.

### F6 — Solo-Fehler schreibt in ein verstecktes Feld
- **Stelle**: `GameFlow/MainMenuController.cs:144`, `:330-333`.
- **Was ist das Problem**: `StartSolo` meldet Fehler an `HandleHostFailed`. Der schreibt in `_lobbyCodeLabel`. Im Solo-Weg ist das Lobby-Panel aus.
- **Was es beim Programmieren kostet**: Der Spieler sieht keinen Grund.
- **Vorschlag**: eigener Fehler-Ort für Solo. **Bestätigen**: Code-Lesen genügt.
- **Einordnung**: niedrig.

### F7 — `TileView` legt Material-Kopien an und räumt sie nicht ab
- **Stelle**: `Building/TileView.cs:72`, `:91`, `:104`.
- **Was ist das Problem**: `.material` erzeugt je Kachel eine Kopie. `RemoveTile` zerstört nur das Objekt. `ClickMarker.cs:63-68` und `Monster.cs:144-151` räumen genau diesen Fall ausdrücklich ab.
- **Was es beim Programmieren kostet**: Kleine Speicher-Reste je getönter und entfernter Kachel.
- **Vorschlag**: wie bei `TowerBase` einen `MaterialPropertyBlock` nutzen. **Bestätigen**: Profiler, Material-Zahl nach vielen Rollbacks.
- **Einordnung**: niedrig.

### Wahrscheinlich (braucht einen Test)

### F8 — Der Host verlässt die Sitzung beim Dienst nie
- **Stelle**: `GameFlow/MatchExit.cs:86`; `Networking/RelaySessionService.cs:186-192`; `GameFlow/MainMenuController.cs:92`.
- **Was ist das Problem**: `_session.LeaveAsync()` steht nur in `Leave` und `HandleDisconnected`. `MatchExit` ruft keines von beiden. Nach der EndScene legt das Menü einen neuen `RelaySessionService` mit `_session == null` an. Für Gäste läuft `HandleDisconnected` vermutlich noch, weil der Listener am überlebenden `NetworkManager` hängt.
- **Was es beim Programmieren kostet**: Das zweite „Create World" in derselben Spiel-Sitzung kann scheitern oder eine verwaiste Sitzung zurücklassen.
- **Vorschlag**: siehe S7. **Bestätigen**: als Host zwei Matches hintereinander ohne Neustart.
- **Einordnung**: hoch.

### F9 — Kasse und Vorrat eines ausgeschiedenen Sitzes laufen weiter
- **Stelle**: Zusage: `Towers/TowerNetMessenger.cs:198-199`, `Building/BuildGridNetMessenger.cs:227-228` („frozen for the end scene"). Dagegen: `GameState/ResourceBoard.cs:138-143` (Tropf), `:210-217` (Einkommen plus `AddGoldEarned`), `:303-317` (Kachel-Kauf ohne Türsteher), `GameState/SendStockBoard.cs:85-91`.
- **Was ist das Problem**: Nach dem Ausscheiden wachsen Gold, Diamanten und „Earned" weiter. Der Spieler kann weiter Kacheln kaufen.
- **Was es beim Programmieren kostet**: Die Endtafel zeigt für früh Ausgeschiedene höhere Werte als beim Ausscheiden.
- **Vorschlag**: siehe S5 und S10. **Bestätigen**: Sitz ausscheiden lassen, Gold im Log oder in der Endszene vergleichen.
- **Einordnung**: mittel.

### F10 — `LobbyPlayer`-Objekte leben im Match weiter
- **Stelle**: `Networking/LobbyPlayerSpawner.cs:52-54`; `Networking/LobbyPlayer.cs:103-123`; `Prefabs/Networking/P_LobbyPlayer.prefab`.
- **Was ist das Problem**: `SpawnWithOwnership` ohne zweiten Parameter. Solche Objekte nimmt NGO beim Szenenwechsel mit. Dann läuft je Spieler im Match weiter ein Ping-Takt pro Sekunde, und `OnNetworkDespawn` sucht am Ende nach `LobbyPanel`.
- **Was es beim Programmieren kostet**: Unsichtbare Objekte im Match. Zugleich fehlen der Endszene die Namen, die genau dort liegen.
- **Vorschlag**: entscheiden, ob `LobbyPlayer` der Namens-Träger fürs Match wird oder beim Start endet. **Bestätigen**: im Match die Hierarchie ansehen.
- **Einordnung**: mittel.

### F11 — HUD löst die eigene rigId in `Start` auf
- **Stelle**: wie P6; `HUD/ResourceHudUI.cs:55`, `:76`; `HUD/DefeatPanelUI.cs:59`, `:115`; `HUD/SendBuildingPanelUI.cs:122`, `:171`.
- **Was ist das Problem**: Ist die Sitz-Liste auf einem Gast bei `Start` noch nicht da, bleibt `_ownRigId` 0. Dann erscheint kein Defeat-Panel, und die Karten bleiben auf dem Startwert.
- **Was es beim Programmieren kostet**: Fehler nur auf Gästen, nur manchmal.
- **Vorschlag**: wie P6. **Bestätigen**: auf einem Gast `_ownRigId` nach `Start` loggen.
- **Einordnung**: mittel — kann auch immer gut gehen.

### F12 — Lautstärke wird in `Awake` gesetzt; Maus-Regler ohne Abnehmer
- **Stelle**: `UI/GameSettings.cs:98-100`, `:107-108`, `:143-151`.
- **Was ist das Problem**: Die Schieber lösen in `Awake` `AudioMixer.SetFloat` aus. Unity übernimmt Mixer-Werte aus `Awake` oft nicht. Ist der gespeicherte Wert gleich dem Schieber-Wert, feuert gar kein Ereignis. Die Maus-Empfindlichkeit liest in diesem Projekt keine Klasse (einzige Treffer für `SENSITIVITY_KEY` in dieser Datei).
- **Was es beim Programmieren kostet**: Gespeicherte Lautstärke greift vielleicht erst nach dem Öffnen der Optionen.
- **Vorschlag**: Anwenden in `Start`; Maus-Regler als Rest aus dem Vorprojekt klären. **Bestätigen**: Lautstärke senken, Spiel neu starten, hören.
- **Einordnung**: niedrig.

### F13 — Nachzügler bekommen keinen Sitz und werden nicht abgewiesen
- **Stelle**: `Prefabs/Networking/P_NetworkManager.prefab:58` (`ConnectionApproval: 0`); `Networking/MatchSetup.cs:80-87` (Lotterie nur beim Spawn); `Networking/PlayerSpawner.cs:58` (nur beim Szenenstart).
- **Was ist das Problem**: Tritt jemand mit dem Code bei, während das Match läuft, hat er rigId 0, keine Figur, keine Brett-Zeile.
- **Was es beim Programmieren kostet**: Ein Zuschauer ohne Zustand; jedes `GetRigId` liefert 0.
- **Vorschlag**: gehört zum Sitzungs-Besitzer (S7). **Bestätigen**: mit drittem Client nach Match-Start beitreten. Ob der Dienst den Beitritt dann noch zulässt, ist nicht geprüft.
- **Einordnung**: niedrig.

### F14 — `TowerNetMessenger.Instance` wird ungeprüft benutzt
- **Stelle**: `Building/BuildModeController.cs:353`, `:358`; Auflösung `:597-623` prüft nur `MatchSetup` und `BuildGridNetMessenger`.
- **Was ist das Problem**: Der Abriss-Zweig greift auf einen Zeiger zu, den die Auflösung nicht mitprüft. `BuildOrderQueue.cs:255-257` prüft ihn.
- **Was es beim Programmieren kostet**: Heute wohl ohne Folge, weil alle drei am selben Objekt spawnen. Trennt man die Objekte (H10), wird daraus eine NullReference.
- **Vorschlag**: gleiche Prüfung wie in der Schlange. **Bestätigen**: Code-Lesen.
- **Einordnung**: niedrig.

---

## 8. Abgleich mit der Karte

Die Karte wurde erst nach Abschnitt 2 geöffnet. Geprüft: Kennzahlen, Datenblock (85 Einträge), Tafeln 1 bis 7, Befunde B1 bis B8.

**Was stimmt (nachgezählt):**

| Angabe der Karte | Ergebnis |
|---|---|
| 85 Skripte, 11.688 Zeilen | stimmt (je Datei verglichen, keine Abweichung) |
| 15 NetworkBehaviour, 15 RPC, 4 `Instance` | stimmt |
| 77 nach unten, 21 nach oben, 8 seitwärts | aus dem Datenblock nachgerechnet, stimmt |
| 9 Zwei-Wege-Paare | stimmt |
| RPC-Namen, NetworkVariable, Events je Skript | keine Abweichung gefunden |
| Zeilen in B2, B5, B6, B8 | alle stimmen |

**Abweichungen:**

| ID | Karte sagt | Code sagt | Stelle |
|---|---|---|---|
| K1 | B2 und Tafel 7: `InitializeMonster` bekommt „vier Bretter" | drei Bretter (`LivesBoard`, `ResourceBoard`, `StatsBoard`) plus `GameClock` (in der Karte selbst Schicht „host") plus `Rig` | `Monsters/Monster.cs:107`, `Monsters/MonsterSpawner.cs:262` |
| K2 | `MatchExit` und `MatchSnapshot` in Schicht „host" | beide laufen auf jeder Maschine; Gäste verlassen sogar zuerst | `GameFlow/MatchExit.cs:81-88`, `:106-109`; `GameState/MatchSnapshot.cs:80`; Leser `GameFlow/EndSceneController.cs:54` |
| K3 | Tafel 6, letzter Schritt: `ResourceHudUI` zeigt die eigene Zeile | im Prefab ist `ResourceStrip` abgeschaltet, `Start` läuft nicht | `Prefabs/UI/GameWorld/P_HUD.prefab:3993-3998` (H1) |
| K4 | Tafel 6, Prüfkette: Rig, Sitz, Grid, Zelle, Kasse | dazwischen fehlt `RememberFirstGoodPath` | `Building/BuildGridNetMessenger.cs:112` |
| K5 | B6: Lücke in `SendBuildingSelector` „kann ein echter Fehler sein" | anders gewichten: die Klasse bricht bei Zeiger über UI ab, und das Menü legt einen vollflächigen Blocker. Der Punkt „zwei Mechanismen" bleibt | `Sending/SendBuildingSelector.cs:62`; `Editor/Tool_BuildIngameMenu.cs:64-66` |
| K6 | B8: „Ein erneuter Lauf würde abbrechen" | `Tool_BuildRigs` bricht sauber mit Meldung ab (`:44-48`). `Tool_BuildIngameMenu` wirft eine Ausnahme, und sein Schutz `:42` greift nicht mehr | `Editor/Tool_BuildIngameMenu.cs:42`, `:88` |
| K7 | Kennzahl „4 Klassen mit static Instance" | richtig, aber es gibt vier weitere Träger statischen Zustands | `HUD/IngameMenuPanelUI.cs:40`, `UiMode/ActiveUiMode.cs:21`, `GameState/MatchSnapshot.cs:57-67`, `Diagnostic/GameLog.cs:41` |
| K8 | Spalte „Events" nennt nur Projekt-Events | es fehlen die NGO-Rückrufe, zwei davon tragen Architektur | `GameState/MatchReferee.cs:111`, `:116`; `Networking/RelaySessionService.cs:156`; `Networking/LobbyPlayerSpawner.cs:32`; `GameFlow/LoadingScreenController.cs:171` |
| K9 | `MainMenuController` kennt `SceneLoader` | kennt nur das Enum `SceneId`; kein Feld, kein Aufruf | `GameFlow/MainMenuController.cs:215`, `:233`, `:281`; Enum in `GameFlow/SceneLoader.cs:28` |
| K10 | `SendBuilding` in Schicht „rig", `Tool_MapLayout` in „rig", `SceneBootstrap` in „menu" | `SendBuilding` liegt außerhalb des Rig-Objekts; `Tool_MapLayout` ist Editor-Hilfe; `SceneBootstrap` sitzt in den Spiel-Szenen | `Sending/SendBuilding.cs:26`; Szene GameWorld; `Tools/Tool_MapLayout.cs:83` |
| K11 | B5: „Drei Uhren" | vier Takte in drei Klassen; `GameClock` führt zwei | `GameState/GameClock.cs:68`, `:73` |
| K12 | B3: drei Zugangswege | stimmt; `MatchExit` mischt zusätzlich `Instance` und Suche in einer Methode | `GameFlow/MatchExit.cs:123-132` |
| K13 | — | fehlt ganz: F1, F3, F5, F8, P4, P5, P6, P7, H1 bis H8 | siehe dort |
| K14 | Tafel 3, Platz 10: `ActiveUiMode` 6 | `TowerBase` hat ebenfalls 6 (Gleichstand) | Datenblock |
| K15 | B1, B4, B7 | bestätigt, gleiche Gewichtung | — |

Zum Datenblock: Die Karte führt auch Abhängigkeiten, bei denen der Typ-Name nicht im Text steht (zum Beispiel `tower.Definition.Damage`). Das ist richtig und strenger als eine reine Namens-Suche. Fehlende Abhängigkeiten fand der Abgleich nicht.

---

## 9. Nicht geprüft

- **Nichts kompiliert, nichts gespielt.** F1 ist aus der Quelle gelesen, nicht aus einem Build-Fehler.
- **Verhalten von NGO und dem Dienste-Paket.** Nicht belegt: ob gespawnte Objekte den Szenenwechsel überleben (F10), ob ein zweiter `NetworkManager` sich selbst entfernt (H12), ob `OnClientDisconnectCallback` beim eigenen Shutdown eines Gasts feuert (F8), in welcher Reihenfolge Brett-Änderungen und `_matchState` beim Gast eintreffen, ob Szenen-Objekte vor `Start` gespawnt sind (P6, F11).
- **Vier Menü-Prefabs** (`P_BackgroundPanel`, `P_InputRow`, `P_OptionsPanel`, `P_StandardButton`) und `P_LobbyPlayerRow` wurden nicht geöffnet.
- **MainMenu.unity** nur bis Tiefe 2 und die Knopf-Methoden. Feld-Verdrahtung von `MainMenuController`, `GameSettings`, `LobbyPanel` nicht einzeln gelesen. `MainMenuController.StartGame` hat in der Szene keinen Aufrufer; ob ein Menü-Prefab ihn ruft, ist nicht geprüft.
- **Testarea.unity** nur Wurzel-Ebene.
- **Layer-Belegung, Tags, Physik-Matrix, Build-Settings, Script Execution Order, Input-Actions-Datei** nicht gelesen. Die Bit-Masken (Boden 8, Kachel 128, Sende-Gebäude 256, Monster 512, Turm 1024) wurden nur gegen die Layer-Nummern der Objekte gehalten (3, 7, 8, 9, 10 — passt).
- **SO-Assets** (Monster, Turm, Effekte) nicht auf Werte geprüft.
- **Positionen in der Szene.** Ob `SendBuilding_n` räumlich am Rig n steht, ist nicht geprüft; nur die Nummern passen.
- **`Library/`, `Temp/`, `Logs/`, `obj/`, `UserSettings/`** und die KI-Kopie des Repos wurden nicht angesehen.
- **Die übrigen Dateien im Karten-Arbeitsordner** wurden nicht gelesen.
- **Projekt-Beschlüsse** (DECISIONS, ROADMAP) kannte der Prüfer nicht. Manches hier kann dort als bewusste Entscheidung stehen.
