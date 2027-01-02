# _HARNESS_Pathmakers_Gutachten_2027-01-01.md — Zweites neutrales Gutachten Pathmakers TD

Ownership: Nur die Befunde des neutralen Gutachtens vom 2027-01-01 über
den Code von Pathmakers TD. Temporäre Befundliste, bis jeder Punkt
entschieden ist. Ein Befund ist eine Beobachtung, kein Auftrag.
Format: Kürzel (K kritisch, M mittel, L leicht, A Architektur), Stelle,
Stand, Folge, Vorschlag, Aufwand.

**Herkunft:** Ein frischer Agent (Opus) mit dem Blick eines Senior Game
Programmers. Nur lesend.

**Gegengeprüft von Claude am Code:** K1 (`StartSolo` stellt den Transport
nicht zurück), K2 (auf dem Gast hört in der GameWorld niemand auf den
Abbruch), M7 und der Archer-Schaden in M2. Die übrigen Befunde sind nicht
gegengeprüft. Gespielt wurde keiner.

Sicht: Senior Game Programmer mit Unity-Erfahrung, neutral.
Code-Stand: Commit 479cc62 (V 0.0045). Arbeitsbaum sauber.
Alle Pfade sind relativ zu `Assets\Scripts`, wenn nichts anderes dasteht.

**So wurde geprüft**

- Alle 95 Skripte unter `Assets\Scripts` wurden ganz gelesen.
- Die Werte und Verweise der Szene GameWorld und der wichtigsten Prefabs wurden aus den Dateien gelesen.
- Der Code wurde kompiliert: 0 Fehler, 0 Warnungen. Das ist kein Spiel-Build.
- Bei Netzwerk-Fragen wurde der Quelltext der Pakete gelesen (NGO 2.13.3, Multiplayer Services 2.4.1).
- Das Spiel wurde **nicht gestartet**. Kein Befund ist live nachgespielt.
- Erst danach kam der Abgleich mit den alten Listen.

**Wörter an den Befunden**

- *belegt*: am Quelltext Schritt für Schritt nachgelesen.
- *Verdacht*: gut begründet, braucht aber einen Test.
- *neu*: steht in keiner der Listen.
- *bekannt*: steht schon in einer Liste oder in der ROADMAP.
- *bewusst*: es gibt einen Eintrag in DECISIONS.

---

## 1. Gesamturteil

Der Code ist für ein Projekt im 3. Semester deutlich überdurchschnittlich. Die Grundidee "Host prüft, alle zeigen an" ist richtig und fast überall durchgehalten. Die Aufteilung in Board, NetMessenger, Clock, Panel und View ist klar und gut erklärbar.

Der Spielkern ist stabil gebaut. Im normalen Ablauf einer Partie wurde **kein** kritischer Fehler gefunden.

Die Schwäche liegt an den Rändern der Partie: Sitzung, Verlassen, Verbindungsverlust und Rückweg ins Menü. Dort liegen beide kritischen Befunde. Beide sind klein zu beheben, zusammen grob ein bis anderthalb Stunden plus Test.

---

## 2. Was gut ist

1. **Der Host vertraut keinem Gast.** Keine Anfrage schickt eine `rigId` mit. Der Host liest den Absender selbst aus und sucht den Sitz: `PlayerSeatBoard.TryGetActiveRigId` (`Networking\PlayerSeatBoard.cs:177`), benutzt in `BuildGridNetMessenger.cs:93` und `:137`, `TowerNetMessenger.cs:92` und `:149`, `MineNetMessenger.cs` ab `:45`, `MonsterSpawner.cs:139`. Viele fertige Spiele machen das schlechter.
2. **Bezahlt wird immer zuletzt.** Erst alle Prüfungen, dann `TryPay...`. So geht kein Gold verloren, wenn etwas abgelehnt wird (`TowerNetMessenger.cs:125`).
3. **Zeit läuft über Zeitstempel.** `GameClock`, `IncomeClock` und `MineClock` speichern "fertig um", nicht "noch 7, 6, 5". Das ist genau und kostet kaum Netzwerk.
4. **Die Miner kosten keine Bandbreite.** `MinerView.cs:52` rechnet die Position auf jedem Rechner aus der Serverzeit aus. Das ist die eleganteste Stelle im Projekt.
5. **Daten liegen in ScriptableObjects.** Ein neues Monster ist nur ein neues Asset. Angriffe sind austauschbare Strategien ohne eigenen Zustand. Statuseffekte trennen Datenblatt und laufende Instanz.
6. **Die Wegsuche ist sparsam.** Das Distanzfeld wird nur neu gerechnet, wenn sich das Grid geändert hat (`PathConnectivity.cs:97`, `BuildGrid.ChangeCount`).
7. **Ein Monster verlässt das Spiel genau einmal.** `Monster.cs:257` bis `:301` setzt zuerst `MonsterState.Gone`. Zwei Treffer im selben Frame zahlen nicht doppelt.
8. **Das normale Partie-Ende ist sauber.** `MatchExit` merkt das Ereignis nur vor und handelt im nächsten `Update`. Der Host geht zuletzt (`MatchExit.cs:95` bis `:115`).
9. **Events werden wieder abgemeldet.** Das ist durchgehend so. Viele Unity-Projekte haben genau hier Fehler.
10. **Das HUD ist in eigene Sub-Canvases geteilt.** `HudValueView` schreibt nur, wenn sich der Wert ändert.
11. **`GameLog` funktioniert auch im Build.** Für Tests mit fremden Leuten ist das sehr viel wert.
12. **`ISessionService` ist eine gute Naht.** Ein späterer Wechsel auf Steam betrifft damit vor allem eine Klasse.

