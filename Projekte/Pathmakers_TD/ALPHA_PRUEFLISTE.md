# ALPHA_PRUEFLISTE.md — Was vor der Alpha-Freigabe noch einmal angeschaut wird

Ownership: Nur die Prüfpunkte, die Isor im Durchgang durch
`_HARNESS_Pathmakers_Architektur_Pruefung.md` auf den Test vor der
Alpha-Freigabe vertagt hat — je Punkt, was zu prüfen ist und woran man
das Ergebnis erkennt. Die Befunde selbst besitzt der Prüfbericht, die
Läufe des Mehrspieler-Tests `ROADMAP.md` (Stand-Absatz vom 2026-12-30,
„Der Mehrspieler-Test ist vertagt"), Entscheidungen `DECISIONS.md`.
Format: `## <Nr> · <Titel>` in der Reihenfolge der Vertagung, darunter
**Quelle**, **Prüfen**, **Erkennbar an**, **Stand**.
Verfall: Nach dem Alpha-Test wird jeder Punkt abgehakt oder wandert als
Aufgabe in die ROADMAP. Danach geht die Datei ins Archiv.

**Regel (Isor, 2026-12-31):** Die Liste wird durchgegangen, sobald die
Alpha von uns aus fertig ist. Wird eine der Stellen vorher beim
Programmieren ohnehin angefasst, darf der Punkt gleich dort repariert
werden. Dann bekommt er hier den Stand „erledigt am <Datum>". Die Liste
ändert den Tagesplan nicht.

## 1 · Host verlässt ein laufendes Match

- **Quelle:** Prüfbericht F5 (Einordnung dort: hoch), vertagt am
  2026-12-31. Am Code gelesen, nicht gespielt.
- **Prüfen:** Zwei Instanzen, laufendes Match. Der Host geht über das
  Ingame-Menü auf „Quit". Den Gast beobachten.
- **Erkennbar an:** Der Gast kommt von selbst in die Endszene oder ins
  Hauptmenü. Fehler-Bild: Der Gast bleibt in GameWorld stehen und muss
  selbst Escape und „Quit" drücken.
- **Stand:** offen.

## 2 · Die Sitzzahl hat sechs Besitzer

- **Quelle:** Prüfbericht P4 und S1, vertagt am 2026-12-31.
  `MatchReferee.cs:119` am Code gelesen, die übrigen fünf Stellen
  stammen aus dem Bericht.
- **Prüfen:** Code-Durchsicht der sechs Stellen, die die Sitzzahl je
  selbst aus `ConnectedClientsIds` ableiten: `LivesBoard.cs:49`,
  `ResourceBoard.cs:111`, `StatsBoard.cs:83`, `SendStockBoard.cs:56`,
  `MatchReferee.cs:119`, `MatchSetup.cs:80`. Frage dabei: Soll
  `MatchSetup` der eine Besitzer sein, den die anderen fünf fragen?
- **Erkennbar an:** Im Test mit drei Spielern haben alle Bretter gleich
  viele Zeilen wie `MatchSetup` Sitze. Fehler-Bild: ein Brett mit einer
  Zeile zu viel oder zu wenig, etwa nach einem Abgang vor dem Start.
- **Stand:** offen.

## 3 · Das Match-Ende geht am Session-Dienst vorbei

- **Quelle:** Prüfbericht F8 und S7 (Einordnung dort: hoch), vertagt
  am 2026-12-31. `MatchExit.cs:86` am Code gelesen, der Rest stammt aus
  dem Bericht. Das Verhalten des Unity-Dienstes hat niemand geprüft.
- **Prüfen:** Als Host zwei Matches hintereinander ohne Neustart des
  Spiels: Match beenden, Endszene, Hauptmenü, wieder „Create World".
  Dazu die Besitzfrage: Wer hält `RelaySessionService` über den
  Szenenwechsel, damit `MatchExit` und Menü beide `Leave` rufen können?
  Hängt mit Punkt 1 zusammen (Host weg).
- **Erkennbar an:** Das zweite „Create World" liefert einen neuen
  Lobby-Code, ein Gast kann beitreten. Fehler-Bild: Das Hosten
  scheitert, oder die alte Sitzung bleibt beim Dienst stehen.
- **Stand:** offen.

## 4 · Sitzung, Beitritt und Rückweg ins Menü (Sammelpunkt)

Isor am 2026-12-31: Alles rund um Sitzung, Beitritt und Session-Code
ist noch nicht fertig gebaut und kommt geschlossen auf diese Liste.
Die Punkte 1 und 3 gehören dazu. Die folgenden fünf stammen aus dem
Prüfbericht und sind von Claude nicht am Code nachgelesen.

- **4a · Nachzügler ohne Sitz (F13).** Prüfen: Mit einem dritten
  Client beitreten, während das Match läuft. Erkennbar an: Er wird
  abgewiesen oder bekommt einen Sitz. Fehler-Bild: ein Zuschauer mit
  `rigId` 0, ohne Figur und ohne Brett-Zeile.
- **4b · `LobbyPlayer` lebt im Match weiter (F10).** Prüfen: Im
  laufenden Match die Hierarchie ansehen. Erkennbar an: keine
  `LobbyPlayer`-Objekte mehr, oder sie sind bewusst der Namens-Träger
  fürs Match. Frage dabei: Woher bekommt die Endszene die Spielernamen?
- **4c · Ein `LoadingCanvas` mehr je Rückweg (F3).** Prüfen: Match
  spielen, zurück ins Menü, im Editor unter „DontDestroyOnLoad" zählen.
  Erkennbar an: genau ein `LoadingCanvas`.
- **4d · Zweiter `NetworkManager` nach dem Match (H12).** Prüfen: Nach
  dem Rückweg ins Menü zählen, wie viele `NetworkManager` leben.
  Erkennbar an: genau einer. Dazu die Probe-Werte an `GameNetwork`
  (`_startLives` 3, `_startGold` 1000, `_refillSeconds` 3) gegen die
  gewollten Alpha-Werte halten.
- **4e · Solo-Fehler ohne Anzeige (F6).** Prüfen: Code-Lesen genügt
  (`MainMenuController.cs:144`, `:330-333`). Erkennbar an: Ein Fehler
  beim Solo-Start steht an einer sichtbaren Stelle.
- **Stand:** alle fünf offen.

## 5 · `Monster` bucht selbst auf drei Brettern, der Uhr und dem Rig

- **Quelle:** Prüfbericht P2 und S2, Karte B2, vertagt am 2026-12-31.
  Am Code gelesen. Kein Fehler von heute, sondern eine Besitzfrage und
  ein Umbau-Kandidat. Isor: Die Liste wird durchgegangen, sobald die
  Alpha von uns aus fertig ist, dann kommen die Problemstellen dran.
- **Prüfen:** Code-Durchsicht von `Monster.Die` (262), `ReachGoal`
  (279) und `RemoveWithoutReward` (245) samt `InitializeMonster` (107).
  Frage dabei: Meldet das Monster künftig nur „tot" oder „durch", und
  ein Besitzer auf dem Host bucht an einer Stelle?
- **Erkennbar an:** Eine neue Buchungsart (zum Beispiel Diamanten für
  einen Kill) braucht eine Änderung an einer Stelle statt an dreien.
- **Stand:** offen.

## 6 · `BuildModeController` trägt fünf Aufgaben

- **Quelle:** Prüfbericht P1 und S3, Karte B1, vertagt am 2026-12-31.
  Am Code gezählt: 624 Zeilen, kennt 17 Typen. Kein Fehler von heute,
  ein Umbau-Kandidat.
- **Prüfen:** Code-Durchsicht von
  `Assets/Scripts/Building/BuildModeController.cs`. Frage dabei: Werden
  Eingabe, Werkzeug-Zustand, Vorschau, Kosten-Vorprüfung und das Öffnen
  der Info-Panels nach Zuständigkeit geschnitten?
- **Erkennbar an:** Eine neue Bau-Funktion (zum Beispiel die Mine oder
  ein zweiter Turmtyp) lässt sich einbauen, ohne diese Klasse zu
  vergrößern.
- **Stand:** offen.

## 7 · Alle übrigen Befunde des Prüfberichts (Sammelpunkt)

Isor am 2026-12-31: Alles, was der Bericht gesammelt hat und noch nicht
abgearbeitet ist, kommt auf diese Liste und wird später angeschaut. Die
54 Zeilen unten sind nur ein Verzeichnis. Stelle, Problem, Kosten und
Vorschlag stehen im Prüfbericht unter demselben Kürzel und werden hier
nicht wiederholt. Nichts davon ist einzeln entschieden. Von Claude am
Code nachgelesen sind davon nur P3, P10, P11 und F2 (als B3, B4, B5 und
B8 auf der Karte „⚙️ System · Code-Lageplan").

Nicht in der Tabelle: F1 (erledigt am 2026-12-31, die Zeile ist aus
`TowerBase.cs` entfernt und kompiliert im Editor, ein Build steht aus) ·
H1 und H2 (laufender HUD-Umbau, kein Befund) · alles, was oben in den
Punkten 1 bis 6 steht · die 15 K-Punkte (sie betreffen die Karte, nicht
den Code).

Zuerst ansehen (Einordnung „hoch" im Bericht): **H4 und S4** (das Rig
ist nur halb ein Objekt, `rigId` steht an zwei Stellen) und **P3**
(`MatchSetup` hat vier Aufgaben und drei Zugangswege).
- **Stand:** offen bis auf N1, F11, P6 und P7, erledigt am 2026-12-31 mit V
  0.0030 bis V 0.0032 (LOG vom selben Tag). `MatchSetup` heißt seither
  `PlayerSeatBoard`; von P3 ist der dritte Zugangsweg weg, die Suche.
  P6 und P7 sind mit V 0.0032 erledigt, der Test mit Gast steht aus.

### Mögliche Fehler (F)

| Kürzel | Befund | Einordnung im Bericht |
|---|---|---|
| F2 | `Tool_BuildIngameMenu` würde abstürzen | niedrig |
| F4 | Ein übersprungener Snapshot zeigt das vorige Match | niedrig |
| F7 | `TileView` legt Material-Kopien an und räumt sie nicht ab | niedrig |
| F9 | Kasse und Vorrat eines ausgeschiedenen Sitzes laufen weiter | mittel |
| F11 | HUD löst die eigene rigId in `Start` auf — **erledigt 2026-12-31**, Test mit Gast steht aus | mittel |
| F12 | Lautstärke wird in `Awake` gesetzt; Maus-Regler ohne Abnehmer | niedrig |
| F14 | `TowerNetMessenger.Instance` wird ungeprüft benutzt | niedrig |

### Problemstellen (P)

| Kürzel | Befund | Einordnung im Bericht |
|---|---|---|
| P3 | `MatchSetup` hat vier Aufgaben und drei Zugangswege | hoch |
| P5 | Die Zellen-Tabelle hat drei Schreiber | mittel |
| P6 | Zwei Muster für „eigene rigId auflösen", eines mit Zeit-Annahme — **erledigt 2026-12-31** | mittel |
| P7 | Ausscheiden wird nur am Host-Tor geprüft, und nur an drei von sechs Toren — **erledigt 2026-12-31** | mittel |
| P8 | Drei Bauarten für Panels, zwei Mechanismen für „Eingabe gesperrt" | mittel |
| P9 | Verdeckte Kopplung durch Szenen-Suche und Statik auf demselben Objekt | mittel |
| P10 | Zwei-Wege-Paare im Host-Kern | mittel |
| P11 | Vier Takte in drei Klassen, keiner kennt Match-Ende oder Sitz | mittel |
| P12 | Das Turm-System kennt genau einen Typ, an drei Stellen | mittel |
| P13 | Eingabe-Aktionen werden an fünf Stellen nach fünf Regeln eingeschaltet | niedrig |
| P14 | Zwei RPC-Schreibweisen, offene NetworkVariable, Suche bei jedem Chat-Satz | niedrig |
| P15 | Vorschau stellen und skalieren gibt es doppelt | niedrig |
| P16 | `DefaultPathBuilder` nimmt eine Lage der Marker an | niedrig |
| P17 | `GameClock` zählt Monster über drei Melder | mittel |

### Bessere Schnitte (S)

| Kürzel | Befund | Einordnung im Bericht |
|---|---|---|
| S4 | Das Rig besitzt, was zum Rig gehört | hoch |
| S5 | Ein Tor für alle Anfragen | mittel |
| S6 | Der Katalog gehört nicht dem Spawner | mittel |
| S8 | Eine Bühne, eine Sperre, eine Panel-Basis | mittel |
| S9 | Der Snapshot bekommt seine Quellen gereicht | niedrig |
| S10 | Ein Takt-Besitzer | mittel |
| S11 | Ordner nach Zuständigkeit | — |

### Szenen, Prefabs, Ordner (H)

| Kürzel | Befund | Einordnung im Bericht |
|---|---|---|
| H3 | Panel-Skripte sitzen an drei verschiedenen Orten | mittel |
| H4 | `Rig` ist nur in der Szene am Prefab; Startpunkt und Sende-Gebäude liegen außerhalb | hoch |
| H5 | Verwaister Override in allen vier Rig-Instanzen | niedrig |
| H6 | `PathTileGhost` trägt `BuildGhost` zweimal und ist keine Prefab-Instanz | niedrig |
| H7 | Leeres Objekt `MonsterSpawner`, Trenner ohne Regel | niedrig |
| H8 | Alte und umgangene Knopf-Verdrahtung im HUD | mittel |
| H9 | `Testarea` ist auf altem Stand | niedrig |
| H10 | `GameNetwork` trägt zwölf Komponenten, darunter eine Nicht-Netz-Klasse — **am Ende der Alpha** nach Thema auf Kind-Objekte verteilen (Isor, 2026-12-31; seit der Mine 14 ohne Transform) | niedrig |
| H11 | Editor-Ordner: vier Einmal-Werkzeuge, drei Kopien derselben Helfer | niedrig |
| H13 | Ebenen im HUD gemischt | niedrig |

### Namen (N)

| Kürzel | Befund | Einordnung im Bericht |
|---|---|---|
| N1 | `MatchSetup` heißt Aufbau, ist aber die Sitz-Tafel des ganzen Matches — **erledigt 2026-12-31** | mittel |
| N2 | `_pathGridNet` in `GameClock` | niedrig |
| N3 | Vier Namen für denselben Briefkasten, `_tileGhost` für drei Zwecke | niedrig |
| N4 | „Archer" im allgemeinen Turm-Code | niedrig |
| N5 | Reste von „game id" | niedrig |
| N6 | Reste von „Path…" aus der Zeit vor `BuildGrid` | niedrig |
| N7 | `_spawnPoint` heißt zweimal gleich und meint zwei Dinge | mittel |
| N8 | Kopf von `SeatState` widerspricht `MatchReferee` | mittel |
| N9 | Kommentar und Methode sagen Gegenteiliges zur Turm-Höhe | niedrig |
| N10 | Endungen und Vorsilben ohne Regel | niedrig |
| N11 | Feldnamen in den Strategien | niedrig |
| N12 | `Get…()`-Methoden neben Eigenschaften | niedrig |
| N13 | Kommentare, die nicht mehr stimmen | niedrig |
| N14 | Klick-Methoden mit zwei Mustern | niedrig |
| N15 | Drei Schreibweisen des Projektnamens, `LoseLives` | niedrig |
| N16 | Asset-Namen ohne gemeinsame Regel | niedrig |
