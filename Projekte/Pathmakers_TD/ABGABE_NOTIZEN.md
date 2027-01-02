# ABGABE_NOTIZEN.md — Roh-Material für die Prototyp-Abgabe

Ownership: Nur das Roh-Material für die Abgabe-Doku des
Spieleprototyps von Pathmakers TD — je Baustein Zeiten, Gebautes und
Erkenntnisse, festgehalten direkt nach dem Baustein. Daraus entsteht
das Erkenntnis-PDF der Abgabe (ROADMAP → „P2 · Playtests und
Erkenntnis-PDF"); Begründungen besitzen die DECISIONS, Ereignisse das
LOG.
Format: je Baustein `## <Kürzel> · Titel (Zeitraum)` mit den Blöcken
Zeiten / Gebautes / Erkenntnisse.

## P-B1 · Fundament im Netz (2026-10-20 bis 2026-10-22)

**Zeiten** (Grindstone; die Lern-Gespräche sind zu ~90 % enthalten):

| Posten | Zeit |
|---|---|
| Design-Runde Steuerung und Kamera | 0:40 |
| PlayerSpawner (inkl. NGO-Wiedereinstieg) | 0:57 |
| PlayerMotor (inkl. Kopien-Lektion) | 0:57 |
| ClickCommandInput | 1:19 |
| StrategyCamera | 2:33 |
| ClickMarker (inkl. Material und Textur) | 1:38 |
| **Summe getrackt** | **8:05** |

Ungetrackt dazu: das Projekt- und Übernahme-Setup vom 20./21.10.
(Repo, eigenes UGS-Projekt, Export/Import samt Aufräumen) und
Lern-Zwischenstücke. Schätzung für P-B1 war 12–14 h mit bewusstem
Multiplayer-Aufschlag — getroffen.

**Gebautes:** Repo `Pathmakers-TD` mit Unity-Projekt (6.3, URP),
eigenes UGS-Cloud-Projekt; Menü-, Lobby- und Relay-Grundlage aus
It's D.O.T übernommen und bereinigt; NavMesh in der Gym-Testarea;
Spieler-Prefab (NetworkObject, NetworkTransform mit Owner-Autorität,
NavMeshAgent); `PlayerSpawner` (Host spawnt je Client eine Figur mit
Besitz), `PlayerMotor` (kapselt den Agenten, Owner-Weiche),
`ClickCommandInput` (Rechtsklick und Halten mit Zeit-Drossel,
UI-Schutz, Gültigkeits-Vorhalt), `ClickMarker` samt generierter
Ring-Textur, `StrategyCamera` (Pan, Zoom, Fokus, Start-Snap; Grenze
und Edge-Pan schaltbar), Action-Map „Gameplay" als
Controller-Vorsorge; Multiplayer Play Mode eingerichtet.
Zwei-Instanzen-Test über Relay bestanden: nur die eigene Figur
steuerbar, Positions-Sync auf der Kopie, Klick-Ring bleibt lokal.

**Erkenntnisse** (vorläufig, Reflexion folgt):
- Das NGO-Grundmodell sitzt und ist belegt — Eingabe lokal, Owner
  simuliert, nur Positionen reisen (Knowledge:
  `Unity/ngo-grundmodell-kopien-und-radio.md`).
- Latenz sichtbar gemacht und eingeordnet: ~0,1–0,15 s beim Zuschauen
  sind Tick + Reise + Glättung, fürs TD unkritisch; Tuning ist
  Messrunden-Stoff (Knowledge: `Unity/netzwerk-latenz-anatomie.md`).
- Die Schätzmethode trägt: bewusster Multiplayer-Aufschlag, Ist ~12 h
  gegen Plan 12–14 h.
- Verstehen-vor-Tippen war nicht langsamer: Die Netz-Teile (1:54)
  kosteten weniger als die frei gebauten Unity-Teile (4:12), weil dort
  die Review-Schleifen liefen.
- Isors Faustregel aus der Reflexion: „Sehen das Teil nur dieser
  Rechner oder auch die anderen? Nur hier → MonoBehaviour genügt;
  die anderen brauchen es oder es hängt am Besitz → NetworkBehaviour."

**Medien:** Demo-Clip des Bausteins (Klick-Lauf samt Ring, Kamera mit
Pan/Zoom/Fokus; ohne Grenz-Clamp und Edge-Pan) im Datenbaum unter
`02_Projekte\PathmakersTD\Media\PB1_Klicklauf-und-Kamera_2026-10-22.mp4`
(`Kern/PFADE.md` → `DATENBAUM`) — Kandidat für die Pitch-Präsentation
am 03.12.

## P-B2 · Weg-Bau (2026-10-22 bis 2026-10-29)

**Zeiten** (Grindstone; die Lern-Gespräche sind zu ~90 % enthalten):

| Posten | Zeit |
|---|---|
| Design-Runde Weg-Bau | 0:54 |
| PathGrid | 1:46 |
| PathTile, TileGhost, BuildModeController, BuildBarUI | 5:43 |
| BuildOrderQueue samt Place-Klick | 1:38 |
| Netz-Block (Szenen-Umbau, Gym-Bootstrap, PathGridNet) | 5:14 |
| Abbau-Panel, Lauf-Storno, Relay-Test | 2:11 |
| **Summe getrackt** | **17:26** |

Schätzung war 10–12 h — um rund die Hälfte gerissen. Benennbare
Anteile: der Netz-Lernblock (RPC-Modell samt API-Umbruch), zwei
Claude-Fehlerrunden (StartHost-Timing, veraltetes ServerRpc-Rezept —
`Kern/STOERUNGEN.md`, 2026-10-28) und die ungeplante Struktur-Runde
(Szenen-Ordnung, Gym-Testweg) — Letztere ist Einrichtung, die P-B3
nicht mehr bezahlt.

**Gebautes:** PathBuildingRig als versetzbares Prefab: PathGrid
(Belegungstabelle, Welt-Zelle-Übersetzer, Grenz-Wächter, Scene-Gizmo),
PathTileView (Kachel-Klon je belegter Zelle; Kachel-Prefab PathTile
mit eigenem Layer), TileGhost samt Ghost-Prefab und zwei transparenten
Materialien, BuildModeController (Mausstrahl, Snap, Werkzeug-Schalter,
Place-Klick mit Shift-Reihe, Verwalten-Klick im Grundzustand).
Im HUD: BuildBarUI (drei Slots) und TileInfoPanelUI (Panel am
liegenden Objekt, Abriss als Fernbedienung). Auf der Figur:
BuildOrderQueue (Bestell-Schlange, Quittungs-Geister, Lauf-Storno).
Im Netz: PathGridNet auf dem Szenen-Objekt GameNetwork — zwei
gespiegelte RPC-Paare (Brief an den Host, Durchsage an alle) für Legen
und Abreißen; dazu NetworkManager als Prefab plus TestareaBootstrap
für den menü-freien Gym-Start und die Testarea nach dem
Drei-Körbe-Modell geordnet. Relay-Test in beide Richtungen bestanden:
Client baut und reißt ab, fremder Stempel, der Host prüft als einzige
Wahrheit.

**Erkenntnisse** (mit Isors Reflexion vom 2026-10-29):
- Isors Einordnung der gerissenen Schätzung: bewusst Verstehen vor
  Tempo — lieber über die Zeitschwelle und dafür das Netz wirklich
  begriffen; die Krankschreibungs-Woche gibt das Polster, und der
  Lernanteil soll die kommenden Netz-Bausteine verbilligen.
- Der Schnitt täuschte: „Weg-Bau" klang nach Raster und Kacheln, war
  aber zu einem großen Teil Netz-Bau — unterschätzt wurde der
  Zuschnitt des Blocks, nicht das Arbeitstempo. Dazu kamen der
  API-Umbruch und die Extra-Verständnisknoten.
- Lage im Semesterplan (Isors Einschätzung): vor dem Plan; die
  unterwegs gesammelten Spielgefühl-Funde sind bewusst als
  P3-Merkposten vertagt statt vergessen.
- Der API-Umbruch von NGO 2.7 (universelles [Rpc], InvokePermission
  statt RequireOwnership) kostete eine Runde — und der richtige Stand
  lag seit August im eigenen Knowledge-Ordner. Gegenmittel als
  Harness-Punkt: Versionsliste je Projekt (`Kern/ROADMAP.md`).
- „Der Host ist selbst Client" trägt: Der Solo-Lauf im Gym testete
  bereits den kompletten RPC-Pfad; der Relay-Test bestätigte nur noch
  den fremden Stempel und die Rundreise (~60 ms beim Client, null
  beim Host — deckt die Design-Annahme von 0,06–0,15 s).
- Das Brief/Durchsage-Muster skaliert wie entworfen: Der Abriss war
  ein gespiegeltes zweites Paar im selben Skript, kein neues System.
- Exploit-Fund durchs freie Spielen im Gym: Bestellung plus Wegklicken
  baute fern, weil HasArrived zielbezogen ist. Behoben als
  Design-Entscheid (Laufbefehl storniert alles), nicht als Flicken.

## P-B3 · Karte + Spawns (2026-10-29 bis 2026-10-31)

**Zeiten** (Grindstone; die Designrunden vom 29./30.10. — Karte,
Spielstart, Monster-Lauf — sind **nicht** getrackt, ebenso bewusst
nicht die Lese- und Zwischenzeiten vom 31.10.):

| Posten | Zeit |
|---|---|
| GameWorld-Blockout + Tool_MapLayout (30.10.) | 1:49 |
| PathConnectivity — Flutfüllung + Gizmo | 1:28 |
| GameWorld testbar machen (Szenen-Umzug) | 1:16 |
| Bau-Regel, MatchSetup, Panel-Fixes | 1:46 |
| BuildModeController-Umbau (Input-Zuteilung) | 1:16 |
| **Summe getrackt** | **7:36** |

Schätzung war 7–8 h — **gehalten**, einen Tag vor dem Wochen-Soll.
Der P-B2-Lernblock hat gezahlt, was er versprochen hat: Brief/
Durchsage, Besitz und die NGO-Grundmuster saßen diesmal.

**Gebautes:** Szene GameWorld spielbar und im Menü verdrahtet
(System-Umzug aus der Testarea, SceneBootstrap statt
TestareaBootstrap, Build-Liste, SceneId.GameWorld im Menü-Weg);
Tool_MapLayout als AI-geschriebenes Karten-Gizmo; PathConnectivity
(Flutfüllung ab der geklemmten Spawn-Zelle, blaues Erreichbar-Overlay
— zugleich die spätere Gültigkeits-Rechnung); Bau-Regel im Motor
(HasFullPath: gebaut wird nur bei vollem NavMesh-Weg, Verwerfen räumt
auf); MatchSetup (NetworkList-Brett, Losbeutel-Zufall, GetGameId/
GetRigGrid als einzige Index-Umrechner); PlayerSpawner spawnt nach
Game-Id statt Beitritts-Reihenfolge; BuildModeController als ein
Spieler-Objekt statt vier Rig-Kopien, samt Panel-Ausstieg im Baumodus;
Kasse und Controller holen ihr Rig per Try-Muster — keine Szenen-Suche
mehr.

**Erkenntnisse** (vorläufig, Reflexion folgt):
- Szenen-Suche skaliert nicht: FindFirst „funktionierte" mit einem
  Rig und griff mit vieren das falsche — der Falsch-Rig-Bug, von Isor
  im eigenen Debug-Durchgang überführt. Antwort auf Architektur-Ebene:
  Zuweisung statt Suche (Brett), nicht eine bessere Suchfunktion.
- Ein-Rig-Annahmen steckten an mehr Stellen als gedacht (Kasse,
  Controller, Spawner; PathGridNet bleibt als benannte Naht) — der
  Lese-Checkup über alle Skripte vor dem Weiterbauen hat sich gelohnt.
- Die Engine wusste die Bau-Antwort schon: pathStatus unterscheidet
  „angekommen" von „so weit es ging" — erst fragen, was der NavMesh
  weiß, statt selbst zu messen; der „kurz davor"-Regler existierte
  als stoppingDistance ebenfalls bereits.
- Isors Architektur-Grundsatz ausgesprochen und angewendet:
  Sauberkeit vor Umbaugröße — ein Controller beim Spieler statt vier
  schlafender Kopien (DECISIONS, 2026-10-31).
- Vier Grindstone-Schübe à ~1,5 h mit klaren Schnitten erwiesen sich
  als gut nachvollziehbare Tracking-Einheit.

**Medien:** Scene-Screenshot des Gizmos (blaue Kette, abgetrennte
Kacheln orange) liegt im Chat vom 2026-10-31; ein Demo-Clip des
Bausteins steht noch aus.

## P-B4 · Gegner laufen (2026-11-01 bis 2026-11-08)

**Zeiten** (Grindstone, Zwischenstand 2026-11-03 früh — der Baustein
läuft noch; Schätzung ~10 h):

| Posten | Zeit |
|---|---|
| Sichern Standardweg + Einstieg Designrunde (02.11.) | 0:24 |
| Designrunde „Gegner laufen" (Host simuliert, Steckbriefe) | 0:45 |
| MonsterDefinition + Grunt-Asset | 0:06 |
| Monster.cs (Läufer) | 0:31 |
| SendBuilding + Panel-Basisklasse | 0:28 |
| Sende-Kette bis zum laufenden Grunt (Selector, Knopf, MonsterSpawner, Tests) | 2:08 |
| **Zwischensumme 02./03.11.** | **4:22** |

Gesamt-Grindstone am 2026-11-03: **37:49:32**. Abzüglich der
Bausteine P-B1 bis P-B3 (zusammen 33:07) sind bisher **~4:43** auf
P-B4 gebucht; die ~0:20 über der Zwischensumme oben sind der 01.11.
(Weg-Kopf/Standardweg, nur knapp getrackt). Getrackt ist die aktive
Bauzeit — Denk-, Frage- und Designstrecken laufen teils ungetrackt
(Isor, 2026-11-03); fürs „Plan gegen Wirklichkeit"-Kapitel zählt
deshalb die Tabelle als Untergrenze. Gebautes und Erkenntnisse
folgen beim Baustein-Abschluss.

**Nachtrag 2026-11-04:** Aufräum-Runde, Spawn-Fix (Warp-Brief nach
NGO-Quelltext-Beweis), Rig-Naht Variante A und bestandener
Multiplayer-Doppeltest (Belege: DECISIONS/LOG 2026-11-04). Dazwischen
der **Ordnungssystem-Durchgang** (Gewerk-Modell, Präfixe, Szenen-Zonen;
kompletter Bestand umgezogen) — eigener Posten fürs „Plan gegen
Wirklichkeit"-Kapitel: Infrastruktur-Tag mitten im Baustein, bewusst
gewählt („erst sauber machen, dann weiter"). Grindstone-Zeiten des
03./04.11. beim Baustein-Abschluss nachtragen.

**Nachtrag 2026-11-08 (Routing fertig):** WanderRouter komplett
(Zähler + Strecken-Schleife, Zeile für Zeile), erster Sichttest
kippte die Lauf-Regel — Design-Befund, kein Code-Bug: Abwechseln an
jeder Gabelung erzeugt unlesbare Umwege. Inline-Design-Runde →
**Distanzfeld** (DECISIONS „Lauf-Regel") samt Dirty-Flag-Cache; der
Regelwechsel kostete dank Planer/Sieb/Zähler-Trennung nur eine
geänderte und eine neue Methode. Dazu Höhen-Feature (DECISIONS
„Monster-Höhe"), Prefab-Eichung, Mess-Log raus. Zeiten (Grindstone,
Screenshots 08.11. ~02:41):

| Posten | Zeit |
|---|---|
| Bühne Block 3: BuildModeController ans Interface (07.11.) | 0:44 |
| Lebensbrett samt Designrunde „Daten senden wie?" (07.11.) | 3:01 |
| PathConnectivity/Routing-Algo, drei Schübe (07.11.) | 3:26 |
| WanderRouter Zeile für Zeile, Nachtstrecke (07./08.11.) | 2:34 |
| **Summe der Schübe 07./08.11.** | **9:45** |

Gesamt-Grindstone am 08.11.: **51:40:33** → abzüglich P-B1 bis P-B3
(33:07) sind **~18:33** auf P-B4 gebucht, Schätzung war ~10 h.
Einordnung fürs „Plan gegen Wirklichkeit"-Kapitel: Im Ist stecken der
Ordnungssystem-Tag (04.11.), mehrere Designrunden (Monster-Lauf,
Wander-Routing, Lauf-Regel) und ein kompletter Regelwechsel nach
Sichttest — der reine Bau lag näher an der Schätzung. Die
08.11.-Strecke nach 02:41 (Lauf-Regel-Umbau, Höhen-Feature, Tests)
war bei Screenshot-Stand noch ungebucht; beim Baustein-Abschluss
nachtragen, zusammen mit den noch offenen Zeiten des 03.–06.11.

**Zeiten-Schluss 2026-11-08:** Die Strecke nach 02:41 ist nie gebucht
worden — Gegenprobe: Gesamtstand 56:27:23 minus der beiden
P-B5-Scheiben (4:47) ergibt exakt den 02:41-Stand 51:40:33. P-B4
schließt damit endgültig bei **~18:33** als Untergrenze (die
Schluss-Strecke und Teile des 03.–06.11. liefen ungetrackt);
Gebautes und Belege stehen im LOG (Einträge 2026-11-02 bis 08) und
in den DECISIONS.

## P-B5 · Takt + Senden (2026-11-08)

**Zeiten** (Grindstone; Schätzung ~5–6 h):

| Posten | Zeit |
|---|---|
| Design-Runde „Takt + Senden" (Nachtstrecke) | 0:33 |
| Bau: vier Stationen samt Tests | 4:13 |
| **Summe** | **4:47** |

Gesamt-Grindstone am 08.11. abends: **56:27:23**. Die lange
Design-Diskussion der Nacht ist nur mit 0:33 enthalten
(Untergrenzen-Regel wie gehabt: getrackt ist die aktive Zeit).
**Nachtrag 2026-11-17 — nachgeschätzt auf ~8 h:** Beim
Gesamtstand-Abgleich (68:29) fiel eine Tracking-Lücke auf — die
Plausibilitätsrechnung der Spanne ergab 4–8 fehlende Stunden, und
Isors Erinnerung ordnet sie P-B5 zu. Entscheid: P-B5 wird mit
**~8 h** geführt (4:47 getrackt, Rest nicht getrackt). Die
ursprünglich notierte „erste Unterschreitung der eigenen Schätzung"
ist damit hinfällig — real liegt P-B5 über der Schätzung, wie die
Bausteine davor.

**Gebautes:** `SeatState`- und `RoundPhase`-Enum
(`Scripts/Enums/GameState/`); MatchSetup-Erweiterung —
Platz-Zustände als zweite NetworkList, `GetSendTarget` (nächster
aktiver Platz im Uhrzeigersinn, Selbst-Senden gratis als letzter
Kandidat), `Instance`-Zeiger (Scene-Singleton); `GameClock` neu
(`Scripts/GameState/`) — Zwei-Phasen-Takt mit Karte-leer-Tor über
Lebend-Zähler, freilaufende Einkommens-Uhr, synchronisiert werden
Endzeitpunkte auf der ServerTime statt tickender Werte;
`MonsterSpawner`-Umbau — Pool je Absender, Schnappschuss bei Timer
null, Ausschüttungs-Kolonne per Coroutine (Inspector-Takt), Spawn
aufs **Ziel**-Rig (der V1-Vermerk „sender's own" ist getilgt);
Monster meldet seinen Abgang an die Uhr; `GameClockUI`
(`Scripts/HUD/`) als Minimal-HUD — Phase plus beide Countdowns,
reines Ablesen der Getter. Tests bestanden: Solo-Selbstsenden,
gegenseitiges Senden, Schnappschuss-Abgrenzung (später Einkauf
wartet auf die nächste Welle), HUD-Countdowns auf Host und Client.

**Erkenntnisse** (vorläufig, Reflexion folgt):
- Komplette Design-Runde **vor** dem Bau (keine Inline-
  Designstrecken wie in P-B4) und TODO-Gerüste, die seit Isors
  Feedback das Werkzeug nennen, nicht nur das Ziel — beides hat den
  Bau spürbar beschleunigt. *(Ursprünglich als Quellen einer
  Schätz-Unterschreitung notiert; die fiel mit dem Zeit-Nachtrag
  vom 17.11., die Arbeitsweisen-Lehre bleibt.)*
- Werkzeug-Deklaration fürs „Plan gegen Wirklichkeit"-Kapitel: Die
  fünf Schluss-Korrekturen im MonsterSpawner tippte Claude auf
  Zuruf (Missverständnis über den Umfang, nur eine Stelle war
  gemeint); alles andere tippte Isor nach Gerüst.
- Endzeitpunkt-Muster belegt: nichts tickt übers Netz, die über die
  Partie eingefrorene Nachkommastelle des Income-Termins ist der
  sichtbare Drift-Freiheits-Beweis.
- Design-Befund aus dem Spieltest: Die Kampfphase kann sich am
  Karte-leer-Tor stark ziehen (~3-Minuten-Runden auf dem großen
  Feld); als Prüf-Merkposten bei P2, Isors eigene
  Änderungswahrscheinlichkeit ~90 %.

## P-B6 · Ressourcen + P-B6a/P-B6b (2026-11-12 bis 14)

**Zeiten:** ~8 h als Schätzaufteilung (Isors Entscheid 2026-11-17):
Der getrackte Zuwachs seit P-B5 (56:27 → 68:29 am 17.11., also
12:02) wird 8/4 geteilt — ~8 h für diesen Block samt
Ressourcen-Runde vom 10.11., ~4 h für die ersten beiden P-B7-Tage
(15. + 17.11., laufen dort beim Abschluss ein). Keine
Tagesgenauigkeit; die Spanne trägt die beim P-B5-Nachtrag erkannte
Tracking-Lücke. Schätzungen zum Vergleich: P-B6 ~3–4 h (oberer
Rand angesetzt), P-B6a ~2–3 h; P-B6b war ungeschätzt (vorgezogen,
siehe DECISIONS → „Rollback V1").

**Gebautes:** `ResourceBoard` (`Scripts/GameState/`) — drittes Brett
nach MatchSetup/LivesBoard: NetworkList mit Struct-Zeile
(`ResourceRow`: Gold, Diamanten, Kacheln, Income;
INetworkSerializable + IEquatable), Host einziger Schreiber, eigenes
`RowChanged`-Event (Index → Game-Id) über NGOs OnListChanged; Tropf
als vorläufige Diamanten-Quelle auf der ServerTime; Kassen-Methoden
im Try-Muster (TryPay/Add je Währung, PayIncomeTick);
`RequestBuyTileRpc` als Kachel-Kauf-Brief. Hooks: GameClock ruft
`PayIncomeTick` beim Income-Tick, MonsterSpawner zahlt vor dem
Pool-Einwurf (`TryPayGold` → `AddIncome`),
`MonsterDefinition.GoldCost` (vorher DiamondCost). `ResourceHudUI`
(`Scripts/HUD/`) — Ressourcenleiste oben links, erster Abonnent von
RowChanged, Kauf-Knopf. P-B6a: Halte-Bauen und Zieh-Abriss im
`BuildModeController` (Drag-Merker, Shift behält das Werkzeug),
Destroy-Slot in der BuildBar; Kachel-Kasse in `PathGridNet`
(Abbuchung beim Setzen, Erstattung beim Abriss) plus
Client-Vorprüfung über `BuildOrderQueue.PendingOrders`. P-B6b:
`IsPathValid` (PathConnectivity), Warn-Tönung je Gebiet
(PathTileView, Misch-Regler), Rollback „Last known good" beim
Wellenstart (`PathGridNet.EnforceValidPaths`, Aufruf aus der
GameClock) samt Kassen-Ausgleich; Gerade-Linie-Regel im WanderRouter
implementiert (zuvor schlafender Crash bei kaputtem Weg). Tests
bestanden auf Host und Client: Startwerte, Tropf, Kauf,
Preis-Schranke samt Income-Anstieg, Tick-Auszahlung, Zieh-Bauen und
-Abreißen mit Vorrats-Grenze, Färbung, Rollback.

**Erkenntnisse** (vorläufig, Reflexion folgt nach dem
Code-Durchgang — wer was tippte, hält das Lernlog fest):
- Die Delegates-Lernrunde am echten System statt an der Tafel trug:
  Interface, C#-Event und UnityEvent als ein Muster mit drei
  Anbietern, verankert an eigenem Code (ISessionService als selbst
  geschriebener, INetworkSerializable als erfüllter Vertrag).
- Zwei Testbefunde von Isor wurden noch am selben Tag zu Bausteinen:
  die Erinnerung an den Rollback-Beschluss (wurde P-B6b) und der
  Geist-verspricht-Unbaubares-Befund (wurde die Client-Vorprüfung).

## P-B7 · Erster Wächter (2026-11-15 bis 17)

**Zeiten** (Schätzung ~8–10 h): ~4 h als Schätzaufteilung für die
beiden Bau-Tage (siehe P-B6-Abschnitt — 8/4-Teilung des Zuwachses
bis zum Stand 68:29 am 17.11.); dazu die Design-Runde vom 15.11.,
die im P-B6-Anteil mitläuft. Deutlich unter der Schätzung — aber
nach der P-B5-Lehre ohne Unterschreitungs-Anspruch notiert: Die
Spanne trägt eine bekannte Tracking-Unschärfe.

**Gebautes:** `TowerDefinition` (`Scripts/Towers/`) — Steckbrief-SO
nach Monster-Vorbild (GoldCost, Range, Damage, FireInterval).
`TowerNet` (`Scripts/Towers/`) — eigener Turm-Briefkasten neben
PathGridNet (Isors Schnitt: eigenes System, teilt nur die
Bau-Tabelle): gespiegelte Brief-Paare Stellen/Abreißen,
Host-Spießrutenlauf (Territorium · Grid · frei · Weg gültig ·
`TryPayGold`), Announce stellt/zerstört die lokale Kopie überall
(Kachel-Muster, kein NetworkObject), Abriss erstattet 70 % (50 →
35). `BuildOrderKind` (`Scripts/Enums/Building/`) — Aufträge der
Figur tragen ihre Sorte vom Klick bis zur Ankunft; `BuildOrderQueue`
zählt je Sorte (Kachel-Vorrat gegen Gold-Reserve getrennt).
Turm-Werkzeug als Slot 3 im `BuildModeController` (ein Klick, ein
Turm; Gold-Vorprüfung färbt den Geist), vierter Slot in der
BuildBar. Monster sterblich: `TakeDamage`/`Die` als
ReachGoal-Spiegel (Kopfgeld `_bounty` aus dem Steckbrief an den
Verteidiger, Abmeldung bei der GameClock — die Welle endet auch
durch Kills), Fortschritts-Fenster `NextWaypointIndex`/
`DistanceToNextWaypoint` für die Zielwahl. `VillageArcher`
(`Scripts/Towers/`) — Host-only-Schütze: Frag-im-Takt
(`Physics.OverlapSphere` auf der Monster-Layer), First-Regel mit
Dranbleiben bis Tod oder Austritt. `TowerInfoPanelUI`
(`Scripts/HUD/`) — drittes Panel-Kind, Abreißen-Knopf; geöffnet
über Klick auf den stehenden Turm (Spiegel von TryOpenTilePanel,
eigene Tower-Layer). Solo-Tests grün: Platzieren mit Gold-Abzug,
Schuss-Takt mit Treffer-Log, Kill samt Kopfgeld-Buchung, Abriss
mit Erstattung. Steckbrief-Testwerte bewusst grob (Damage 20,
Takt 0,5 s); echtes Balancing in P2/M5. Build V 0.0.005 für den
18.11. verabredet.

**Erkenntnisse** (vorläufig, Reflexion folgt — wer was tippte,
hält das Lernlog fest):
- Die Null-Falle frischer SO-Felder schlug dreimal zu (Range,
  Bounty): Ein Steckbrief ohne gefüllte Felder erzeugt stille
  Nicht-Funktion statt Fehler. Merksatz: nach dem Anlegen einmal
  alle Felder füllen, dann erst testen.
- Die Debug-Log-Brille (Treffer + Kill nach ReachGoal-Vorbild)
  verwandelte „geht nicht" sofort in eine Diagnose-Gabel — die
  Konsole trug jede Fehlersuche des Tages.
- Isors Reihenfolge-Entscheid „erst Design-Runde, dann Refactor"
  entstand aus dem Bau heraus (ROADMAP → P-R, Termin 18.11.).

## M1 · Abgabepaket (2026-11-25 bis 27)

**Zeiten** (Grindstone, je ein Slice pro Text seit Isors Ritual vom
26.11.): GDD 8:34 · Erkenntnis-Dokument 0:37 · Pitch-Folien 1:12 ·
Packen, Build und Abgabeordner am 27.11. ~1 h **ungetrackt**
(Untergrenzen-Regel wie gehabt). Grindstone-Gesamtstand nach dem
Pitch-Slice: **88:40:56**. Fürs „Plan gegen Wirklichkeit"-Kapitel:
Das M1-Paket „Abgabepaket samt diesem Dokument" (geschätzt 20 h)
schließt mit **10:23 getrackt + ~1 h ungetrackt**.

**Gebautes:** GDD-Abgabefassung (5033 Wörter, Zeitplan mit
Stunden-Modell und Gantt, fünf Tabellen verfeldert, Zeilenabstand
1,2); `ERKENNTNIS.md` als neues Manuskript (892 Wörter) samt
`Erkenntnis Titelteil.docx`; Pitch-Deck mit 15 Folien (Artifact,
zweiter Design-Durchgang dunkel/Visual-first); Build V0.0.005;
`Eric_Rosenberg_3_Spieleprototyp.zip` (Build ohne
DoNotShip-Ordner, Projektdateien aus `git archive`, Erkenntnis-PDF);
Portfolio-Ordner 3 und 4 nach Model-Viewer-Schema gefüllt samt
READ_MEs. Abgabe eingereicht am 27.11.

**Erkenntnisse:**
- Beim Docx-Bau mit Titelteil gewinnen die Styles des **Titelteils**
  über die Formatvorlage — Layoutänderungen müssen in beide Dateien.
- Die Folien-Erstfassung scheiterte am Anspruch („Firma 2005"):
  Visual-first mit eigenen Grafiken brauchte einen zweiten vollen
  Durchgang — fürs nächste Deck direkt dunkel und bildgetrieben
  starten.
- Abgabetest fand die fehlende Beenden-Option erst am Schluss — ein
  „Kann man das Spiel verlassen?"-Check gehört künftig in jede
  Build-Abnahme.

## P-A1 · Türme für die Alpha (2027-01-02)

**Zeiten** (Grindstone): 2:24 · 2:21 · 2:04, zusammen **6:50**. Schätzung
vom 01.01.: 7 bis 9 h.

**Gebautes:** Turm-Katalog mit fünf Typen · Verteilung auf Messenger,
Spawner und Rig · Ausbilden vom Villager zu vier Klassen · fünf Stufen
je Klasse als Tabelle · Verkaufen mit 70 % vom gesamten Wert ·
Turm-Panel mit zwei Ansichten, Vergleichswerten und Skill-Slots ·
Zielwahl vor jedem Schuss · Slow-Regel. Im Solo geprüft, mit Gast noch
nicht. Werte sind Testwerte.

**Erkenntnisse:**
- Verschieden starke Stufen machten eine alte Regel falsch: Ein
  schwacher Slow verdrängte den starken. Neue Werte gehören gegen
  bestehende Regeln geprüft.
- Erst der Blick ins laufende Panel zeigte, dass die Vergleichswerte
  unlesbar waren und die Vorschau nach dem Klick stehen blieb.
- Eine gemeinsame Basisklasse für Angriff und Effekt machte die
  Skill-Slots einfach: Der Slot fragt nicht, was er zeigt.

## P-A1 · Monster für die Alpha (2027-01-02)

**Zeiten** (Grindstone): **1:52**, samt der Kommentar-Durchsicht über
alle Skripte am selben Abend. Keine eigene Schätzung für die Monster.

**Gebautes:** 16 Monster mit Namen, Beschreibung und eigenen Werten ·
Rangliste mit steigendem Einkommen je Gold · schnelle und zähe Typen ·
je Typ ein Prefab als Variante einer Basis · Katalog und Messenger wie
bei den Türmen · Name über dem Monster · Startwerte 20 Leben, 300 Gold.
Im Solo geprüft, mit Gast noch nicht. Bilder und Boss-Skills fehlen.

**Erkenntnisse:**
- Leben allein sagt nichts über die Stärke: Ein schnelles Monster steht
  kürzer in der Reichweite. Verglichen wird Leben mal Tempo.
- Die „fertig"-Meldung eines Werkzeugs reicht nicht. Die Prefabs sahen
  richtig aus und teilten sich trotzdem zwei Netzwerk-Kennungen; erst
  der Blick in die Dateien zeigte es.