---

## 3. Architektur

### Wie sie gebaut ist

- Ein Spieler klickt. Der Client prüft vor und schickt eine Anfrage.
- Der NetMessenger auf dem Host prüft Sitz, Regel und Geld.
- Zahlen schreibt der Host in ein Board. Das Board verteilt sie an alle.
- Kacheln und Türme meldet der Host als Ereignis (`Announce...Rpc`). Jeder Rechner baut sie selbst auf.
- Panels und Views hören auf die Boards.

Das ist die richtige Architektur für dieses Spiel. Ein Senior würde sie nicht umbauen.

### Wo sie Spannung hat

**A1. Der Turm-Weg kennt nur einen Typ.** (bekannt: B4, P12, ROADMAP "Schritt 2")
Das ist kein Fehler, der Katalog kommt als Nächstes. Diese Stellen müssen alle mitziehen:

| Stelle | Was dort hängt |
|---|---|
| `TowerNetMessenger.cs:60`, `:63`, `:66` | Felder für Datenblatt und Prefab |
| `TowerNetMessenger.cs:125` | Preis |
| `TowerNetMessenger.cs:143` und `:144` | Prefab und `Initialize` |
| `TowerNetMessenger.cs:189` | Erstattung, rechnet immer mit dem Archer-Preis |
| `BuildModeController.cs:78`, `:412`, `:414`, `:443`, `:450` | Vorprüfung und Vorschau, zweites eigenes Feld |
| `BuildOrderQueue.cs:153` und `BuildOrder` | Vorschau und Auftrag ohne Typ-Nummer |
| beide Turm-RPCs | tragen keine Typ-Nummer |

Rat: Eine Liste als eigenes Asset (`TowerCatalog`) mit fester Reihenfolge. Die Nummer ist der Platz in der Liste. Das beantwortet auch die offene Frage aus der ROADMAP, wo die Liste liegen soll. Ein eigenes Asset ist besser als ein Feld am Messenger, weil HUD, Vorschau und Host dieselbe Liste brauchen. Das Prefab gehört ins Datenblatt, dort liegt schon die Vorschau. Den gezahlten Gesamtwert merkt sich jeder Turm auf dem Host, dann stimmen auch Stufen und Sell.

**A2. Stapel von Effekten gehen nach der Klasse, nicht nach dem Asset.** (bekannt: B12)
`Monster.cs:236` vergleicht `GetType()`. Sobald Turm-Stufen verschiedene Slow-Assets haben, teilen sie sich einen Stapel. Es gilt dann die Grenze des Assets, das gerade ankommt. Vor den Stufen entscheiden, ob das so gewollt ist.

**A3. `Monster` bucht selbst.** (bekannt: P2, Alpha-Prüfliste Punkt 5)
`InitializeMonster` hat inzwischen **zehn** Parameter (`Monster.cs:111`), am 30.12. waren es neun. Das zeigt den Trend. Vor der Alpha liegen lassen. Danach: Das Monster meldet nur "getötet" oder "durchgekommen", eine Stelle auf dem Host bucht.

**A4. `BuildModeController` ist die größte Klasse.** (bekannt: P1, Prüfliste Punkt 6)
628 Zeilen mit drei Werkzeugen, Vorschau, Vorprüfung und Panel-Klick. Keine Gott-Klasse, aber die nächste, die zu groß wird. Für den Katalog nicht zerlegen, nur den Typ durchreichen.

