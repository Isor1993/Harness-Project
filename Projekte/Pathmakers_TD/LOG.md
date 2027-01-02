# LOG.md — Chronik Pathmakers TD

Ownership: Nur was wann passiert ist — datierte Ereignisse, älteste
oben. Begründungen gehören in die DECISIONS der Schicht, Pläne in die
ROADMAP.
Format: `- JJJJ-MM-TT — Ereignis.` Ein bis drei Zeilen je Eintrag.

- 2026-10-20 — P1-Brainstorm-Runde: Prototyp-Vorgehen entschieden und
  der Prototyp in die Bausteine P-B1 bis P-B8 geschnitten (DECISIONS,
  Einträge vom 2026-10-20; Bausteine in der ROADMAP). Abends Repo
  `Pathmakers-TD` mit Unity-Projekt `PathmakersTD` (6.3, URP)
  angelegt; .gitignore-Anker-Falle vor dem ersten Projekt-Commit
  behoben (Commit „Update V 0.0001").
- 2026-10-21 — P-B1-Übernahme: Netz-Pakete, eigenes UGS-Cloud-Projekt,
  Menü- und Netz-Grundlage per Export/Import aus Its-DOT geholt und
  nachbereinigt (Testkram, Alt-Szenen, tote Verweise; Commit „Update
  V 0.0002"); Menü-Kette im Play-Test lauffähig. Steuerungsmodell
  korrigiert: Befehlsklick statt Direktsteuerung (DECISIONS →
  „2026-10-21 — Steuerung: Befehlsklick statt Direktsteuerung").
- 2026-10-21/22 — P-B1 fertiggebaut: Figur-Paket (PlayerSpawner,
  PlayerMotor, ClickCommandInput samt Klick-Ring, StrategyCamera mit
  Start-Snap, Action-Map „Gameplay", Multiplayer Play Mode) und der
  Zwei-Instanzen-Test über Relay bestanden — nur die eigene Figur
  steuerbar, Positions-Sync auf der Kopie, Ring bleibt lokal.
  8:05 h getrackt (`ABGABE_NOTIZEN.md` → „P-B1").
- 2026-10-23/24 — P-B2-Baustart nach der Design-Runde: PathGrid gebaut
  (Belegungstabelle, Welt-Zelle-Übersetzer, Grenz-Wächter, Scene-Gizmo)
  und sichtgeprüft (Raster, Zieh-Test, zwei Testzellen als Würfel);
  GetLength-Fix nach Live-Dreh der Rastergröße im Play. PlayerSpawner
  gegen fehlenden NetworkManager im Offline-Play gehärtet.
- 2026-10-24 — PathTileView gebaut (sichtbare Kachel je belegter Zelle,
  Abend-Regler „Claude schreibt") samt Kachel-Prefab PathTile;
  Sichtprüfung: zwei Kacheln deckungsgleich mit den Gizmo-Würfeln. Der
  gemeinsame Durchgang wurde am 2026-10-25 in vier Häppchen nachgeholt.
- 2026-10-25 — Geisterbild-Paket gebaut: TileGhost samt Ghost-Prefab und
  zwei transparenten Materialien, BuildModeController (Mausstrahl, Snap
  über beide Übersetzer, Werkzeug-Schalter über die neuen
  Gameplay-Actions Slot1/Cancel) und BuildBarUI mit drei Slot-Scheiben;
  dazu die CellSize-Property am PathGrid. Sichtprüfungen: Hover wechselt
  blau/rot an der Rastergrenze, Leiste und Taste schalten synchron.
- 2026-10-27 — Auftragskette fertig: HasArrived-Auskunft am PlayerMotor,
  BuildOrderQueue (Bestell-Warteschlange, stehende Quittungs-Geister,
  Ankunfts-Bau als Tabelle-und-View-Paar) und der Place-Klick samt
  Shift-Reihe und Owner-Queue-Suche im Controller. Erster
  End-to-End-Bau im Gym bestanden (Play mit Start-Host: Klick → Geist →
  Figur läuft → Kachel) — die lokale Strecke von P-B2 ist damit
  komplett, offen bleibt der Netz-Block.
- 2026-10-28 — Netz-Block-Vorbau: Testarea nach dem Drei-Körbe-Modell
  geordnet (SYSTEM-Trennstrich auf der Wurzel, World und UI als echte
  Parents; das Rig heißt jetzt PathBuildingRig) und der Gym-Testweg
  gebaut — NetworkManager als Prefab plus TestareaBootstrap, Play
  direkt in der Testarea spawnt die Host-Figur. Claudes Awake-Rat
  kostete eine Fehlerrunde (DECISIONS → Gym-Testweg).
- 2026-10-28 — Netz-Block gebaut: PathGridNet auf dem neuen
  Szenen-Objekt GameNetwork (Brief und Durchsage als RPC-Paar im
  universellen [Rpc]-Attribut — das alte ServerRpc-Attribut ist seit
  NGO 2.7 Alt-Bestand), Kassen-Umbau auf den Brief-Aufruf, Solo-Test
  im Gym bestanden. Offen in P-B2: Abbau-Panel, Relay-Test.
- 2026-10-28/29 — Abbau-Panel gebaut: TileInfoPanelUI im HUD (merkt
  sich die Zelle, Knöpfe schließen oder schicken den Abriss-Brief),
  Verwalten-Klick im BuildModeController (nur im Grundzustand, eigener
  PathTile-Layer, Zelle aus der Objektmitte des Treffers) und das
  gespiegelte Remove-RPC-Paar in PathGridNet. Abriss ist Fernbedienung,
  wie am 2026-10-23 entschieden.
- 2026-10-29 — Lauf-Storno nach Isors Exploit-Fund: Bestellung plus
  Wegklicken baute bei Ankunft am falschen Ort fern, weil HasArrived
  zielbezogen ist, die Kasse es aber auftragsbezogen las. Entscheid:
  Der manuelle Laufbefehl storniert alle Bestellungen (DECISIONS);
  CancelAllOrders in der Kasse, Aufruf im ClickCommandInput.
- 2026-10-29 — Relay-Test in beide Richtungen bestanden
  (Blockende-Beweis): Client baut und reißt ab — fremder Stempel,
  ~60 ms Rundreise —, der Host desgleichen mit null Briefweg; 17:26
  getrackt (ABGABE_NOTIZEN → „P-B2").
- 2026-10-29/30 — P-B3-Design-Runde: Karten-Blockout entschieden (vier
  gleiche Gebiete à 50×70 Zellen im 2×2, getrennt durch ein
  Fluss-Kreuz, ein Unity-Terrain, NavMesh zerfällt per Senke in vier
  Inseln; Szene GameWorld), dazu Spielstart (zufällige Game-Id über
  MatchSetup, an der stabilen UGS-PlayerId verankert, Kennzeichnung
  per Zahl) und Verbindungsverlust (Gebiet friert ein, Rejoin als
  vorbereitete Erweiterung) — DECISIONS, Einträge vom 2026-10-29.
- 2026-10-30 — Meilenstein-Planung in fünf Etappen: Fertig-Linien und
  Inhalte von Prototyp bis Portfolio festgelegt (ROADMAP →
  „Meilenstein-Plan", DECISIONS → „Meilenstein-Etappen"); beide
  Status-Tafeln nachgezogen, die Pathmakers-Tafel neu geschnitten mit
  Wochenplan-Band und M1–M6-Karten.
- 2026-10-30 — P-B3-Karte gebaut: GameWorld mit Terrain, Fluss-Senke
  und Zonen-Texturen bemalt (Anker in DECISIONS → „GameWorld-Anker");
  `Tool_MapLayout.cs` als AI-geschriebenes Gizmo-Tool (DECISIONS →
  „Werkzeug-Politik", Karten-Tafel `⚙️ System · Pathmakers-Karte` im
  ARTIFACT_INDEX); NavMesh in vier Inseln zerlegt nach zwei
  Fehlerrunden (Y-Spanne, dann die Layer-Falle — Knowledge:
  `Unity/navmesh-include-layers-filtern-modifier.md`); PathBuildingRig
  zum Prefab gemacht, vier Instanzen auf die Raster-Ecken, Spawn- und
  Despawn-Punkte als Kinder; `PathConnectivity.cs` als Gerüst
  angelegt (Isor tippt die Flood-Fill-TODOs). Hinweis: Schritt
  „Multiplayer Play Mode" des Bau-Zuschnitts war schon P-B1-Bestand.
- 2026-10-30 — Designrunde Monster-Lauf, aus Isors Stopp vor dem
  Gizmo-Coden: Wander-Modell, Rollback und Solo-Lernraum in sieben
  Punkten entschieden, zwei Alt-Regeln abgelöst (DECISIONS →
  „Monster-Lauf: Wander-Modell, Rollback, Solo-Lernraum"); Knowledge:
  `Patterns/flood-fill-breitensuche.md`.
- 2026-10-31 — Zusammenhangs-Gizmo gebaut (Isor tippte die sechs
  TODOs von `PathConnectivity.cs`): Flutfüllung ab der geklemmten
  Einstiegszelle, blaues Overlay über den PathGrid-Würfeln. Der
  Gerüst-Hint der Vorsession zu IsOccupied war falsch (Draußen zählt
  als belegt) — IsInside kam als erste Prüfung dazu, sonst wäre die
  Füllung ins Endlose gelaufen.
- 2026-10-31 — GameWorld spielbar gemacht: System-Gruppe, HUD,
  EventSystem und Kamera aus der Testarea umgezogen, SpawnPoints neu
  gesetzt, Szene in die Build-Liste; `TestareaBootstrap` zu
  `SceneBootstrap` umbenannt (dient jetzt beiden Szenen). Beim ersten
  Lauf den Falsch-Rig-Bug gefunden (Isors eigener Debug-Durchgang:
  FindFirstObjectByType griff Rig 4 — Laufziel und Quittungs-Geist im
  fremden Gebiet, Kachel korrekt bei Rig 1).
- 2026-10-31 — Bau-Regel eingezogen (DECISIONS → „Bau-Regel"):
  `HasFullPath` im Motor (pathStatus == PathComplete), die Kasse baut
  nur bei vollem Weg, Verwerfen räumt auf; Fluss-Test bestanden.
  Isors Lauf-Pendeln bei hohem Tempo über die Agent-Werte gelöst
  (Beschleunigung/AutoBraking — Bremsweg = Tempo²/(2×a)).
- 2026-10-31 — MatchSetup komplett (DECISIONS → „Rig-Zuweisung:
  Brett statt Brief"): NetworkList als Brett (Platz = Game-Id),
  Losbeutel-Zufall beim Host, PlayerSpawner spawnt nach Game-Id statt
  Beitritts-Reihenfolge, Kasse und BuildModeController holen ihr Rig
  per Try-Muster von MatchSetup — keine Szenen-Suche mehr. Der
  PlayerId-Anker für Rejoin folgt mit dem Menü-Weg (im Gym gibt es
  keine UGS-Anmeldung).
- 2026-10-31 — Bau-Input dem Spieler gegeben (DECISIONS → „Bau-Input
  gehört dem Spieler"): ein BuildModeController als Szenen-Objekt
  statt vier je Rig (vier lauschten auf dieselben Actions und liefen
  auseinander — fremde öffneten Panels mit fremden Zellindizes), ein
  Ghost statt vier; beide Szenen umgebaut, Testarea bekam ihr eigenes
  MatchSetup. Dazu Isors Architektur-Checkup über alle 24 Skripte:
  Befunde A1 (Kasse hart statt Try — behoben), A2 (Spawner nach
  Beitritts-Reihenfolge — behoben), Formkram begradigt; die
  Dozenten-Regel `#if UNITY_EDITOR` um Fehlerlogs bestätigt und in
  den zwei neuen Skripten nachgezogen. Territory-Check beim Laufen
  ist durch das Insel-NavMesh erledigt (Fehlklick-Filter → P3).
- 2026-10-31 — Panel-Ausstieg aus P3 vorgezogen: Kachel-Klick im
  Baumodus legt das Werkzeug weg und öffnet das Panel
  (TryOpenTilePanel meldet jetzt bool); Play-Probe bestanden, Destroy
  trifft die richtige Zelle.
- 2026-10-31 — Menü-Weg auf GameWorld und **P-B3 fertig**: SceneId
  um GameWorld erweitert (hinten angehängt — Platz ist Bedeutung),
  alle drei Menü-Starts umgestellt, SceneLoader-Asset nachgezogen;
  Solo-Test über das Menü bestanden. P-B3: 7:36 h getrackt bei 7–8 h
  Schätzung, einen Tag vor dem Wochen-Soll (ABGABE_NOTIZEN → „P-B3").
  Lade-Timeout und PlayerId-Anker als P-B3a in die ROADMAP.
- 2026-11-01 — P-B4-Start, Weg-Kopf und Standardweg (DECISIONS →
  „Standardweg: lokal gebaut"): PathConnectivity macht die
  Marker-Rechnung als `GetEntryCell` öffentlich und bekommt
  `GetExitCell` als Geschwister (Klemme spiegelverkehrt; springt links
  nie an — untere Kante gehört beim Abrunden zur Zelle, obere kippt
  nach außen); neues `DefaultPathBuilder`-Skript legt die Linie lokal
  in `Start`. Isor tippte alles; Stolperer im Review gefangen:
  Klemm-Korrektur als Weiche gebaut (Normalfall lief in
  `Vector2Int.zero`) und eine Schleifen-Bedingung ohne Läufer
  (Endlosschleife — vor dem Play-Druck repariert), dazu `<` statt `<=`
  am Eintritts-Ende.
- 2026-11-02 — Kachel-Sperre komplett und **Standardweg-Autobau
  abgenommen** (DECISIONS → „Kachel-Sperre"): PathGrid besitzt
  `_lockedCells`/`LockCell`/`IsLocked`, der Builder sperrt die zwei
  End-Zellen, `RequestRemoveTileRpc` weist gesperrte Zellen still ab.
  Beide Testgriffe grün: Mittel-Kachel abreißbar (Gizmo-Decke reißt),
  End-Kachel unzerstörbar. Altlast raus: verirrtes
  `using NUnit.Framework;` im PathGrid. Wochen-Soll „P-B3 +
  P-B4-Start bis So 02.11." damit erfüllt. Merkposten in P3:
  Panel/Upgrades auf den End-Zellen — Playtest entscheidet.
- 2026-11-02 — P-B4-Designrunde „Gegner laufen" und Monster-Pipeline
  (DECISIONS → „Monster: der Host simuliert" und „Monster-Typen:
  Steckbrief-Assets"): MonsterDefinition als Steckbrief-SO samt
  Grunt-Asset, Monster.cs als Host-Läufer (MoveTowards über die
  Wegpunkt-Liste, IsServer-Wache), Monster_Grunt-Prefab in der
  Network-Prefabs-Liste. Dazwischen Isors eigener Vorschlag umgesetzt:
  InfoPanelUI als abstrakte Panel-Basis, TileInfoPanelUI umgebaut
  (DECISIONS → „HUD-Panels: eine abstrakte Basisklasse").
- 2026-11-02/03 — Sende-Kette V1 komplett und Solo-Test bestanden:
  SendBuilding samt Layer Clickable, SendBuildingSelector („nur
  meins" per Game-ID), HUD-Sende-Knopf, SendBuildingPanelUI als
  zweiter Panel-Erbe, MonsterSpawner auf GameNetwork — Brief trägt
  nur die Typ-Nummer, Spawn() ist die Durchsage (DECISIONS →
  „Sende-Panel: zwei Wege hinein" und „Sende-Brief: nur die
  Typ-Nummer reist"). Knopf → Grunt läuft die Linie, despawnt am
  Austritt. Unterwegs den Player-Doppel-Spawn behoben: Default
  Player Prefab geleert (das Feld spawnt selbst, bei 0/0/0),
  Player.prefab dafür in die Prefab-Liste — der PlayerSpawner bleibt
  der eine Schreiber. Offen: Multiplayer-Doppeltest, Aufräum-Runde
  (Ein-Panel-Regel, Klick-Verteiler-Entscheid).
- 2026-11-03/04 — Aufräum-Runde, Spawn-Jagd, Rig-Naht: Ein-Panel-Regel
  in der Panel-Basis (statisches Feld), Türen-Regel (OpenForTile /
  OpenForBuilding, ShowPanel protected), Werkzeug-Ziehen schließt das
  Panel; Klick-Verteiler bestätigt für P-B7. Spawn-Jagd über drei
  Ursachen bis zum NGO-Quelltext-Beweis, Fix: SamplePosition-Wache +
  genullte Prefab-Wurzel + WarpToSpawnRpc (DECISIONS → „Spawn-Reise").
  Rig-Naht vorgezogen und komplett (DECISIONS → „Rig-Naht gezogen:
  Variante A"): rigId in allen vier Briefen, Revier-Wache beim Host,
  Rig-Register am Brett, IsInside-Wache gegen fremde Panels.
  **Multiplayer-Doppeltest bestanden** — jeder baut nur auf dem
  eigenen Feld, jeder sendet (noch) auf die eigene Linie. Danach die
  Bühne entschieden (DECISIONS → „Bühne statt Spezialfälle") und
  Block 1 gebaut (IUiMode).
- 2026-11-04 — Ordnungssystem-Durchgang auf Isors Stopp: Gewerk-Modell,
  Präfix-Tabelle und Szenen-Zonen beschlossen (Kern-DECISIONS
  2026-11-04, Regeln in CODE_GUIDELINES), der ganze Bestand in fünf
  Stationen umgezogen und umbenannt (Projekt-DECISIONS →
  „Aufräum-Durchgang"), Play-Test Host + Client grün. Neu:
  `Werkzeuge/systeme.py` erzeugt `SYSTEME.md` (Scripts-Systeme,
  Assets-Ebene, Szenen-Wurzeln aus den .unity-Dateien) und die
  Artifact-Seite „⚙️ System · Pathmakers-Projektübersicht" — deren
  erste Fassung ohne die Hausregeln gebaut war und neu gebaut wurde
  (Kern-STOERUNGEN 2026-11-04).
- 2026-11-04/07 — Bühne komplett, Leben-Brett, CellContent-Umbau,
  Routing-Design: ActiveUiMode gebaut (Block 2) und Block 3
  durchgezogen — InfoPanelUI und BuildModeController auf IUiMode,
  Alt-Spezialfälle gelöscht, Sichtprüfung sechs Punkte grün; das
  `public` im Interface bleibt bewusst (DECISIONS-Nachtrag „Bühne").
  LivesBoard als NetworkList-Brett auf GameNetwork samt Übergabe-Kette
  MonsterSpawner → Monster → Brett, Leben-Abzug am Ziel; Doppeltest
  grün (20 → 19 → 18 auf beiden Rechnern). PathGrid von bool auf
  `CellContent` (DECISIONS → „Zellinhalt statt Belegt-Bit"): HasTile
  als Lauf-Frage, SetContent, Enums-Ordner; beim Umbau den Abriss-Bug
  gefangen (Entfernen schrieb Tile statt Empty). `CanReachExit`
  fertig — Flutfüllung mit Sperrliste, Isor tippte, drei Funde im
  Review (Startzellen-Dreher, zwei verlorene `!`). Werkzeug-Politik
  präzisiert (Formeln Claude, Code Isor) und das Wander-Routing
  ausdesignt (DECISIONS → „Wander-Routing: Planen beim Spawn");
  `WanderRouter`-Gerüst begonnen. Zwei Störungen notiert
  (Speichern-Teufel, Gerüst vor Design — Kern-STOERUNGEN 2026-11-07);
  drei Wissensseiten (Flutfüllung erweitert, NetworkList-Brett,
  emergenter Typ).
- 2026-11-07/08 — Routing fertig, Lauf-Regel gekippt, Distanzfeld:
  `WanderRouter` komplett (NextCandidateIndex und BuildRoute, Zeile
  für Zeile — Claude diktierte, Isor tippte; Sieb als
  CollectCandidates ausgelagert). Der erste Sichttest deckte einen
  Design-Fehler auf: Abwechseln an jeder Gabelung erzeugt unlesbare
  Umwege (Isors Befund samt Soll-Skizzen). Design-Runde inline:
  Lauf-Regel auf Distanzfeld umgestellt (DECISIONS → „Lauf-Regel") —
  `PathGrid.ChangeCount` als Dirty-Flag, `GetDistanceField`/
  `BuildDistanceField` in PathConnectivity, Sieb = Zahlenvergleich,
  Besucht-Liste raus. Sichttests grün: Umweg wird ignoriert, gleich
  lange Arme splitten 50/50, Feld frischt nach Umbau (Dirty-Flag-
  Gegenprobe). Dazu das Höhen-Feature (DECISIONS → „Monster-Höhe"),
  Prefab-Wurzeln geeicht, Mess-Log im PlayerSpawner entfernt;
  Auto-Save geprüft: gibt es im Editor nicht, Isor bleibt bewusst
  bei Strg+S (Antwort auf das Gegenmittel der Speichern-Teufel-
  Störung). Nach der Reflexionsrunde der Prüfpunkt entschieden: Plan
  halten, Wächter nicht vorgezogen, Bau-Komfort als P-B6a eingeschoben
  (DECISIONS → „Prüfpunkt P-B4") — **P-B4 damit abgehakt** (~18:33 h
  bei ~10 h Schätzung, Einordnung in ABGABE_NOTIZEN). Drei
  Wissensseiten (Distanzfeld, Dirty-Flag, Queue gegen Stack), Glossar
  um beide Begriffe ergänzt, beide Status-Tafeln nachgezogen samt
  Wochenplan 09.–15.11. und neuem Karten-Block auf der
  Pathmakers-Tafel. Isors Befund zum Schluss: Sends spawnen noch beim
  Absender — das ist der P-B5-Posten „fester Sende-Ring", erster Punkt
  der nächsten Design-Runde.
- 2026-11-08 — P-B5 „Takt + Senden" designt und gebaut, an einem Tag:
  Design-Runde mit sechs DECISIONS-Einträgen (Rundentakt ohne
  Bereit-Knopf, Sende-Ring mit SeatState, Sende-Pool mit
  Schnappschuss, freilaufende Einkommens-Uhr, Brett-Zugang per
  Instance-Zeiger, Ressourcen vorerst nur Gold — Ressourcen-Runde als
  P-B5v in die ROADMAP), Wechsel auf Development, dann vier Stationen
  in Folge: MatchSetup erweitert (SeatState-Liste, `GetSendTarget`,
  `Instance`), `GameClock` neu, `MonsterSpawner` auf
  Pool/Schnappschuss/Ausschüttungs-Kolonne umgebaut — Sends spawnen
  jetzt beim **Ziel**, der V1-Vermerk ist getilgt —, `GameClockUI`
  als Minimal-HUD. Tests grün: Solo-Selbstsenden, gegenseitiges
  Senden, Schnappschuss-Abgrenzung, HUD auf beiden Maschinen. Zwei
  Posten geparkt: Kampfphasen-Zähigkeit als P2-Prüf-Merkposten
  (Isors Befund, ~90 % Änderungswahrscheinlichkeit), fehlende
  Benennungsregel für Canvas-Objekte in die UI-Runde. **P-B5
  abgehakt** — 4:47 bei 5–6 h Schätzung, erste Unterschreitung
  (Zeiten und Werkzeug-Deklaration in ABGABE_NOTIZEN → „P-B5").
- 2026-11-14 — P-B6, P-B6a und P-B6b gebaut und geprüft (Abschnitt
  seit dem Wechsel am 2026-11-10, getippt 12.–14.11.). **P-B6
  Ressourcen:** `ResourceBoard` (`Scripts/GameState/`) als drittes
  Brett — NetworkList mit Struct-Zeile (Gold/Diamanten/Kacheln/Income
  je Platz, INetworkSerializable + IEquatable), Host einziger
  Schreiber, eigenes `RowChanged`-Event übersetzt NGOs OnListChanged
  in Game-Ids; Tropf auf der ServerTime, Kassen-Methoden im
  Try-Muster, Kachel-Kauf als Brief; Hooks: GameClock zahlt den
  Income-Tick aus, MonsterSpawner mit Preis-Schranke (zahlen → Income
  → Pool); `ResourceHudUI` (`Scripts/HUD/`) als erster Abonnent;
  `MonsterDefinition.DiamondCost` zu `GoldCost` umbenannt
  (Review-Gate-Fund — der Stand stammte aus der Nur-Gold-Zeit). Die
  seit P-B5 offene Delegates-Lernrunde lief dabei am echten System:
  Interface, C#-Event und UnityEvent als drei Gesichter desselben
  Musters. **P-B6a Bau-Komfort:** Halte-Bauen (gehaltene Taste
  bestellt jede überstrichene Zelle, die Queue-Geister zeigen die
  Reihe), Abriss als drittes Werkzeug mit denselben Zieh- und
  Shift-Regeln, Destroy-Slot in der BuildBar. Auf Isors Ansage dazu
  die **Kachel-Kasse**: Bauen bucht beim Setzen ab, Abriss erstattet,
  der Geist rechnet Vorrat minus laufende Bestellungen (DECISIONS →
  „Kachel-Kasse"). **P-B6b Weg-Wächter**, vorgezogen auf Isors
  Erinnerung an den Rollback-Beschluss vom 2026-10-30: `IsPathValid`
  in PathConnectivity, Warn-Tönung je Gebiet nach jedem Announce
  (gemischt statt Vollrot, Regler — Isors UX-Befund im Test),
  Rollback „Last known good" beim Wellenstart samt Kassen-Ausgleich
  (DECISIONS → „Rollback V1"). Testfund dabei: schlafender Crash im
  WanderRouter bei kaputtem Weg — behoben, indem die beschlossene
  Gerade-Linie-Regel erstmals implementiert wurde (Abbruch bei leerer
  Kandidatenliste, Austritt angehängt). Tests grün auf Host und
  Client: Startwerte, Tropf, Kachel-Kauf, Preis-Schranke samt
  Income-Anstieg, Tick-Auszahlung, Zieh-Bauen und -Abreißen mit
  Vorrats-Grenze, Färbung, Rollback. Wer was tippte: Lernlog,
  Eintrag 2026-11-12/14.
- 2026-11-15 — Design-Runde P-B7 entschieden, Code-Durchgang komplett,
  Kurswahl vor dem Bau. **Design-Runde** (vier DECISIONS-Einträge vom
  15.11.): Wächter-Modell Grundfigur mit Spezialisierung am stehenden
  Turm, Adventure-Namen samt Krieger als Nahkreis-Fläche, Preisleiter
  50/75/100/150 mit Kopfgeld-20-%-Regel, Turm in der Bau-Tabelle samt
  Isors Bau-Regel „Türme nur bei gültigem Weg" — der Rollback bleibt
  reines Kachel-System, die Turm-Erstattung entfällt ersatzlos
  (Knowledge-Seite „Verhindern statt auflösen"). Danach der am 14.11.
  vereinbarte **Code-Durchgang** der Claude-getippten Teile, alle drei
  Stationen: ResourceHudUI, P-B6a (Halte-Bauen, Abriss, Kachel-Kasse),
  P-B6b (Färbung, Geraden-Regel, Rollback) — der Code gilt damit als
  Isors; Stationen und Lücken im Lern-Log. Dazu das
  **Standort-Gespräch**: Überblicks-Verlust diagnostiziert
  (Multiplayer-Denkmodell und nicht selbst getippter Code, nicht die
  Architektur), Entscheidung „Fertig bauen vor Refactoring" samt
  erhöhtem Hilfe-Level bis zum Prototyp-Stand (DECISIONS),
  Refactor-Merkliste als P-R in der ROADMAP angelegt (erste Posten:
  rigId/gameId, Path*-Namensfamilie, Methoden-Dichte), und als
  Überblicks-Stütze die Artifact-Seite „⚙️ System · Code-Lageplan"
  gebaut — alle Spiel-Skripte dafür frisch gelesen (ARTIFACT_INDEX).
- 2026-11-15/17 — **P-B7 gebaut: der Dorfschütze steht, der
  Core-Loop ist erstmals geschlossen** (bauen → senden → laufen →
  schießen → sterben → Gold). Fünf Stationen: TowerDefinition als
  Steckbrief-SO; TowerNet als eigener Turm-Briefkasten (gespiegelte
  Brief-Paare Stellen/Abreißen, Kachel-Muster); Anbindung ans
  Platzieren (BuildOrderKind — Aufträge tragen ihre Sorte, Zählung
  je Sorte, Turm-Werkzeug Slot 3 mit Gold-Vorprüfung, vierter
  BuildBar-Slot); das sterbliche Monster (TakeDamage/Die als
  ReachGoal-Spiegel, Bounty-Feld im Steckbrief, Fortschritts-Fenster
  für die First-Regel); VillageArcher (Frag-im-Takt per
  OverlapSphere, First-Regel mit Dranbleiben) und TowerInfoPanelUI
  (drittes Panel-Kind, Abreißen-Knopf, 70 % = 35 Gold). Solo-Tests
  grün: Platzieren mit Gold-Abzug, Schuss-Takt mit Treffer-Log,
  Kill samt Kopfgeld-Buchung, Abriss über beide Klick-Wege.
  Testwerte 20 Schaden / 0,5 s bewusst fürs Testen; echtes
  Balancing an P2/M5. Nebenher: Artifact-Nachzüge (Code-Lageplan
  auf „gebaut" gedreht, Status-Seite vom 08.11. auf den 17.11.
  geholt), Zeiten-Nachtrag P-B5 ~8 h wegen erkannter Tracking-Lücke
  samt 8/4-Teilung der Folgespanne (ABGABE_NOTIZEN), Entscheid
  „große Design-Runde vor dem Alpha-Refactor, Start 18.11. als
  Erstes" (ROADMAP P-R), Abriss-Werkzeug für Türme als
  Alpha-Nachtrag (DECISIONS). Build V 0.0.005 ist für den 18.11.
  verabredet. Wer was tippte: Lern-Log, Eintrag 2026-11-15–17.
- 2026-11-19/21 — **Refactor-Runde gestartet, Block 1 · Weg-Datenkern
  abgeschlossen** (Protokoll samt Rundenregeln: `REFACTOR_LOG.md`).
  Renames per IDE: PathGrid → BuildGrid, PathTileView → TileView,
  WanderRouter → RoutePlanner; PathConnectivity behält den Namen
  (Path ist dort echt). Umbauten: GameLog neu (`Scripts/Diagnostic/`,
  statische Ausnahme, Logs/ neben dem Spiel, vier Warning-Stellen
  verdrahtet — DECISIONS), NEIGHBOR_DIRECTIONS zentral im BuildGrid,
  Flut-Kern FloodFrom vereinheitlicht, BuildRoute in
  CollectRouteCells/ConvertToSurfaceWaypoints geteilt (Isors
  Schnitt), Clamp-Warnings an Entry/Exit. Review-Gate im Kern um
  Punkt 6 (Log-Check) erweitert. Sichttests bestanden; Isors
  Design-Fund dabei: Abriss-Exploit in der Kampfphase → ROADMAP P2.
  Fragerunde: zwei von drei Fragen voll. Zeiten ~7 h (19.+21.11.,
  Grindstone-Nachtrag offen). Wer was tippte: Lern-Log,
  Einträge 2026-11-19/21.
- 2026-11-21 — **Refactor-Runde, Block 2 · Netz & Match
  abgeschlossen** (Protokoll: `REFACTOR_LOG.md`). Renames per IDE:
  PathGridNet → BuildGridNetMessenger („NetMessenger" als
  Rollen-Konvention, TowerNet zieht in Block 6 nach), GetGameId →
  GetRigId (Aufrufer in 14 Skripten mitgezogen); rigId-Wort
  entschieden, Messenger/MatchSetup/PlayerSpawner sind gameId-frei.
  GameLog ausgebaut: Absender-Stempel per CallerFilePath,
  Verkehrs- und Ablehnungszeilen im Messenger, Netz-Kontext- und
  Lotterie-Zeile im MatchSetup, Spawn-Zeilen im PlayerSpawner;
  drei Log-Hausregeln (Ereignis statt Takt · ein Besitzer je
  Zeile · Stufen nach ehrlichem Weg). PlayerSpawner auf
  MatchSetup.Instance, Wiring-Fehler jetzt auch im Build sichtbar.
  Sichttests bestanden, Fragerunde 1 voll + 2 halb. Neue
  ROADMAP-Posten: GameLog-Endabnahme (P-R), Cheat-Tool (P-T).
  Zeit ~2 h. Wer was tippte: Lern-Log, Eintrag 2026-11-21 Block 2.
- 2026-11-22 — **Refactor-Runde, Blöcke 3–5 abgeschlossen**
  (Protokoll: `REFACTOR_LOG.md`). Block 3 · Bau-Werkzeug:
  BuildTool-Enum statt drei Bools, Update als Verteiler, zwei
  Ray-Helfer, vordere Tor-Logs mit Grund, NO_CELL-Sentinel gegen
  Demolish-RPC-Spam; nach gemeldetem Verständnisverlust gemeinsamer
  Stationen-Durchgang — neues Hausmuster nach Fließband-Schüben.
  Netz-Dienste vereinheitlicht: Instance-Zeiger für
  BuildGridNetMessenger, TowerNetMessenger (Rename aus Block 6
  vorgezogen) und MonsterSpawner; Auflöser-Regel „Schlüssel zuletzt"
  (DECISIONS). Block 4 · Player: Kamera-Update in sechs benannte
  Schritte, ClickMarker-Material-Leak gefixt, MARKER_LIFT-Konstante,
  Territorial-Check als vertagter Posten entlarvt (P-R). Block 5 ·
  Monster: 16 Typen als Kapsel-Platzhalter nach Formel-Tabelle
  (DECISIONS), Grau/Gold netzweit über NetworkVariable + Katalog,
  MonsterSkill-Naht, GameLog an Send-Tor, Release und Monster-Enden.
  Alle Sichttests bestanden, Fragerunde je Block. Zeiten 2:44 +
  1:11 + ~1 h. Blöcke 6–8 offen (PLAN). Wer was tippte: Lern-Log,
  fünf Einträge 2026-11-22.
- 2026-11-26/27 — **M1-Abgabepaket gebaut und abgegeben.** GDD
  fertiggestellt (Zeitplan-Kapitel mit Stunden-Modell und
  Gantt-Abbildung, Asset-Bedarf, Quellenverzeichnis,
  Gesamtdurchgang mit Korrekturen) und als Docx/PDF gebaut, dabei
  Zeilenabstand 1,2 und Tabellen-Beschriftungen nachgerüstet.
  Befund dabei: Beim Titelteil-Bau gewinnen die Styles des
  Titelteils über die Formatvorlage — beide Dateien gepatcht.
  Erkenntnis-Dokument neu als Manuskript `ERKENNTNIS.md`
  (892 Wörter) samt eigenem Titelteil. Pitch als Folien-Artifact in
  zwei Design-Durchgängen (15 Folien, dunkel, Visual-first, eigene
  Grafiken plus Prototyp-Screenshots, Stil-Referenz Idle Hero TD).
  Solo- und Netztest (Senden über Regionen), Build V0.0.005, Zip
  `Eric_Rosenberg_3_Spieleprototyp.zip` und Portfolio-Ordner 3 und 4
  samt READ_MEs gefüllt; Abgabe am 27.11. eingereicht. Bekannte
  Kanten notiert (ROADMAP → P4). Zeiten: GDD 8:34 · Erkenntnis
  0:37 · Pitch 1:12 · Packen/Build ~1 h ungetrackt;
  Grindstone-Gesamt 88:40:56.
- 2026-12-04/05 — **P4 · Ingame-Menü, Escape-Treppe, Endszene und
  Quit-Kette gebaut und getestet.** Tag 1 nach der Design-Runde:
  IngameMenuPanelUI als Bühnen-Modus — Escape ruft
  ActiveUiMode.CloseCurrent und öffnet nur auf leerer Bühne das
  Menü (Resume · Options ausgegraut · Quit Game), Modal-Sperre über
  IsOpen plus Vollbild-Blocker; die Menü-Hierarchie baute das
  deklarierte Editor-Tool Tool_BuildIngameMenu ins P_HUD. Tag 2:
  MatchSnapshot als statischer Container (Capture je aktivem Sitz
  **vor** dem Shutdown, Werte kopiert), Szene EndScene samt
  EndSceneController (Tafel aus dem Schnappschuss, eigener Sitz als
  „(you)", Main-Menu-Button), EndScene in SceneId-Enum,
  SceneLoader-Asset und Build Settings eingetragen, OnQuitClicked
  auf die Kette Schnappschuss → GameLog → Shutdown → Endszene.
  End-to-End-Test bestanden (Tafel zeigt echte Brett-Werte, Rückweg
  ins Hauptmenü). Beim Wiederspiel-Test (Isors Fund nach dem
  Session-Ende-Ablauf): Quit verließ die Bühne nicht — die
  statischen Merker IsOpen und ActiveUiMode überlebten den
  Szenenwechsel, die nächste Partie war eingangsgesperrt bzw. warf
  beim Bühnen-Claim eine MissingReferenceException aufs zerstörte
  Menü; Fix am selben Tag: ExitMode() als erste Zeile von
  OnQuitClicked. Bekannte Kante bleibt (DECISIONS 2026-12-04):
  Host-Quit beendet die Partie für alle, die Host-weg-Anzeige beim
  Client ist Alpha-Stoff. Wer was tippte: Lern-Log,
  Einträge 2026-12-04/05.

- 2026-12-07/10 — **Block-6-Vorlauf: Solo-Modus beschlossen,
  Static-Lernrunde, Ferienplan.** Kein Code gebaut. Block 6 (Türme)
  gesichtet — alle drei Skripte gelesen, die drei Posten benannt
  (Sucher/Strategy-Umbau, GameLog im TowerNetMessenger, Demolish
  entfernt Türme). Auf Isors Anstoß das Solo-Arbeitsmodell für den
  Block entschieden (DECISIONS 2026-12-07). Static-Wiederholung mit
  Transfer-Prüfung (Speichersystem; Kontrollfrage Instance gegen
  Suche — Lern-Log 2026-12-07); Knowledge-Seite „static: Dienst
  gegen Zustand" angelegt, Zwei-Achsen-Seite verlinkt.
  Planungs-Gespräch Ferien gegen den Meilenstein-Plan gehalten:
  Pensum-Beschluss und Testwelle (DECISIONS 2026-12-10). Session
  lief über drei Anläufe (App-Schluss zweimal mitten im
  Ende-Ablauf); Block 6 selbst nicht gestartet.

- 2026-12-11/12 — **Block 6 gestartet: Muster-Phase Türme durch.**
  Einstieg mit Bauplan-Tafel und Schuss-Ketten-Abfrage; nach Isors
  Checkpoint-Ruf das Arbeitsmodell nachjustiert auf „Muster
  gemeinsam, Wiederholungen solo" (DECISIONS 2026-12-12). Gemeinsam
  gebaut (Isor tippt, Claude führt je Häppchen): TowerBase (Takt,
  First-Regel-Suche, Host-Gate), abstrakter Obertyp
  TowerAttackStrategy mit Vertrag Attack(focusTarget, tower),
  erster Erbe SingleTargetAttackStrategy; TowerDefinition um das
  Strategie-Feld, Messenger und Prefab umgestöpselt, Asset
  Attack_SingleTarget gesteckt, VillageArcher gelöscht. Sichttest
  grün — Kills samt Kopfgeld laufen über den Vertrag; dazu der
  Teardown-Guard gegen die Stop-NullRef. Zeiten und Einzelheiten:
  REFACTOR_LOG → Block 6; wer was tippte: Lern-Log 2026-12-12.

- 2026-12-12 (abends) — **Block 6 Solo-Messstrecke Teil 1: Area und
  Chain fertig.** Area-Station komplett solo gebaut und im Review
  bestanden (ein Befund: Layer-Doppelbesitz, von Isor behoben);
  Debug-Gizmos als Hook am Strategie-Vertrag eingezogen (DECISIONS
  2026-12-12). MultiShot im Design-Gespräch zu Chain umentschieden
  (3 Sprünge, kein Zurückspringen, Verzögerung + 20 % Abfall —
  DECISIONS 2026-12-12); Chain solo begonnen (Raycast-Weg), die
  Fehlersuche selbst getrieben (Isolations-Test, Gizmo, Log), der
  Sichtbefund kippte die Suche auf OverlapSphere; Fertigbau
  deklariert Claude. Sichttest grün. Startgold testweise auf 1000
  (GameWorld-Szene); Cheat-Tool-Bedarf bestätigt (ROADMAP → P-T).
  Zeiten 0 h 43 + 0 h 44, Block 6 ≈ 5 h 17 (REFACTOR_LOG);
  Reflektierrunde im Lern-Log 2026-12-12.

- 2026-12-13 — **Block 6 Solo-Messstrecke Teil 2: Status-Effekt-
  Unterbau für Slow (Stationen 1–4).** Design-Runde Status-Effekte
  entschieden (fünf DECISIONS-Einträge vom 2026-12-13: Erb-Säulen,
  abgeleiteter Wert, Stack-Regel, On-Hit-Naht, Lern-Griffe). Gebaut:
  `MonsterStatusEffect` + `SlowEffect` (reines C#), `StatusEffect-
  Definition` + `SlowEffectDefinition` (ScriptableObjects) unter
  `Scripts/Monsters/StatusEffect/`, dazu das Asset unter
  `SO_Settings/Effects/` (Multiplikator 0,5; Dauer am Asset noch auf
  2 s zu stellen). Arbeitsformat nach Überlast-Gespräch nachjustiert
  (geführte Einzel-Handgriffe; Lern-Log). Zwei Störungen in
  `Kern/STOERUNGEN.md` (Hook-Ausfall Nr. 3, Kommentar-Regel-
  Aussetzer); Datei-History-Regel geschärft (`Kern/CODE_GUIDELINES`).
  G2-Plan: Final-Fassung Mi 16.12. abends, Feedback erbeten.
  Offen: Stationen 5–7 (Monster-Anbau, Strategie, Sichttest).
  Zeit heute 3 h 07 (Grindstone), Projekt gesamt 99 h 37.

- 2026-12-16 (abends) — **G2-Umbau Kopf-Block: Pitch, Spielwelt,
  Kern-Schleife und Wirtschaft stehen im neuen Gerüst.** Pitch neu
  (drei Kernsätze + Anker-Satz zur WC3-Tradition); „Spielwelt" ersetzt
  Welt-Struktur und Thema/Aussehen/Story (Karte und Gebiete · Bauzone
  · Wirtschaftsraum · Thema und Stil), Spielfeld-Abbildung neu gebaut
  und abgenommen (drei Iterationen, DECISIONS 2026-12-16);
  Kern-Schleife mit neuer Einleitung samt Phasen-Vorschau;
  „Wirtschaft" als eigenes Kapitel (Zwei Währungen · Gold und
  Einkommen · Diamanten und Mine · Startwerte, Start-Arbeiter ergänzt
  — DECISIONS 2026-12-16). Senden-Material unredigiert in ein neues
  Kapitel „Senden" geparkt, die Alt-Unterkapitel der Kern-Schleife zu
  eigenen Kapiteln in Gerüst-Reihenfolge hochgestuft (Spieler →
  Weg-Bau → Türme und Upgrades → Senden → Wellen und Gegner).
  Arbeitsregeln ergänzt: ganzer Kapiteltext zur Abnahme, Bild-Frage
  nach jedem Kapitel, GDD-Fortschrittsstand bei jedem ende.
  Offen: System-Block-Runden, Schluss-Block, Verweis-Durchgang,
  .docx-Neubau (PLAN → „Für die nächste Session").

- 2026-12-16 (spät) — **G2-Umbau System-Block und UI: alle fünf
  System-Kapitel und die Benutzeroberfläche stehen im neuen
  Gerüst.** Wirtschafts-Kür-Bilder gebaut und eingebaut
  (GDD_Einkommen in zwei Runden, GDD_Startwerte); „Spieler" mit
  Einleitung, Third-Person zuerst, geschärftem Queue-Absatz und dem
  Steuerungs-Bild samt Label-Ergänzungen (Mausrad, Leertaste);
  „Kacheln und Wegbau" in vier Unterkapitel gegliedert; „Türme" mit
  Towerbau, Klassensystem und je Klasse einem Unterkapitel,
  Turm-Panels-Bild eingebaut (Panel-Titel auf Villager korrigiert);
  „Senden" mit Einleitung, Sende-Bremse und Sende-Ring; „Monster"
  (Normale · Bosse · Laufregeln, gegen den Bau geprüft) samt
  GDD_Monstertypen; „Benutzeroberfläche" mit fünf Unterkapiteln und
  HUD-Bild (fünf Slots, Zahnrad-Knopf); Persistenz hinter die UI
  gezogen. Vier DECISIONS-Einträge, zwei offene Design-Fragen
  geschlossen. Offen: Referenzen-WC3-Sätze, Rest-Verweis-Durchgang,
  .docx-Neubau samt Word-Finish und PDF, Präsentation.

- 2026-12-16 (nachts) — **G2-Abschluss: GDD und Präsentation
  abgabefertig in `4_GamePitch`.** Referenzen-Kapitel um zwei Sätze
  zur Warcraft-3-Kartenszene ergänzt (K4); Verweis-Durchgang ohne
  Korrektur (Kapitel-Verweise, 17 Bilder, Sammelliste); die
  Überschrift „Zwei Währungen" bleibt trotz Zahlwort-Fund (Isor).
  .docx neu gebaut (Abbruch beim ersten Lauf: pywin32 fehlte, siehe
  `Kern/STOERUNGEN.md`), Isors Word-Finish und PDF; Wort-für-Wort-
  Abgleich PDF gegen Manuskript ohne Textabweichung, drei
  Deckblatt-Fehler (Titel „PathmakerTD" zweimal, Datum 16.10.)
  gefunden, in Word und im `GDD Titelteil.docx` korrigiert.
  Abgabeordner aufgeräumt (`.vs` aus 2_ModelViewer, `Logs` aus
  3_Spieleprototyp nach `99_Archiv\_Zu_Loeschen`), beide READ_MEs
  nachgezogen, alte GDD- und Pitch-Fassungen nach
  `Arbeitsdateien\Sicherung` archiviert. Präsentation neu gebaut
  (19 Folien, DECISIONS 2026-12-16). Offen: Upload auf Canvas bis
  Fr 18.12. (Isor). Zeit (Grindstone, Slice „Semester 3_ Pathmaker
  TD"): 15.12. 2 h 00 (ab 16:30), 16.12. 4 h 31 (ab 18:00), zusammen
  6 h 31 für den G2-Nachzug dieser zwei Tage.

- 2026-12-17 (nachts) — **Quellenverzeichnis Harvard-konform,
  Abgabe hochgeladen, englische GDD-Fassung.** Isor bemerkte, dass
  das Quellenverzeichnis nicht dem SAE-Harvard-Leitfaden folgt
  (`_Regelwerk/Leitfaden_Harvard_Zitation.md`, Bewertungskriterium
  „alle Quellen angegeben"): Spiele fehlten, keine Kurzbelege. Neu
  15 Einträge im Stil des TDD aus Semester 2 (Spiele, Warcraft-3-Karten,
  Engine und Werkzeuge, zwei Texturen), Kurzbelege an der jeweils
  ersten Nennung. Eingesetzt per Skript direkt in die fertige
  `GDD Pathmakers TD.docx` (Isors Word-Finish bleibt), PDF neu
  exportiert nach `Arbeitsdateien` und `4_GamePitch`, Vorfassungen in
  `Arbeitsdateien\Sicherung\` (`_vor-quellen`); `GDD.md` gleichgezogen.
  Isor hat hochgeladen. Daneben die englische Fassung für externes
  Feedback: `Arbeitsdateien\GDD_EN\` (Manuskript, 17 Bilder samt SVG,
  docx, PDF, 43 Seiten, ohne SAE-Deckblatt). Bekannt und bewusst
  stehen gelassen: URL ohne spitze Klammern, „o. O." fehlt bei vier
  Einträgen.
  Nachtrag 17.12. (Feedback einer Klassenkameradin): Überschriften mit
  zweistelliger Nummer sprangen einen Standard-Tabstopp (1,25 cm) weiter
  nach rechts. Behoben in DE- und EN-docx samt PDF und
  `4_GamePitch`, danach auf Isors Wunsch Leerzeichen statt
  Tabstopp: Ebene 1 zwei, Ebene 2 fünf (sichtbar tiefer, Lücke bei
  ein- und zweistelligen Nummern gleich); `abgabe_bauen.py` macht das
  künftig selbst.
  Ebenfalls angemerkt: zu viele „, und“-Satzketten (38 Stellen). Im
  Text noch nicht geändert, für künftige Texte als Schreibregel
  übernommen. Neu hochladen entscheidet Isor.

- 2026-12-27 — **Wiedereinstieg, Block 6 im Code zu, Gutachten,
  Turm-Abriss und Turm-Vorschau.** Slow fertig: Monster-Anbau,
  On-Hit-Liste am Turm-Steckbrief, Stapelgrenze; Sichttest bestanden.
  Neutrales Gutachten über alle 70 Skripte (Fable-Agent, nur lesend):
  19 Befunde, Architektur tragfähig
  (`_HARNESS_Pathmakers_Gutachten.md`); B1, B2, B5, B6 behoben. Dazu
  die Rollback-Lücke vor der ersten Welle (Isors Fund), Türme abreißen
  per Einzelklick, Log-Zeilen im TowerNetMessenger, Markierung am Turm,
  `BuildGhost` mit Vorschau-Prefab im Steckbrief; die zwei
  Geister-Materialien trugen vertauschte Namen (Isors Fund) und sind
  richtiggestellt. Sechs DECISIONS-Einträge vom 2026-12-27. Im Spiel
  bestätigt: Slow, Rollback mit Turm, Rollback vor der ersten Welle,
  Abriss, Markierung, Vorschau, auch die Turm-Vorschau wartender
  Bauaufträge. Ohne eigenen Test: B1, B5, B6. Zeit
  (Grindstone, Slice „Semester 3_ Pathmaker TD"): 2 h 22 (ab 13:53)
  und 2 h 34 (ab 16:24), zusammen 4 h 56.

- 2026-12-27 (abends bis nachts) — **KI-Spielwiese aufgesetzt, HUD
  dort neu gebaut, UI-Zielbild gefunden.** Nebenschiene, nicht die
  Abgabe; am Original wurde nichts geändert. Kopie des Unity-Repos als
  eigenes privates GitHub-Repo angelegt (`Kern/PFADE.md` →
  `PROJEKT_PATHMAKERS_KI`), auf Unity 6.7 LTS gehoben, „MCP for Unity"
  samt uv eingerichtet und mit einem Test-Würfel geprüft; Commits
  macht Isor per Klick-Befehl („Update KI V 0.0001" bis „0.0003").
  HUD-Schritt 1 in der Kopie: `P_HUD` nach dem GDD-Bild neu aufgebaut,
  vier Zonen und fünf Werkzeug-Slots unter `NeueHUD`. Isor fand im
  Maustest, dass Zahnrad, Escape und Senden-Slot nichts mehr öffneten;
  die Panels hingen noch unter `AlteHUD`. Schritt 2: alle vier Panels
  nach `NeueHUD` gezogen, das Turm-Panel ins Prefab geholt, `AlteHUD`
  entfernt; von Isor mit echter Maus bestätigt. Funde im Bestand, die
  auch das Original betreffen: Zifferntasten passen nicht zur
  Slot-Reihenfolge (Laufen und Senden ohne Taste), Phase und Timer
  zeigen Rohwerte, kein HUD-Skript liest die Leben, der Options-Knopf
  im Ingame-Menü ist ohne Funktion. Danach die Stilsuche: rund
  fünfzehn Probebilder, vier Symbol- und drei Rahmen-Bögen aus ChatGPT;
  tragfähig wurde es erst mit Isors eigenen Referenzbildern. Ergebnis
  ist ein Zielbild und eine Probe in der echten HUD-Anordnung
  (DECISIONS → „2026-12-27 — KI-Spielwiese: UI-Zielbild Gilden-Brett").
  In Unity ist der Look noch nicht eingebaut. Ablage: Proben,
  Symbol-Bögen und Prompt-Texte in der Kopie unter `Docs\Reference\`,
  Isors Referenzen im Datenbaum unter
  `01_Uni\Semester_3\Arbeitsdateien\Pathmakers_UI_Stilvorlagen\`.
  Ungeprüft: die Szene `Testarea.unity` der Kopie, Wellenphase und
  andere Auflösungen im neuen HUD. Zeit nicht gemessen (kein
  Grindstone, kein Abgabe-Projekt).

- 2026-12-28 — **Sieg und Niederlage begonnen (Schritt 3).**
  Design-Runde zum Ablauf durch (DECISIONS, zwei Einträge vom
  2026-12-28). Gebaut, Isor tippt die Logik: Rundenzähler in der
  `GameClock`, `TryEliminateSeat` und `CountSeats` im `MatchSetup`,
  Ereignis `LivesChanged` in der `LivesBoard`, neue Klasse
  `MatchReferee`. Im Solo-Test mit einem Start-Leben bestätigt:
  „Round 2 started", „Seat eliminated: rig 1" und „Rig 1 takes
  place 1", die letzten zwei je einmal trotz mehrerer Monster. Die
  bekannte NetworkVariable-Warnung kommt weiter einmal je Monster.
  Nicht getestet: mehrere Spieler. Isors Architektur-Frage (zu viele
  Einzelstellen): Die Gutachten-Befunde B3, B10 und B11 treffen sie,
  das Rig-Objekt ist vertagt. Gemessene Zeit (Grindstone, ab 12:22):
  2 h 26.

- 2026-12-28 — **Sieg und Niederlage, zweiter Abschnitt (nachmittags).**
  Gebaut (DECISIONS, zwei weitere Einträge vom 2026-12-28): im
  `MatchReferee` das Ergebnis-Brett (Struct `SeatResult` mit Platz und
  Runde), die Schwellen-Prüfung samt Enum `MatchState`, die
  Sieger-Zeile und das Ereignis `MatchFinished`; der `MatchSnapshot`
  nimmt Ausgeschiedene auf, die Endszene zeigt Platz und Runde; neue
  Klasse `MatchExit` als Ausgang für Quit und Partie-Ende. Bis gegen
  17 Uhr tippte Isor die Logik, danach schrieb Claude Block für Block
  mit Isors Go. Im Solo bestätigt: „Rig 1 takes place 1 in round 1",
  „Match finished in round 1", die Endszene kommt von selbst und zeigt
  „Player 1 (you)   Place 1   Round 1", der Knopf führt ins Hauptmenü;
  dasselbe über den Mehrspieler-Start mit Isor allein. Nicht getestet:
  mehrere Spieler (auf Isors Ansage ganz am Schluss). Unterwegs
  überschrieb der Code-Editor einmal Claudes Änderungen
  (Kern-STOERUNGEN). In der Szene GameWorld hängen `MatchExit` und die
  `GameClock`-Referenz am GameNetwork-Objekt; die Testarea hat keine
  Bretter und noch kein `MatchExit`. Gemessene Zeit (Grindstone, ab
  15:30): 2 h 14; mit dem Vormittag 4 h 40 am Tag.

- 2026-12-29 — **Sieg und Niederlage, dritter Abschnitt: StatsBoard.**
  Drei Entscheidungen (DECISIONS, Einträge vom 2026-12-29):
  Verbindungsverlust zählt als Ausscheiden, Rig-Objekt schmal vor dem
  Feld-Abbau, Statistik-Klasse samt „Game Results"-Tabelle. Gebaut,
  Isor tippt die Logik: neue Klasse `StatsBoard` (Zeile `StatsRow`,
  sechs Melde-Methoden, `TryGetRow`, `GetRow`) und sieben Meldestellen
  in `Monster`, `MonsterSpawner`, `ResourceBoard`,
  `TowerNetMessenger` und `BuildGridNetMessenger`; in der GameWorld
  hängt das Board am GameNetwork-Objekt, vier Felder verdrahtet. Im
  Spiel gesehen (Isor): ein Monster stirbt, die Log-Zeile „Monster
  killed: rig 1 earns 20 gold bounty" kommt, die Konsole bleibt ohne
  Fehler. Nicht geprüft: ob die Zähler stimmen, sie werden noch
  nirgends angezeigt. Die Testarea ruht ab heute. Gemessene Zeit
  (Grindstone, ab 14:15): 2 h 27.

- 2026-12-29 — **Sieg und Niederlage, vierter Abschnitt (abends): die
  Kette bis zum Abgang ist geschrieben.** Vier Entscheidungen
  (DECISIONS, vier weitere Einträge vom 2026-12-29). Gebaut: Der
  `MatchSnapshot` holt die sechs Zähler und die Endrunde und sortiert
  nach Platz; die Endszene zeigt „Round N" und je Spieler Platz, Name
  und alle Werte; neue Klasse `DefeatPanelUI` samt Panel in der Szene;
  neue Komponente `Rig` an den vier Feld-Prefabs, `MatchSetup` führt
  eine Rig-Liste statt sieben Einzellisten in fünf Klassen; `gameId`
  heißt in vier Dateien `rigId`; Feld-Abbau in sechs Stationen
  (Türsteher, Monster, Kolonne, Türme und Kacheln, Figur, Auslöser im
  `MatchReferee`); ein Client, der geht, scheidet aus. Im `P_HUD` sind
  `ResourceStrip`, `WaveClock` und `IncomeClock` abgeschaltet, nicht
  gelöscht. **Wer schrieb:** Isor tippte den Schnappschuss (TODO 1
  bis 7) und die StatsBoard- und GameClock-Abfrage in `MatchExit` und
  diktierte die Sortier-Schleife; ab dem Text der Endszene schrieb
  Claude, ab dem Popup auf Isors Ansage alles, Block für Block mit Go.
  Zwei Einmal-Werkzeuge im Editor-Ordner sind KI-geschrieben und so
  deklariert (`Tool_BuildDefeatPanel`, `Tool_BuildRigs`). **Im Solo
  bestätigt:** Endszene mit „Round 2" und den Werten eines Laufs
  (Bildschirmfoto); nach dem Rig-Umbau ein Lauf ohne Fehler (Isor);
  der Feld-Abbau in zwei Läufen (23:42 und 23:54) per `game.log`:
  „Seat eliminated", Platz, 33 Kacheln abgebaut, „Rig 1 torn down",
  dann „Match finished", keine Warnung aus dem Spielcode; Türme,
  Monster und Figur weg nach Isors Beobachtung. **Nicht getestet,
  braucht zwei oder drei Spieler:** Sortierung und „still playing",
  das Popup, der Türsteher, der Kolonnen-Stopp, der Abgang als
  Ausscheiden. Nicht gelesen: 40 Warnungen in der Unity-Konsole, sie
  kommen nicht aus dem GameLog. Unterwegs belegte die KI-Kopie den
  Port 7777, der Start im Original schlug so lange fehl. Isor will
  die Stationen am nächsten Tag gemeinsam durchgehen. Gemessene Zeit
  (Grindstone, ab 16:46): 7 h 09, nach Isor nicht ganz genau; mit dem
  Nachmittag 9 h 36 am Tag.
- 2026-12-30 — Durchgang, HUD-Gerüst und Sende-Panel bis zu den Karten
  mit Preis (Sprachsitzung, Isor tippt die Logik). **Durchgang** durch
  alles vom 29.12. abends in sieben Stationen, gemessen 1 h 00
  (Grindstone, ab 12:13); dabei `SendBuilding._gameId` von Isor von
  Hand zu `_rigId` umbenannt und die vier Szenenwerte neu eingetragen,
  Solo-Spawn läuft. **Der Mehrspieler-Test ist vertagt** (Isor): erst,
  wenn alles für die Alpha steht. **HUD-Gerüst** per Einmal-Werkzeug
  `Tool_BuildHudSkeleton` (Claude) im `P_HUD`-Prefab: vier Zonen,
  `Panels`, `Overlays`, je eigener Unter-Canvas, Bestand aus `AlteHUD`
  umgezogen. Zwei Fehler des Werkzeugs unterwegs (zerstörter Transform
  beim ersten Lauf, Maßstab 0 nach dem Umzug), behoben mit einem
  Reparatur-Lauf; Schnellplätze sichtbar, mittig und klickbar nach
  Isors Prüfung im Solo. **Sende-Panel:** Katalog im `MonsterSpawner`
  mit 16 Einträgen gefüllt; neu `SendMonsterCardUI` und das Prefab
  `SendMonsterCard`, `GetDefinitionCount`, die Schleife in
  `SendBuildingPanelUI.Start` (alles von Isor getippt). Im Spiel
  bestätigt: 16 Karten unter `CardGrid`, vier je Reihe, mit
  unterschiedlichen Preisen. Die Typ-Nummer heißt überall
  `monsterTypeId` (28 Stellen in drei Dateien, von Claude umbenannt).
  Danach Layout des Panels begonnen: 850 × 750 rechts, `TitleBar`,
  `Picture` 250 × 250, `InfoBox`, `CardGrid`; Stand beim Sichern: der
  X-Knopf wird in die `TitleBar` gesetzt, das Raster ist noch nicht
  auf die neue Breite eingestellt. Startleben stehen als Testwert
  auf 3. Gemessene Zeit für HUD-Gerüst und Sende-Panel zusammen
  (Grindstone, ab 13:15): 2 h 11; mit dem Durchgang 3 h 11 am Tag.
- 2026-12-30 — Sende-Panel: Layout fertig, Etappe 3 (Klick sendet),
  X-Knopf und gemeinsamer Panel-Blocker (zweite Session des Tages,
  Sprachsitzung, Isor tippt die Logik). **Layout:** `CardGrid`
  818 × 388 mit Zelle 194 × 87, Abstand 8, vier Spalten; die Karte
  trägt `MonsterIcon` 71 × 71 links, `StockText` oben rechts (fester
  Platzhalter 10 bis Etappe 6), `PriceText` und `CoinIcon` unten
  rechts (Münze noch ohne Sprite). Vorlage für die Aufteilung war ein
  Bild aus der KI-Spielwiese; die Fußzeile daraus ist gestrichen, der
  alte `Button_Send` ist aus. **Etappe 3:** Die Karte bekommt in
  `Setup` das Panel mit, `SendOnClick` ruft
  `SendBuildingPanelUI.RequestSendMonster`, das Panel ruft
  `RequestSendMonsterRpc`; der Knopf ist im Karten-Prefab verdrahtet.
  Im Solo bestätigt, ohne Fehler. **X-Knopf:** schloss nicht, obwohl
  Verdrahtung und `_panelRoot` stimmten. Isors Hypothese
  „Dauer-Anzeige" im Test widerlegt; Ursache war der Titeltext, der
  als Raycast Target vor dem Knopf lag. Behoben: `Button_X` hinter
  den Titel in der Reihenfolge, Raycast Target am Text aus.
  **Klick daneben:** neu `PanelBlockerUI` und das Objekt
  `PanelBlocker` als erstes Kind von `Panels`; `InfoPanelUI` schaltet
  ihn in `ShowPanel` an und in `ExitMode` aus. Im Spiel bestätigt für
  Sende-, Tile- und Turm-Panel: Der erste Klick daneben schließt nur.
  Der alte `Blocker` des Ingame-Menüs heißt jetzt `MenuDimmer`. Ein
  Fehler von Claude unterwegs: die Zeile `pointerEnter` gibt es in der
  Vorschau des `InputSystemUIInputModule` nicht, gemessen wurde über
  „Selected". Gemessene Zeit bis zum Sichern (Grindstone, ab 15:25):
  1 h 46; mit der ersten Session 4 h 57 am Tag.
  **Nach dem Sichern, Etappe 4 (Hover-Infobox):** `MonsterDefinition`
  um `DisplayName`, `Description` und `Icon` erweitert (Isor); das
  Boss-Kennzeichen entfällt vorerst. Der Inhalt der `InfoBox`
  (`NameText`, `DescriptionText`, `ValueRow` mit drei Paaren aus Icon
  und Zahl) kam nach Isors Zuruf aus dem Editor-Werkzeug
  `Tool_BuildSendInfoBox` (Claude), das auch die sechs Felder des
  Panel-Skripts verdrahtet. Beim ersten Lauf lagen Isors von Hand
  angelegte Objekte (`nameText`, `descriptionText`, `valueRole`)
  doppelt darunter, von Isor gelöscht. Code: `ShowMonsterInfo` (Isor),
  `ShowDefaultInfo` (Claude auf Zuruf, nach vertauschter
  Zuweisungsrichtung), `OnPointerEnter` und `OnPointerExit` an der
  Karte (Isor). Im Solo bestätigt: Standard beim Öffnen, Werte beim
  Hover, Standard beim Verlassen. Vier Monster-Assets tragen
  Testtexte. Gemessene Zeit danach (Grindstone, ab 17:21): 0 h 57;
  die Session zusammen 2 h 43, der Tag 5 h 54.
- 2026-12-30 — Sende-Panel fertig: Monsterbild, Etappe 5 und Etappe 6
  (dritte Session des Tages, abends, im Sprach-Anruf).
  **Monsterbild:** Feld `_monsterIcon` und die Zeile in `Setup`
  (Isor), im Prefab verdrahtet; nur `SO_Monster_04` trägt ein Bild,
  die anderen Karten zeigen eine weiße Fläche.
  **Etappe 5 (Ausgrauen):** `RefreshDisplay` an der Karte setzt
  `interactable` nach Gold gegen Preis; das Panel merkt sich die
  Karten in einer Liste, hört auf `RowChanged` und prüft einmal beim
  Start (alles Isor, einzelne Zeilen mit Ansage). Im Solo bestätigt:
  grau beim Öffnen, live beim Senden.
  **Etappe 6 (Vorrat):** neue Klasse `SendStockBoard` am
  `GameNetwork`-Objekt der GameWorld (Gerüst und, auf Isors Zuruf,
  die vier Logik-Blöcke von Claude, danach Block für Block
  durchgegangen). Im `MonsterSpawner` die Vorrats-Schranke vor der
  Gold-Schranke und das Abziehen danach (Isor). Karte zeigt die Zahl
  im `StockText`, das Panel hört zusätzlich auf `StockChanged` (Isor).
  Im Solo bestätigt: 10 je Karte, sinkt beim Klick, füllt im Takt
  nach, die Konsole meldet „out of stock". Der Takt steht in der
  Szene als Testwert auf 3 Sekunden. Zum Schluss Aufräumen durch
  Claude: überholte Kommentare, `RefreshAffordable` zu
  `RefreshDisplay`, `HandleRowChanged` zu `HandleBoardChanged`. Ein
  alter TODO-Kommentar im `BuildGridNetMessenger` ist gelöscht (Isor).
  Eine Grindstone-Zeit wurde nicht genannt.
- 2026-12-31 — Panel-Basis gebaut (P-A1, Schritt 0; Session ab 15:14,
  im Sprach-Anruf). Vier Panel-Klassen umbenannt (Claude, samt
  Meta-Dateien), `NeueHUD` aufgelöst und die HUD-Objekte nach der neuen
  Namensregel umbenannt (Isor). Neue Klasse `DetailsView` (Isor),
  `SendPanel` darauf umgestellt, `ValueRow` ohne Hover aus (Isor). Der
  alte `Button_Send` samt `SendGruntOnClick` ist weg. Aus dem
  Sende-Panel entstand `P_PanelBase`; Karten, Icons und Zahlen wurden
  dafür kurz unter `Panels` geparkt und danach zurückgeholt. Im Solo
  bestätigt: Öffnen, Hover, Senden, Schließen. In `TowerBase` ist der
  Editor-Namensraum entfernt (Befund F1), das Projekt kompiliert damit;
  ein Build wurde nicht gemacht.
  Gemessene Zeit (Grindstone, ab 15:14): 1 h 56.
- 2026-12-31 — Umbau vor der Mine, Schritte 1 und 2 sowie die Hälfte
  von 3 (P-A1; zweite Session des Tages, im Sprach-Anruf). Anlass war
  Isors Einwand, er wisse beim Programmieren oft nicht, wohin er
  greifen muss; ein neutrales Gutachten (Agent) riet zu einer
  Rollenregel statt einer Player-Klasse (DECISIONS vom selben Tag).
  **V 0.0030:** `MatchSetup` heißt `PlayerSeatBoard`, samt Datei,
  Feldern und den 14 Stellen in `GameWorld`, `Testarea` und `P_HUD`
  (Claude, bei geschlossenem Unity). Im Solo bestätigt. **V 0.0031:**
  `OwnRigId`, `IsOwnRig` und `TryGetActiveRigId` am `PlayerSeatBoard`;
  sechs Klassen fragen dort, statt selbst umzurechnen
  (`ResourceHudUI`, `DefeatPanel`, `SendPanel`, `MatchExit`,
  `SendBuildingSelector`, `BuildModeController`; alles Isor).
  `DefeatPanelUI` heißt `DefeatPanel` (Claude). Im Solo läuft das Spiel,
  das Spiel-Log zeigt Rig-Zuteilung und eine gesendete Welle. Nicht
  geprüft: die Zahlen der abgeschalteten Ressourcen-Leiste, das
  Defeat-Fenster und alles mit einem Gast. `TryGetActiveRigId` wird
  noch nirgends benutzt. An der Mine wurde nur der Entwurf begonnen.
  Die Zeit steht im nächsten Eintrag.
- 2026-12-31 — Umbau vor der Mine abgeschlossen, Mine bis zur laufenden
  Figur (P-A1; dieselbe Session, abends, im Sprach-Anruf).
  **V 0.0032:** Alle sechs Host-Anfragen fragen mit `TryGetActiveRigId`
  nach dem Absender (Logik Isor); damit sind die Lücken bei
  Kachel-Kauf, Kachel-Abriss und Turm-Abriss zu. Die vier Bau-Anfragen
  tragen keine rigId mehr, `TilePanel` und `TowerPanel` merken sie sich
  nicht mehr (Claude). **V 0.0033:** `MineBoard` (Miner mit Startzeit,
  Traglast je Spieler) und `MineClock` (Gutschrift bei Ankunft), Kern
  je von Isor. Im Solo-Log lagen die zweite und dritte Lieferung 12,0 s
  auseinander, die erste kam sofort (ROADMAP, Lade-Timeout).
  **V 0.0034:** `MinerView` bewegt eine Figur, `MinerSpawner` stellt je
  Miner eine hin (Kern Isor); `Tool_BuildMine` (Claude) baut Mine,
  Punkte und Platzhalter-Kapsel. Worker heißt überall Miner, sieben
  Methoden im `Rig` heißen nach dem, was sie herausgeben, `GetRigGrid`
  und `GetRigView` sind weg. Dabei gefunden und behoben: Die
  Sendegebäude 3 und 4 standen am Feld des jeweils anderen. Im Solo
  bestätigt: Bauen, Senden, Liefern, laufende Figur. Nicht geprüft:
  alles mit einem Gast, der Kachel-Kauf (Knopf abgeschaltet), die
  Abweisung eines Ausgeschiedenen. Der Diamanten-Tropf läuft noch
  neben der Mine her. Gemessene Zeit für diesen und den vorigen
  Eintrag (Grindstone, 17:24 bis 20:48): 3 h 24; mit der Panel-Basis
  5 h 20 am Tag.
- 2026-12-31 — Miner kaufen, Host-Seite geschrieben (P-A1; dieselbe
  Session, neuer Timer nach 20:48). `MineBoard` führt je Spieler eine
  Zeile mit Traglast, Minern im Bau und Zeitpunkt des nächsten;
  `QueueMiner`, `FinishMiner`, das Fertigwerden in der `MineClock` und
  `RequestBuyMinerRpc` im neuen `MineNetMessenger` sind von Isor
  getippt. Neue `MineDefinition` (`SO_Mine`) mit allen festen Werten der
  Mine, auf Isors Einwand (Umbau Claude). `Tool_BuildMine` verknüpft
  alles, die Szene ist geprüft. Zum Testen liegen am `MineNetMessenger`
  zwei Einträge im Kontextmenü. Im Solo bestätigt (Log 21:30 bis
  21:33): fünf Käufe angenommen, der sechste abgelehnt, alle 10 s ein
  Miner, sechs liefern, 0 Fehlerzeilen. Danach ergänzt und noch nicht
  im Lauf gesehen: die Log-Zeile „Miner ready". Nicht geprüft: Kauf
  durch einen Gast, Abweisung bei zu wenig Diamanten. Commit-Text für
  V 0.0035 liegt bereit.
- 2026-12-31 — Traglast-Upgrade, Host-Seite fertig (P-A1; dieselbe
  Session, V 0.0036). `UpgradeCarryLoad` im `MineBoard`, die
  Preis-Formel in der `MineDefinition` und `RequestUpgradeCarryLoadRpc`
  im `MineNetMessenger` hat Isor getippt. Die Mine rechnet jetzt in
  großen Zahlen (Miner trägt 10, kostet 50). Im Solo bestätigt (Log
  21:54): acht Upgrades für 30 bis 100 Diamanten, das neunte mangels
  Diamanten abgelehnt, die Lieferung stieg von 10 auf 18, 0 Fehler-
  und Warnzeilen. Nicht geprüft: das Maximum von 20, ein Gast.
- 2026-12-31 — Kachel-Kauf in die Mine umgezogen (P-A1; dieselbe
  Session, V 0.0037). `RequestBuyTileRpc` liegt jetzt im
  `MineNetMessenger` (Logik Isor), der Preis von 50 in der
  `MineDefinition`. Im `ResourceBoard` sind Kauf und Diamanten-Tropf
  weg, die siebenfache Index-Prüfung steht einmal in `TryGetRow`; der
  Kauf-Knopf ist aus `ResourceHudUI` entfernt (Claude). Im Solo
  bestätigt (Log 22:05 bis 22:07): Abweisung ohne Diamanten, zwei
  Kacheln gekauft, Bauen, Abreißen, Senden, Kopfgeld, 0 Fehlerzeilen.
  Vier Warnungen des `RoutePlanner`, als eine Kachel bei laufender Welle
  abgerissen wurde. Befund Isor: Der Sende-Vorrat füllt sich nach dem
  Senden unterschiedlich schnell nach, weil der gemeinsame Takt
  durchläuft.
- 2026-12-31 — Sende-Vorrat mit eigener Nachfüll-Zeit je Platz
  (dieselbe Session, V 0.0038; Logik Isor). Damit ist sein Befund vom
  selben Abend behoben. Im Solo nach Isors Augenmaß bestätigt, nicht
  gemessen und nicht mit einem Gast geprüft.
- 2026-12-31 — Minen-Panel gebaut (P-A1; dieselbe Session, nachts,
  geplant als V 0.0039). `MinePanel` und `MineCard` nach dem Vorbild
  des Sende-Panels (Hüllen Claude); was jede Karte zeigt, welcher Wert
  beim Drüberfahren steht und die Rechnung für den Ladebalken hat Isor
  getippt. `MineBoard` meldet Änderungen mit `MineChanged`. Panel und
  Slot „Mine" baut `Tool_BuildMinePanel` in `P_HUD`. Nach Isors
  Rückmeldung zweimal umgebaut (DECISIONS → „2026-12-31 —
  Minen-Panel: dieselbe Karte wie beim Senden"). Im Solo bestätigt: alle drei
  Käufe über die Knöpfe, „Miner ready" im Log, Balken. Behoben: eine
  NullReferenceException beim Match-Ende. Offen: Bilder und Symbole
  sind Platzhalter, Klick auf das Minen-Gebäude öffnet noch nichts, die
  Test-Einträge sind noch da, alles nur ohne Gast geprüft.
  Danach Befund Isor: Beide Panels flackern in den Lücken zwischen den
  Karten. Behoben im Code (Claude, `CardGrid`), **im Spiel noch nicht
  geprüft**; dafür muss „Rebuild Mine Panel" noch einmal laufen. Der
  Commit V 0.0039 steht aus.
- 2026-12-31 — Leiste schaltet Panels direkt um (P-A1; dieselbe
  Session, V 0.0039 committet, dies geplant als V 0.0040). Flackern
  weg, von Isor im Spiel bestätigt. Der `PanelBlocker` liegt jetzt
  unter der Leiste (Isor, im Prefab); Umschalter `ToggleForMine` und
  „Move" schließt Panels (Isor, letzte Zeile des Umschalters von
  Claude ergänzt), Übertrag ins Sende-Panel (Claude). Das direkte
  Umschalten hat Isor im Spiel bestätigt. Der Umschalter hing dabei noch
  nicht an den Knöpfen (`P_HUD` rief weiter `OpenForMine`), „nochmal
  klicken schließt" kam erst nach einem weiteren „Rebuild Mine Panel"
  dazu und ist dann ebenfalls bestätigt (V 0.0040).
  Gemessene Zeit seit 20:50 (Grindstone, bis 23:57, V 0.0035 bis
  V 0.0040): 3 h 07; am Tag 8 h 26 in drei Slices.
- 2027-01-01 — Klick auf Gebäude (P-A1; dieselbe Session, nach
  Mitternacht, V 0.0041). `SendBuildingSelector` ist jetzt
  `BuildingSelector` (Umbau Claude, Block für die Mine Isor). Auf Isors
  Einwand auch das Sende-Gebäude ins Spielfeld-Prefab gezogen
  (`Tool_SetUpRigBuildings`, einmal gelaufen); der erste Lauf brach ab,
  weil Claude das `Rig` ungeprüft im Prefab vermutet hatte. Im Solo
  bestätigt: eigene Mine und eigenes Sende-Gebäude öffnen ihr Panel,
  die Minen der anderen Felder nicht. Gemessene Zeit (Grindstone, ab
  00:29): 0 h 19.
- 2027-01-01 — HUD oben rechts gebaut (P-A1, geplant als V 0.0042).
  `HudValueView`, `IncomeClock` und `ResourcePanel` (vorher
  `ResourceHudUI`) hat Isor getippt, dazu `GetReadyMinerCount` und das
  Abbrechen per Rechtsklick durch vier Klassen; Claude: Gerüste, letzte
  Fassung der `IncomeClock`, das Ausräumen der `GameClock`, das Werkzeug
  `Tool_BuildResourceRow` (baut die Reihe und passt den Rahmen an).
  Drei alte Test-Einträge am `MineNetMessenger` sind weg.
  Im Solo bestätigt (Isor: „das funktioniert alles"). Im GameLog belegt:
  Kaufen, Abbrechen mit 50 Diamanten zurück, das Ablehnen ohne Miner im
  Bau, drei gekauft und drei abgebrochen. Nicht im Log zu sehen, weil
  dort keine Zeile steht: die Income-Auszahlung. Nicht geprüft: mit
  Gast, und das Match-Ende mit dem neuen HUD.
- 2027-01-01 — Testfenster `Tool_TestWindow` eingebaut (Agent auf Opus,
  rund 5 Minuten, kompiliert). Die Änderungs-Knöpfe sind noch nicht
  belegt: Im GameLog des Tests steht keine Zeile mit „Test:".
- 2027-01-01 — HUD unten gebaut (P-A1, noch nicht committet). Die
  Leiste hat fünf Slots auf einem Hintergrund: 1 Tiles, 2 Tower,
  3 Destroy, 4 Mine, 5 Send, alle aus `P_BarSlot`. Die Slot-Tasten hat
  Isor aus dem `BuildModeController` in die `BuildBarUI` umgezogen, dazu
  Slot4 und Slot5 in den Input-Actions und das Leuchten bei offenem
  Panel; Claude: Werkzeuge (`Tool_BuildBottomBar`,
  `Tool_ApplyPanelLook`), Gerüst, das Entfernen von Move. Im Solo
  bestätigt (Isor: „es hat alles funktioniert"). Oben links angefangen:
  Werkzeug und `PlayerPanel` stehen, die Zone ist noch nicht gebaut.
  Gemessene Zeit seit 14:20 (Grindstone, bis 18:13, oben rechts, unten
  und Anfang oben links): 3 h 53; am Tag bisher 4 h 12 in zwei Slices.
- 2027-01-01 — HUD oben links und oben Mitte (P-A1). Oben links ist
  committet (V 0.0043, zusammen mit der Leiste unten) und im Solo
  bestätigt: `PlayerPanel`, Zahnrad-Methode und der Umzug von
  `FindOwnLobbyPlayer` in den `LobbyPlayer` von Isor, Zone per Werkzeug
  von Claude. Oben Mitte ist gebaut, committet (V 0.0044) und
  **von Isor im Spiel bestätigt**; mit Gast ist sie ungeprüft:
  `WaveBoard`, das Zählen im `MonsterSpawner` und in `Monster` sowie die erste Hälfte des
  `WavePanel` (vorher `GameClockUI`) von Isor; Timer und Balken im
  `WavePanel` auf Isors Zuruf von Claude („mach du das kurz fertig").
  Das Testfenster meldet seine Test-Monster jetzt auch beim `WaveBoard`.
- 2027-01-01 — Kachel-Sperre während der Welle gebaut (V 0.0045). Beim
  Testen fiel Isor auf, dass sich Wege in der Welle noch bauen ließen;
  entschieden war die Regel seit dem 2026-10-17, eingebaut nie. Host-
  Abfragen, `IsPathLocked`, Vorschau und grauer Slot von Isor, Gerüst
  und Verdrahtung von Claude. Von Isor zweimal im Spiel bestätigt, auch
  der Balken bei durchgekommenen Monstern; das Log zeigt Ablehnungen und
  durchgekommene Monster ohne Fehler. Mit Gast ungeprüft. Rest: Der
  Abriss-Knopf im `TilePanel` bleibt in der Welle anklickbar, der Host
  lehnt dann ab.
  Gemessene Zeit seit 18:30 (Grindstone, bis 20:11, oben links, oben
  Mitte und Kachel-Sperre): 1 h 40; am Tag bisher 5 h 52 in drei Slices.
- 2027-01-02 — Turm-Umbau fertig (P-A1, Schritt 2, erster Teil; noch
  nicht committet). Neu: `TowerCatalog` mit fünf Steckbriefen,
  `TowerSpawner`, das Turm-Verzeichnis im `Rig` und `WorldLabelView`
  (Name über dem Turm, Platzhalter bis zu den echten Figuren, Isors
  Idee). Der `TowerNetMessenger` prüft, bucht und sagt nur noch an;
  ein ausgeschiedenes Feld räumt er mit einer Nachricht. Getippt von
  Isor: Katalog, Felder der Steckbriefe, `TowerSpawner`,
  `Rig`-Verzeichnis, Umbau des Messengers, Label-Zeilen. Claude:
  Gerüste, Umstellung von `BuildModeController` und `BuildOrderQueue`
  auf den Katalog, Prefabs und Testwerte der fünf Typen, drei
  Einmal-Werkzeuge.
  Im Solo von Isor bestätigt: Bauen, Abreißen mit Geld zurück, auf
  derselben Zelle neu bauen, Namen lesbar. Das GameLog zeigt keine
  Warnung, hat für gelungenes Bauen und Abreißen aber auch keine Zeile.
  Nicht geprüft: mit Gast, das Räumen eines ausgeschiedenen Feldes, und
  die vier Klassen, denn bauen lässt sich bisher nur der Villager.
  Einmal-Werkzeuge liegen ab heute im IsorBackup; im Projekt bleibt das
  Testfenster und jeweils das letzte (Isor).
  Gemessene Zeit (Grindstone, 12:47 bis 15:11): 2 h 24.
- 2027-01-02 — Türme: Ausbilden, Stufen und Verkaufen gebaut (P-A1,
  Schritt 2; V 0.0047, Verkaufen noch nicht committet). Der Host bildet
  einen Villager in eine der vier Klassen aus, jede Klasse hat fünf
  Stufen als Tabelle im Steckbrief (Testwerte), Verkaufen gibt 70 %
  vom ganzen Turmwert. `GetRig` heißt jetzt überall `TryGetRig`, dazu
  `TryGetTower`, `TryGetLevelData` und `TryGetDefinition` (Isor).
  Getippt von Isor: die Anfragen an den Host, `TowerLevelData`,
  `SetLevel`, `GetTotalCost`; Claude: Gerüste, Werte, die Umstellung auf
  TryGet und die Test-Knöpfe. Im Solo von Isor bestätigt und im GameLog
  belegt: alle vier Klassen, Stufe 2 bis 5, Ablehnung nach Stufe 5,
  fünf Verkäufe mit richtigem Betrag. Mit Gast ungeprüft.
  Gemessene Zeit (Grindstone, 15:13 bis 17:35): 2 h 22; am Tag bisher
  4 h 46 in zwei Slices.
- 2027-01-02 — Turm-Panel begonnen: Claude hat das Gerüst geschrieben
  (`TowerPanel`, `TowerClassCard`, Event `TowerChanged`, `GetRefund`)
  und ein Werkzeug, das das Panel ins HUD baut. 13 TODOs für Isor sind
  offen. Es kompiliert; das Werkzeug ist nicht gelaufen, im Spiel ist
  nichts davon geprüft, und bis dahin öffnet der Klick auf einen Turm
  kein brauchbares Panel.
- 2027-01-02 — Turm-Panel fertig und der Turm-Teil abgeschlossen (P-A1,
  Schritt 2; V 0.0048). Villager-Ansicht mit vier Klassen-Karten und
  Train, Klassen-Ansicht mit Upgrade, drei Skill-Slots und Vorschau der
  nächsten Stufe, Sell in beiden. Dazu die Turm-Befunde A2, M7, L5 und
  L6 aus dem Gutachten, die Zielwahl vor jedem Schuss und der
  Rechtsklick zum Weglegen. N9 war durch den Umbau schon weg.
  Getippt von Isor: `TowerClassCard`, die Panel-Methoden, der Slow-Text,
  `GetSkills`, die Prüfungen in Vorschau und Zielsuche; Claude: Gerüste,
  das Bau-Werkzeug, Anzeige, Skill-Anzeige im Panel, Stapelregel,
  Zielwahl. Von Isor im Solo bestätigt, GameLog ohne Warnung. Mit Gast
  ungeprüft. Bilder von Türmen und Skills fehlen.
  Gemessene Zeit (Grindstone, ab 18:07): 2 h 04; am Tag 6 h 50 in drei
  Slices.
- 2027-01-02 — Monster-Umbau fertig (P-A1; V 0.0049 und V 0.0050). 16
  Monster mit Namen, Beschreibung, eigenen Werten und eigenem Prefab,
  Name über dem Monster, `MonsterCatalog` und `MonsterNetMessenger`,
  Startwerte 20 Leben und 300 Gold, Datenblätter nach Art in Ordner
  sortiert. Getippt von Isor: Prefab-Feld und Spawner-Umstellung, 14 von
  15 TODOs des Umbaus; Claude: Werte, Texte, Gerüste, Prefabs per
  Werkzeug, Korrekturen nach der Durchsicht, Testfenster.
  Der erste Lauf des Prefab-Werkzeugs gab allen 16 Prefabs nur zwei
  Netzwerk-Kennungen; beim Nachprüfen der Dateien gefunden und behoben,
  bevor damit gespielt wurde.
  Von Isor im Solo bestätigt, GameLog ohne Warnung. Im Kampf gesehen
  wurden nur wenige Typen. Mit Gast ungeprüft.
  Gemessene Zeit (Grindstone, ab 20:12, mit der Kommentar-Durchsicht):
  1 h 52; am Tag 8 h 43 in vier Blöcken.
- 2027-01-02 — Kommentar-Durchsicht über alle 105 Skripte (V 0.0051,
  Auftrag Isor: Kommentare stimmen nach den Umbauten nicht mehr, und
  zwischen den Zeilen stehen zu viele). Vier Agenten lasen, Claude prüfte
  die Vorschläge und baute sie ein: 314 Änderungen in 76 Dateien, 69
  davon falsche oder fehlende Angaben. Zwischenkommentare von 352 auf
  129 Zeilen. Dazu falsche Tooltips. Keine Codezeile geändert, kompiliert
  fehlerfrei. Im Spiel nicht geprüft.