**A5. Viele Klassen zählen die Sitze selbst.** (bekannt: P4, Prüfliste Punkt 2)
Im Bericht vom 30.12. waren es sechs. Heute sind es mit `WaveBoard.cs:75` und `MineBoard.cs:120` **acht**. Es funktioniert, weil alle im selben Moment spawnen. Ein gemeinsamer Wert an `PlayerSeatBoard` wäre nach der Alpha eine gute, kleine Aufräumarbeit.

**A6. Drei Wege zur selben Klasse.** (bekannt: B10, P9)
Inspector-Feld, `Instance` und Szenen-Suche sind gemischt, zum Beispiel in `MatchReferee.cs:213` bis `:216` und `MatchExit.cs:124` bis `:133`. Das ist eine Frage der Klarheit, kein Fehler. In einer Verteidigung könnte danach gefragt werden. Eine klare Regel reicht als Antwort: Gleiches Objekt oder gleiche Szene heißt Inspector-Feld, aus einem Prefab heraus heißt `Instance`.

---

## 4. Unity-Handwerk

| Thema | Urteil |
|---|---|
| ScriptableObjects | Sehr gut. Klare Trennung von Daten und Laufzeit. |
| Inspector-Verdrahtung | Gut. Alle HUD-Felder in der Szene sind gesetzt. Nur `_picture` und `_defaultPicture` an den Minen-Karten sind leer, weil die Bilder fehlen. |
| Lebenszyklus | Gut verstanden. Ereignis merken, im `Update` handeln ist die richtige Technik. |
| Statische Felder | In Ordnung. Domain Reload ist an, `ActiveUiMode` wird vor dem Szenenwechsel geräumt. |
| Coroutines | Sparsam und richtig benutzt. |
| Physik und Layer | In Ordnung. Türme fragen mit `OverlapSphere` und Layer-Maske. |
| Collider auf Monstern | Monster haben einen Collider, aber keinen Rigidbody. Unity empfiehlt für bewegte Collider einen kinematischen Rigidbody. Bei eurer Größe ist das nicht spürbar (Einschätzung). |
| uGUI | Gut. Sub-Canvases je Zone, Raycast Target bei 39 von 89 Grafiken an. |
| Materialien | Meist sauber. `ClickMarker` und `Monster` räumen ihre Kopien weg, `TileView` nicht (L9). |
| Garbage je Frame | Klein. `WavePanel` baut kleine Strings, Türme ohne Ziel legen je Frame ein Array an. Nicht gemessen, geschätzt unkritisch. |
| Instantiate und Destroy | Für diese Menge richtig. Pooling lohnt sich jetzt nicht. Die ROADMAP (P-O1) sagt zu Recht "zuerst messen". |
| Werte ohne Code ändern | Sehr gut. Fast alles steht im Inspector oder in Assets. |
| Kommentare | Sehr viele: 4637 Kommentarzeilen auf 6327 Codezeilen. Einige stimmen nicht mehr (L17). Weniger wäre besser. |

**Netzwerk mit vielen Monstern (Schätzung, nicht gemessen)**

- Jedes Monster hat ein `NetworkTransform`. Es schickt Position, Drehung und Größe, 30 Mal je Sekunde.
- Gerechnet mit etwa 20 Byte je Nachricht: 100 Monster sind rund 60 KB/s je Gast. Das ist unkritisch.
- 240 Monster sind rund 140 KB/s je Gast. Mit drei Gästen sendet der Host dann rund 3,5 Mbit/s. Das kann bei schwachem Upload ruckeln.
- Ein billiger Hebel ohne Code liegt im Prefab `P_Monster_Grunt`: Sync für Drehung, Größe und die Höhe ausschalten. Das sind fünf Minuten. Achtung: Drehung wieder an, wenn Monster später in Laufrichtung schauen.
- Der große Hebel wäre: Weg und Startzeit schicken, Position selbst rechnen, wie beim Miner. Das ist etwas für nach der Alpha, der Slow macht es schwieriger.

**Spielgefühl**

- Der Hinlauf der Figur versteckt die Netz-Verzögerung beim Bauen. Das ist klug gelöst.
- Lehnt der Host etwas ab, erfährt der Spieler nichts (M7). Das ist beim Gefühl die größte Lücke.

---

## 5. Kritische Befunde

### K1. "Play Alone" nach einem Online-Match bricht ab

- **Stelle:** `Networking\RelaySessionService.cs:66`, `StartSolo`
- **Stand:** neu. Belegt am Quelltext beider Pakete, nicht live gespielt.
- **Lage:** `StartSolo` ruft nur `StartHost()`. Der `UnityTransport` steht nach einem Online-Match aber noch auf "Relay" und hält die alten Relay-Daten. Nichts im Projekt und nichts im Paket stellt ihn zurück. Nur `SetConnectionData` würde das tun.
- **Folge:** Ist die alte Relay-Reservierung abgelaufen, meldet der Transport einen Fehler und NGO fährt herunter. Die GameWorld lädt, aber nichts läuft. Erst ein Neustart des Spiels hilft. Kurz nach dem Match kann es noch gut gehen, deshalb wirkt der Fehler zufällig.
- **Vorschlag:** In `StartSolo` vor `StartHost()`:

```csharp
// A relay match leaves the transport in relay mode - solo needs the local one.
UnityTransport transport = NetworkManager.Singleton.GetComponent<UnityTransport>();
transport.SetConnectionData("127.0.0.1", 7777);
```

- **Aufwand:** 10 Minuten.
- **Test:** Online-Match spielen, zurück ins Menü, eine Minute warten, "Play Alone". Dauert etwa 3 Minuten.

### K2. Geht der Host, hängen alle Gäste ohne Meldung

- **Stelle:** `HUD\IngameMenuPanelUI.cs:86`, `HUD\DefeatPanel.cs:90`, `GameFlow\MatchExit.cs:81` bis `:88` und `:129` bis `:131`
- **Stand:** bekannt (Prüfbericht F5, Alpha-Prüfliste Punkt 1). Als Kante bewusst akzeptiert: DECISIONS 2026-12-04 und 2026-12-29. Zwei Teile sind **neu**: der Weg über das `DefeatPanel` und die falsche Endtafel bei den Gästen. Belegt am Code.
- **Lage:** Der Host kann jederzeit "Quit" drücken. In der GameWorld hört auf dem Gast niemand auf den Verbindungsverlust. `SessionEnded` hat nur `MainMenuController` als Hörer, und der ist dann weg.
- **Warum das jetzt schwerer wiegt als bei der Entscheidung:** Seit dem 29.12. gibt es das `DefeatPanel`. Scheidet bei drei oder vier Spielern der **Host** zuerst aus, bietet ihm das Spiel selbst "Quit Game" an. Drückt er das, ist die Partie für alle anderen kaputt. Das ist kein seltener Fall mehr.
- **Folge:** Beim Gast bleibt das HUD stehen, Monster und Figur sind weg. Nur Escape und "Quit" führen raus. Dann zeigt die Endszene "No match data." oder sogar **die Tafel des vorigen Matches**, weil `MatchSnapshot` nicht geleert wird (F4). Stürzt der Host ab, merkt der Gast es erst nach 30 Sekunden.
- **Vorschlag:**
  1. `MatchExit` hört auf dem Gast auf den Verbindungsverlust und lädt die Endszene oder das Menü mit dem Satz "Host left the match".
  2. `MatchSnapshot` vor jedem Versuch leeren.
  3. Im `DefeatPanel` beim Host den Quit-Knopf ausblenden oder warnen: "This ends the match for everyone."
- **Aufwand:** 30 bis 60 Minuten plus Test mit zwei Instanzen.
- **Meine Meinung zur Entscheidung:** Für die Alpha-Abgabe war "akzeptiert" vertretbar. Für einen Build an fremde Tester halte ich es für falsch. Punkt 3 kostet nur Minuten und fängt den häufigsten Fall ab.

---

## 6. Mittlere Befunde

### M1. Die erste Bauphase ist zu kurz, die Uhr wartet auf niemanden

- **Stelle:** `GameState\GameClock.cs:49` bis `:54`
- **Stand:** bekannt (ROADMAP P-A1, "Zum Lade-Timeout dazu", im Solo gemessen). Neu ist der Teil für Gäste.
- **Lage:** Die Uhr startet beim Spawn auf dem Host. Im Solo blieben laut eurer Messung 4 statt 10 Sekunden. Gäste laden erst nach dem Host und der Ladebalken braucht mindestens 2 Sekunden. Sie haben also noch weniger.
- **Folge:** In Runde 1 haben Gäste kaum Bauzeit. Im Test wirkt das unfair oder kaputt. Dazu ein Verdacht: Lädt ein Gast länger als 10 Sekunden (`SpawnTimeout`), können Bau-Nachrichten verloren gehen. Sein Feld wäre dann anders als beim Host.
- **Vorschlag:** Die Uhren erst starten, wenn alle geladen haben. NGO meldet das mit `SceneManager.OnLoadEventCompleted`. Schnelle Notlösung bis dahin: Runde 1 bekommt eine eigene, längere Bauzeit im Inspector, zum Beispiel 30 Sekunden.
- **Aufwand:** richtig 1 bis 2 Stunden, Notlösung 10 Minuten.

### M2. Testwerte stehen noch in der Szene

- **Stelle:** Szene `GameWorld`, Objekt `GameNetwork`, und `SO_Tower_VillageArcher`
- **Stand:** bekannt für Startleben 3, Startgold 1000 und Nachfüllen 3 Sekunden (Prüfliste 4d, ROADMAP). **Neu:** Der Archer hat Schaden **1**.
- **Lage:** Monster 1 hat 30 Leben. Ein Archer mit 1 Schaden je Sekunde braucht dafür 30 Sekunden. Ein Boss mit 5000 Leben ist so kaum zu schaffen. Alle Monster laufen mit Tempo 2. Ob der Schaden Absicht ist, steht in keiner gelesenen Stelle.
- **Folge:** Die Tester bewerten ein Spiel, das so nicht gemeint ist. Der Fragebogen wird wertlos.
- **Vorschlag:** Eine kleine Liste "Werte für den Build" anlegen und kurz vor dem Build abhaken.
- **Aufwand:** 30 Minuten plus eine Proberunde.
- **Antwort von Isor (2027-01-01):** Alles nur Testwerte, auch der Archer-Schaden 1. Echte Werte gibt es noch nicht, sie entstehen in der Monster-Runde.

### M3. Nachzügler kommen in ein laufendes Match

- **Stelle:** `GameFlow\MainMenuController.cs:199`, `StartNetworkGame`
- **Stand:** bekannt (F13, Prüfliste 4a). Dort war offen, ob der Dienst den Beitritt noch erlaubt. **Neu:** Ja, er erlaubt ihn, weil die Sitzung nie gesperrt wird. Belegt am Code.
- **Folge:** Wer abgestürzt ist und den Code noch einmal eingibt, landet ohne Sitz im Match. Keine Figur, kein Feld, Leben zeigen -1. Bei Testern passiert das sicher.
- **Vorschlag:** Beim Start die Sitzung sperren: `IsLocked = true` am Host und speichern. Der Beitritt schlägt dann mit einer Meldung fehl. Das gehört als Methode `LockSession` in `ISessionService`.
- **Aufwand:** 20 bis 30 Minuten.

### M4. Der Host verlässt die Online-Sitzung nie richtig

- **Stelle:** `GameFlow\MatchExit.cs:87`
- **Stand:** bekannt (F8, S7, Prüfliste Punkt 3). Die offene Frage dort ist jetzt beantwortet: Ein **zweites "Create World" funktioniert trotzdem**. Jede neue Sitzung bekommt eine eigene Kennung (am Paket-Quelltext geprüft).
- **Lage:** `MatchExit` ruft nur `NetworkManager.Shutdown()`. `LeaveAsync` läuft beim Host nur über "Back" in der Lobby. Das Paket warnt selbst vor diesem Weg.
- **Folge:** Die alte Lobby lebt weiter, bis das Spiel geschlossen wird. Der alte Code sieht gültig aus, führt aber ins Leere.
- **Vorschlag:** `RelaySessionService` an das Objekt hängen, das auch den `NetworkManager` trägt. Menü und `MatchExit` rufen dann beide `Leave`. Nicht kritisch, also in Ruhe nach der Alpha.
- **Aufwand:** 1 bis 2 Stunden.

### M5. Ausgeschiedene Spieler verdienen weiter

- **Stelle:** `GameState\ResourceBoard.cs:171` (`PayIncomeTick`), `Mine\MineClock.cs:89` (`Deliver`) und `:79` (`FinishMiner`)
- **Stand:** bekannt (F9, ROADMAP "Beim Anfassen mitnehmen"). Der Kachel-Kauf ist seitdem behoben. **Neu:** Die Miner-Figuren laufen nach dem Abbau des Feldes weiter. Belegt am Code.
- **Folge:** Die Endszene zeigt bei früh Ausgeschiedenen zu viel Gold und zu viel "Earned". Zwei Kommentare versprechen das Gegenteil (`BuildGridNetMessenger.cs:241`, `TowerNetMessenger.cs:195`).
- **Vorschlag:** In beiden Schleifen den Sitz prüfen und ausgeschiedene überspringen. In `TearDownRig` (`MatchReferee.cs:204`) auch die Miner entfernen.
- **Aufwand:** 20 bis 30 Minuten.

### M6. Die Naht für Boss-Fähigkeiten wird zu früh gerufen

- **Stelle:** `Monsters\Monster.cs:133`, gerufen aus `MonsterSpawner.cs:287` bis `:289`
- **Stand:** neu. Belegt. Noch kein aktiver Fehler, weil es noch keine Skills gibt.
- **Lage:** `SpecialSkill.OnSpawn(this)` läuft **vor** `NetworkObject.Spawn()`. In diesem Moment ist `IsServer` am Monster noch `false`. Ruft ein Skill dort `ApplyStatusEffect`, kehrt die Methode sofort zurück. RPCs gehen dort auch nicht.
- **Folge:** Der erste Boss-Skill tut einfach nichts, ohne Fehlermeldung. Die Suche danach kostet leicht einen Abend.
- **Vorschlag:** Den Aufruf ans Ende von `OnNetworkSpawn` schieben, mit `if (IsServer)`. Dazu ein zweiter Punkt: `MonsterSkill` ist ein gemeinsames Asset. Zeiten und Zähler dürfen nicht darin stehen, sonst teilen sich alle Bosse einen Zähler. Nehmt dasselbe Muster wie bei den Statuseffekten, also Datenblatt baut Instanz.
- **Aufwand:** Verschieben 5 Minuten. Das Muster 1 Stunde, wenn die Skills kommen.

### M7. Der Host lehnt still ab, die Turm-Vorschau ist trotzdem gültig

- **Stelle:** `Building\BuildModeController.cs:414` gegen `Towers\TowerNetMessenger.cs:118`
- **Stand:** bekannt als Aufgabe der KI-Spielwiese (ROADMAP KI6). Für das Original steht es in keiner Liste. Die Regel selbst ist bewusst (DECISIONS, "Türme werden nur platziert, solange der eigene Weg gültig ist"). Belegt am Code.
- **Lage:** Die Vorschau prüft Zelle und Gold, aber nicht den Weg. Der Host prüft den Weg und lehnt ab. Der Grund steht nur im GameLog. Als einzigen Hinweis färben sich die Kacheln, wenn der Weg kaputt ist.
- **Folge:** Die Figur läuft hin und nichts passiert. Tester melden das als Fehler. Dasselbe gilt für Bauaufträge, die in den Start der Welle hineinlaufen.
- **Vorschlag:** In Zeile 414 zusätzlich `IsPathValid()` fragen. Das ist eine Zeile, weil `PathConnectivity` auf jedem Rechner rechnet. Später eine kurze Textzeile im HUD mit dem Grund.
- **Aufwand:** 15 Minuten für die Vorschau, 1 bis 2 Stunden für die Textzeile.

---

## 7. Leichte Befunde

| Nr. | Stelle | Befund | Stand |
|---|---|---|---|
| L1 | `RelaySessionService.cs:197`, `:232`, dazu `MainMenuController`, `SceneLoader`, `LoadingScreenController` | Fehler stehen hinter `#if UNITY_EDITOR`. Im Tester-Build fehlt jede Spur. Auf `GameLog` umstellen, 30 Minuten. | bekannt (B16), belegt |
| L2 | `BuildOrderQueue.cs` | Die Vorschau-Kacheln wartender Aufträge bleiben stehen, wenn die Figur entfernt wird. Ab 3 Spielern sichtbar. In `OnNetworkDespawn` aufräumen, 10 Minuten. | neu, belegt |
| L3 | `Monster.cs:114` | NetworkVariable wird vor dem Spawn geschrieben. Das klappt, NGO schreibt aber je Monster eine Warnung ins Player.log. Unschön bei der Fehlersuche. | neu, belegt |
| L4 | `Monster.cs:181` bis `:190` | Am Wegpunkt verfällt der Rest der Strecke. Bei wenig Bildern je Sekunde laufen Monster etwa 1 bis 2,5 Prozent langsamer (Schätzung). | neu, belegt |
| L5 | `TowerBase.cs:160` | Die Zielsuche kann ein Monster nehmen, das in diesem Frame schon gestorben ist. Ein Schuss verpufft. | neu, belegt |
| L6 | `TowerBase.cs:110` bis `:116` | Türme ohne Ziel suchen jeden Frame statt im Takt und legen dabei je ein Array an. Bei etwa 120 Türmen geschätzt unkritisch. | NonAlloc bekannt (P-D1), Suche je Frame neu |
| L7 | `LoadingScreenController.cs:75`, `P_NetworkManager` | Nach jedem Rückweg ins Menü bleiben ein zweiter `LoadingCanvas` und ein zweiter `NetworkManager` im Speicher. Der zweite `NetworkManager` stört nicht, er wird nicht Singleton. | bekannt (F3, H12, Prüfliste 4c und 4d), jetzt belegt |
| L8 | `MainMenuController.cs:278`, `:330` | Solo zeigt keinen Ladebildschirm. Ein Fehler beim Solo-Start landet in einem unsichtbaren Feld. | Fehlertext bekannt (F6), Ladebildschirm neu |
| L9 | `TileView.cs:72`, `:91`, `:104` | Material-Kopien der Kacheln werden nicht weggeräumt. Kleiner Speicher-Rest je Partie. | bekannt (F7, B19) |
| L10 | `UI\GameSettings.cs:34` | Der Regler für Maus-Empfindlichkeit hat keine Wirkung. Vor dem Build ausblenden. | bekannt (F12, B17) |
| L11 | `HostOptionsPanel.cs:66`, `LobbyPlayer` | Der Welt-Name wird nie gezeigt. Das Ready-Zeichen hat keine Wirkung auf den Start. | Welt-Name bekannt (B17), Ready neu |
| L12 | `GameSettings.cs`, `Awake` | Lautstärke wird in `Awake` gesetzt. Unity übernimmt Mixer-Werte dort oft nicht. Erst mit dem Audio prüfen. | bekannt (F12), Verdacht |
| L13 | `GameLog.cs:192` | Jede Zeile öffnet und schreibt die Datei sofort. Beim Abbau eines Feldes sind das viele Zeilen in einem Frame, ein kurzer Ruckler ist möglich. | neu, Verdacht |
| L14 | `PlayerMotor.WarpToSpawnRpc` | Der RPC hat keine Einschränkung, wer ihn rufen darf. Unter Freunden ohne Folge. | neu, belegt |
| L15 | `BuildModeController.cs` (Kachel-Werkzeug) | Beim schnellen Ziehen werden Zellen übersprungen. Ob das stört, zeigt der Test. | neu, belegt |
| L16 | `BuildModeController.cs:353`, `:358` | `TowerNetMessenger.Instance` wird ungeprüft benutzt. Heute ohne Folge. | bekannt (F14) |
| L17 | `LoadingScreenController.cs:71`, `SeatState.cs:12`, `ResourceBoard.cs:168`, `Monster.cs:131` und weitere | Kommentare stimmen nicht mehr. Der in `SeatState` behauptet das Gegenteil vom Code. Vor der Abgabe richten, weil der Code bewertet wird. | größtenteils bekannt (N8, N13), `ResourceBoard` neu |
| L18 | `MainMenuController.cs:222`, `BuildGridNetMessenger.cs:264` und `:277`, `WaveBoard.cs:20` | Toter Code: `StartGame` ohne Aufrufer, ungenutzter Parameter `senderClientId`, überflüssiges `using static`. | bekannt (B17), `WaveBoard` neu |
| L19 | Szene `GameWorld` | Leeres Objekt `MonsterSpawner`. Der `PathTileGhost` in der Szene trägt `BuildGhost` doppelt (gefunden: zwei Einträge in der Szenen-Datei). `Rig` hängt weiter nur in der Szene am Prefab. | bekannt (H4, H6, H7) |

Zusammen sind das **19 leichte Befunde**.

---

## 8. Vergleich mit den alten Listen

**Seit dem 27.12. behoben und hier bestätigt**

- B1: Monster zahlt nicht mehr doppelt.
- B2: Der Rollback überschreibt keinen Turm mehr.
- B5: Abriss prüft jetzt "Kachel" statt "belegt".
- B6: Höchstens vier Spieler.
- B15: `ResourceBoard` hat einen Helfer `TryGetRow`.
- F1: `TowerBase` bindet keinen Editor-Namensraum mehr ein. Die Assembly kompiliert. Der einzige verbliebene Treffer ist `Tools\Tool_MapLayout.cs:21`, und der ist richtig mit `#if UNITY_EDITOR` geschützt. **Ein echter Spiel-Build steht trotzdem aus.**
- F11 und P6: Die eigene `rigId` wird nicht mehr in `Start` geraten.
- P7: Alle Anfragen prüfen den Sitz an einer Stelle.
- N1: `MatchSetup` heißt jetzt `PlayerSeatBoard`.
- H1 und H2: Die neuen HUD-Zonen sind da.

**Noch offen und weiter richtig:** B4, B10, B11, B12, F3, F4, F5, F7, F8, F9, F12, F13, F14, P2, P4, P9, S7.

**Bekannte Punkte, die ich anders gewichte**

- F5 (Host geht): schwerer, siehe K2.
- F8 (Sitzung nicht verlassen): leichter. Das zweite Match geht.
- F4 (alte Endtafel): schwerer, weil sie bei K2 wirklich auftritt.
- H10 (viele Komponenten an `GameNetwork`): kein Problem. Die Aufteilung bringt vor der Alpha nichts und birgt ein Risiko bei der Spawn-Reihenfolge.

**Was ganz neu ist:** K1, M6, der Archer-Schaden in M2, der `DefeatPanel`-Weg in K2 sowie L2, L3, L4, L5, L13, L14 und L15.

---

## 9. Vor dem Tester-Build am 03.01.

In dieser Reihenfolge. Zusammen etwa 3 bis 4 Stunden ohne den Spieltest.

1. **Sofort einen Probe-Build machen.** Nicht erst am Sonntagabend. Der letzte Build in `C:\IsorBackup\02_Projekte\PathmakersTD\Builds` ist V0.0.005 vom 27.11.2026. Seitdem sind fünf Wochen Code dazugekommen. (15 Minuten)
2. **K1** beheben und testen. (15 Minuten)
3. **K2** beheben: Gast merkt den Abgang, Snapshot leeren, Warnung im `DefeatPanel`. (bis 1 Stunde)
4. **M3** Sitzung beim Start sperren. (30 Minuten)
5. **M1** mindestens die Notlösung: längere erste Bauphase. (10 Minuten)
6. **M7** Weg-Prüfung in die Turm-Vorschau. (15 Minuten)
7. **L1** Menü- und Sitzungsfehler in den `GameLog`. Ohne das könnt ihr Tester-Probleme nicht nachsehen. (30 Minuten)
8. **M2** Werte für den Build setzen. (30 Minuten)
9. **L10** wirkungslosen Maus-Regler ausblenden. (5 Minuten)

**Was im Test zu zweit unbedingt dran sollte**

- Der Gast sieht von Anfang an richtige Werte für Leben, Gold und Runde. Hier bleibt ein Verdacht: Kommen die Zahlen beim Gast an, bevor das HUD zuhört, zeigt es bis zur nächsten Änderung einen Startwert.
- Host geht mitten im Match.
- Online-Match, Menü, dann "Play Alone".
- Zweimal hintereinander hosten.
- Mit drei Instanzen: Der Host scheidet zuerst aus.

---

## 10. Was warten kann

**Vor der Abgabe am 08.01., wenn Zeit ist**

- M5 (ausgeschiedene Spieler verdienen), L2 (stehende Vorschau), L17 und L18 (Kommentare und toter Code). Die letzten beiden sieht jemand, der den Code bewertet, sofort.
- M6, sobald der erste Boss-Skill gebaut wird. Dann zuerst.

**Bewusst liegen lassen bis nach der Alpha**

- Umbau von `Monster`, `BuildModeController` und der Sitzzahl (A3, A4, A5).
- M4, den Besitzer der Sitzung.
- Pooling und Umbau der Monster-Bewegung im Netz.
- Umbenennungen wie `rigId` zu `seatId`. Sie berühren sehr viele Dateien und bringen kurz vor der Abgabe nur Risiko.
- Verteilung der Komponenten von `GameNetwork`.

Ein Senior würde vor der Alpha **keinen** großen Umbau anfangen. Er würde Turm-Katalog und Stufen fertig bauen, die Liste oben abarbeiten und dann viel testen.

---

## 11. Was nicht geprüft wurde

- Das Spiel wurde nicht gestartet. Es gab keinen Play-Test, keinen Spiel-Build und keinen Test mit Gast.
- Keine Messung mit Profiler oder Netzwerk-Werkzeug. Alle Zahlen zu Leistung und Bandbreite sind Schätzungen.
- `Assets\Editor` wurde nur gezählt: 14 Dateien, 4268 Zeilen. Die Werkzeuge landen nicht im Spiel.
- Balancing, Spielspaß und Aussehen.
- Die Dienste von Unity (Lobby, Relay) im echten Betrieb.
- `ROADMAP.md` und `DECISIONS.md` wurden nur gezielt durchsucht. Eine Entscheidung kann dabei übersehen worden sein.
- Ob ein Gast alle Startwerte im HUD sofort sieht, ließ sich am Code nicht sicher klären.
