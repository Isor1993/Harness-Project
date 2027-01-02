"""Alles, was an der Karte von Hand gepflegt wird. Der Rest kommt aus dem Code.

SYSTEME   welches Skript gehoert zu welchem System
SATZ      ein Satz je Skript
BILDER    was auf welchem Bild steht (Kurzschrift, siehe README.md)
"""

# id | Name | Skripte
SYSTEME = '''
geld    | Geld                 | ResourceBoard IncomeClock ResourcePanel
bauen   | Bauen                | BuildModeController BuildOrderQueue BuildGhost BuildGridNetMessenger BuildGrid TileView DefaultPathBuilder PathConnectivity RoutePlanner TilePanel BuildBarUI BuildOrderKind BuildTool CellContent
tuerme  | Türme                | TowerNetMessenger TowerSpawner TowerCatalog TowerBase TowerDefinition TowerLevelData TowerAttackStrategy AreaTargetAttackStrategy ChainAttackStrategy SingleTargetAttackStrategy TowerPanel TowerClassCard PriceButton TowerSkillSlot SkillDefinition
senden  | Senden               | SendPanel SendMonsterCardUI SendStockBoard SendBuilding MonsterNetMessenger
mine    | Mine                 | MineBoard MineBuilding MineClock MineDefinition MineNetMessenger MinerSpawner MinerView MinePanel MineCard
welle   | Welle                | GameClock MonsterSpawner Monster WaveBoard WavePanel MonsterDefinition MonsterCatalog MonsterSkill MonsterStatusEffect SlowEffect SlowEffectDefinition StatusEffectDefinition MonsterState RoundPhase
leben   | Leben und Match-Ende | LivesBoard MatchReferee StatsBoard MatchSnapshot MatchExit EndSceneController DefeatPanel PlayerPanel MatchState
sitze   | Sitze und Felder     | PlayerSeatBoard Rig SeatState
figur   | Figur und Kamera     | PlayerMotor PlayerSpawner ClickCommandInput ClickMarker StrategyCamera
menue   | Menü und Lobby       | MainMenuController LoadingScreenController SceneLoader SceneBootstrap ISessionService RelaySessionService LobbyPlayer LobbyPlayerSpawner LobbyPanel LobbyPlayerRow LobbyChat HostOptionsPanel GameSettings PanelFirstSelected SelectOnHover SelectionGuard
fenster | Fenster-Technik      | ActiveUiMode IUiMode PanelBase PanelBlockerUI IngameMenuPanelUI CardGrid DetailsView HudValueView WorldLabelView BuildingSelector GameLog Tool_MapLayout
'''

# Skript | Rolle im Kasten (kurz) | ein Satz
SATZ = '''
ResourceBoard | Zahlen je Spieler | Hält Gold, Diamanten, Kacheln und Einkommen jedes Spielers. Nur der Host schreibt.
IncomeClock | Takt der Auszahlung | Zahlt allen Spielern alle 30 Sekunden ihr Einkommen aus.
ResourcePanel | Anzeige oben rechts | Zeigt die fünf Werte des eigenen Spielers.
BuildModeController | Werkzeug in der Hand | Hält das gewählte Werkzeug und liest die Maus über dem Raster.
BuildOrderQueue | Aufträge der Figur | Liste der Bau-Aufträge. Die Figur läuft hin, dann geht die Anfrage an den Host.
BuildGhost | Vorschau | Durchsichtige Vorschau an der Maus, gültig oder ungültig.
BuildGridNetMessenger | prüft Kachel-Anfragen | Nimmt Anfragen für Kacheln an, prüft sie auf dem Host und sagt allen Bescheid.
BuildGrid | Raster eines Feldes | Weiß für jede Zelle, ob sie leer ist, eine Kachel oder einen Turm trägt.
TileView | sichtbare Kacheln | Stellt die Kachel-Objekte in die Welt und nimmt sie wieder weg.
DefaultPathBuilder | Startweg | Legt beim Start den geraden Weg von Eingang zu Ausgang.
PathConnectivity | Weg-Prüfung | Prüft, ob die Kacheln Eingang und Ausgang verbinden.
RoutePlanner | Route der Monster | Baut die Liste der Wegpunkte, die ein Monster abläuft.
TilePanel | Fenster einer Kachel | Fenster zu einer gelegten Kachel, mit Knopf zum Entfernen.
BuildBarUI | Leiste unten | Die fünf Slots unten: Kachel, Turm, Abriss, Mine, Senden.
BuildOrderKind | enum | Sagt, ob ein Bau-Auftrag eine Kachel oder ein Turm ist.
BuildTool | enum | Die Werkzeuge: None, Tile, Demolish, Tower.
CellContent | enum | Inhalt einer Zelle: Empty, Tile oder Tower.
TowerNetMessenger | prüft Turm-Anfragen | Nimmt Anfragen für Türme an, prüft und bucht sie und sagt es allen PCs an.
TowerSpawner | stellt Türme hin | Stellt Türme auf jedem PC hin, tauscht sie und nimmt sie weg.
TowerCatalog | Liste der Turmtypen (Asset) | Alle Turm-Steckbriefe in fester Reihenfolge. Übers Netz geht nur die Nummer.
TowerBase | ein stehender Turm | Wählt vor jedem Schuss das vorderste Monster in Reichweite und schießt im Takt.
TowerDefinition | Steckbrief (Asset) | Name, Bild, Prefab und Stufentabelle eines Turmtyps.
TowerLevelData | Werte einer Stufe | Eine Zeile der Stufentabelle: Preis, Reichweite, Schaden, Takt und Angriff.
TowerAttackStrategy | Angriff (abstrakt) | Gemeinsame Basis aller Angriffe (Strategy Pattern).
AreaTargetAttackStrategy | Angriff auf Fläche | Trifft alle Monster in einem Kasten um das Ziel.
ChainAttackStrategy | Angriff in Kette | Springt vom Ziel zu den nächsten Monstern, jeder Treffer schwächer.
SingleTargetAttackStrategy | Angriff auf eines | Trifft nur das Ziel.
TowerPanel | Fenster eines Turms | Fenster zu einem Turm: ausbilden, ausbauen, verkaufen, Werte und Skills. Es zeigt und fragt, der Host entscheidet.
TowerClassCard | Klassen-Karte | Eine Karte je Klasse im TowerPanel: Name, Bild und Preis. Ein Klick wählt die Klasse nur aus.
PriceButton | Knopf mit Preis | Knopf mit Preis und Münze. Reicht das Gold nicht, ist er gesperrt und nennt den Fehlbetrag.
TowerSkillSlot | ein Skill-Slot | Zeigt das Bild eines Skills und meldet die Maus an das TowerPanel.
SkillDefinition | Skill (abstrakt) | Gemeinsame Basis von Angriff und Effekt: Bild, Name, Beschreibung und GetValueText().
SendPanel | Fenster zum Senden | Zeigt je Monstertyp eine Karte und schickt den Kauf an den Host.
SendMonsterCardUI | eine Karte | Eine Karte im SendPanel: Preis, Vorrat und Bild eines Monstertyps.
MonsterNetMessenger | prüft Sende-Anfragen | Nimmt Anfragen zum Senden an, prüft Sitz, Vorrat und Gold und bucht sie auf dem Host.
SendStockBoard | Vorrat je Typ | Hält je Spieler und Monstertyp, wie viele noch gesendet werden können.
SendBuilding | Gebäude in der Welt | Marker am Sendegebäude. Weiß, zu welchem Rig es gehört.
MineBoard | Zahlen der Mine | Hält je Spieler die Miner, ihre Traglast und wie viele im Bau sind.
MineBuilding | Gebäude in der Welt | Marker an der Mine. Weiß, zu welchem Rig sie gehört.
MineClock | Takt der Mine | Schreibt Diamanten gut, sobald ein Miner ankommt, und schickt fertige Miner los.
MineDefinition | Steckbrief (Asset) | Preise, Grenzen und Zeiten der Mine an einer Stelle.
MineNetMessenger | prüft Käufe der Mine | Nimmt Käufe der Mine an, prüft sie und bucht sie auf dem Host.
MinerSpawner | stellt die Figuren | Stellt auf jedem PC für jeden Miner eine Figur ins Feld.
MinerView | eine Miner-Figur | Bewegt eine Miner-Figur zwischen Mine und Sendegebäude.
MinePanel | Fenster der Mine | Fenster der Mine: Miner, Traglast und Kacheln kaufen.
MineCard | eine Karte | Eine Karte im MinePanel mit Preis und Beschreibung.
GameClock | Ablauf der Runde | Wechselt zwischen Bauzeit und Welle und zählt die Runden.
MonsterSpawner | lässt Monster los | Hält die gekauften Monster, lässt sie als Welle los und stellt sie aufs Feld.
Monster | ein laufendes Monster | Läuft die Wegpunkte ab, nimmt Schaden und meldet sich ab. Zeigt seinen Namen.
WaveBoard | Zahlen der Welle | Hält je Spieler, wie viel Leben die Welle auf seinem Feld noch hat.
WavePanel | Anzeige oben Mitte | Zeigt Phase, Zeit, Runde und das Leben der Welle.
MonsterDefinition | Steckbrief (Asset) | Name, Prefab, Leben, Tempo, Preis, Einkommen und Beute eines Monstertyps.
MonsterCatalog | Liste der Monstertypen (Asset) | Alle 16 Monster-Steckbriefe in fester Reihenfolge. Übers Netz geht nur die Nummer.
MonsterSkill | Fähigkeit (abstrakt) | Platz für eine Sonderfähigkeit. Heute gibt es noch keine.
MonsterStatusEffect | laufender Effekt | Basis für einen Effekt, der gerade auf einem Monster liegt.
SlowEffect | bremst das Monster | Der laufende Brems-Effekt auf einem Monster.
SlowEffectDefinition | Steckbrief (Asset) | Dauer und Stärke der Bremse. Baut den SlowEffect.
StatusEffectDefinition | Steckbrief (abstrakt) | Basis aller Effekt-Steckbriefe.
MonsterState | enum | Alive oder Gone. So wird jedes Monster nur einmal verbucht.
RoundPhase | enum | Die zwei Phasen: BuildPhase und CombatPhase.
LivesBoard | Leben je Spieler | Hält die Leben jedes Spielers. Nur der Host schreibt.
MatchReferee | Regel des Matches | Nimmt Spieler ohne Leben aus dem Match und beendet es.
StatsBoard | Statistik je Spieler | Zählt Kills, Gold, Türme und mehr für die Endszene.
MatchSnapshot | Kopie für die Endszene | Hebt das Ergebnis auf, bevor das Netz abgeschaltet wird.
MatchExit | Ausgang aus dem Match | Sichert das Ergebnis, trennt das Netz und lädt die Endszene.
EndSceneController | Endszene | Schreibt das Ergebnis aus MatchSnapshot auf den Bildschirm.
DefeatPanel | Fenster: verloren | Erscheint, wenn der eigene Spieler ausgeschieden ist.
PlayerPanel | Anzeige oben links | Zeigt Name und Leben des eigenen Spielers.
MatchState | enum | Running oder Finished.
PlayerSeatBoard | wer sitzt wo | Ordnet jedem Spieler ein Feld zu und weiß, wer noch im Match ist.
Rig | ein Spielfeld | Hält alles, was zu einem Feld gehört: Raster, Weg, Monster, Türme und Figur.
SeatState | enum | Zustand eines Sitzes: Empty, Active oder Eliminated.
PlayerMotor | bewegt die Figur | Bewegt die Figur mit dem NavMeshAgent.
PlayerSpawner | stellt die Figuren auf | Stellt beim Start jedem Spieler seine Figur auf sein Feld.
ClickCommandInput | Rechtsklick | Rechtsklick: legt zuerst ein Werkzeug weg, sonst wird daraus ein Laufbefehl.
ClickMarker | Ring am Klick | Kurzer Ring an der Stelle, auf die geklickt wurde.
StrategyCamera | Kamera | Schwenken, Zoomen und zur eigenen Figur springen.
MainMenuController | Hauptmenü | Verbindet die Knöpfe des Hauptmenüs mit Session und Ladebildschirm.
LoadingScreenController | Ladebildschirm | Zeigt den Ladebalken, bis alle Spieler geladen haben.
SceneLoader | Asset für Szenen | Einzige Stelle, an der Szenen geladen werden.
SceneBootstrap | Start im Editor | Startet einen Host, wenn GameWorld direkt im Editor läuft.
ISessionService | Interface | Vertrag zwischen Menü und Netz: erstellen, beitreten, verlassen.
RelaySessionService | Session über Relay | Erstellt Sessions und tritt ihnen bei, über Unity Relay.
LobbyPlayer | ein Spieler der Lobby | Hält Name, Bereit-Haken und Ping eines Spielers. Leitet den Chat weiter.
LobbyPlayerSpawner | erzeugt LobbyPlayer | Erzeugt auf dem Host einen LobbyPlayer für jeden, der beitritt.
LobbyPanel | Spielerliste | Baut für jeden LobbyPlayer eine Zeile.
LobbyPlayerRow | eine Zeile | Eine Zeile der Liste: Name, Haken und Ping.
LobbyChat | Chat-Fenster | Zeigt den Chat und schickt eigene Zeilen ab.
HostOptionsPanel | Einstellungen vorab | Name, Weltname und Spielerzahl vor dem Start.
GameSettings | Einstellungen | Lautstärke und Maus-Empfindlichkeit, mit Speichern.
PanelFirstSelected | UI-Helfer | Wählt beim Öffnen eines Panels den ersten Knopf aus.
SelectOnHover | UI-Helfer | Wählt den Knopf aus, über dem die Maus steht.
SelectionGuard | UI-Helfer | Stellt die Auswahl wieder her, wenn ein Klick ins Leere sie löscht.
ActiveUiMode | ein Modus zur Zeit | Merkt sich, welches Fenster oder Werkzeug gerade dran ist.
IUiMode | Interface | Vertrag: Wer dran ist, kann sich mit ExitMode() beenden.
PanelBase | Basis der Fenster | Öffnen und Schließen für alle Fenster mit Logik.
PanelBlockerUI | Fläche hinter Fenstern | Ein Klick oder Rechtsklick neben das Fenster schließt es.
IngameMenuPanelUI | Menü mit Escape | Escape schließt erst das offene Fenster, dann öffnet es das Menü.
CardGrid | Bereich der Karten | Meldet, wenn die Maus den Bereich der Karten verlässt.
WorldLabelView | Name über dem Turm | Zeigt einen Text über einem Objekt in der Welt und dreht ihn zur Kamera.
DetailsView | Bild, Name, Text | Zeigt Bild, Name und Beschreibung im Fenster.
HudValueView | ein Wert mit Symbol | Zeigt einen Wert an und kennt kein Board.
BuildingSelector | Klick auf Gebäude | Öffnet das passende Fenster, wenn man ein eigenes Gebäude anklickt.
GameLog | Log-Datei | Schreibt Ereignisse und Fehler in eine Datei. Fast jede Klasse nutzt es.
Tool_MapLayout | Werkzeug im Editor | Zeichnet den Plan der Karte im Editor. Im Spiel tut es nichts.
'''

# Kurzschrift:  == id | system | Name des Bildes
#   .  ein Satz      PC: / HOST: Kaesten je Zone      F Klasse: Feld=Bedeutung; ...
#   L schluessel: A art B Methode, Methode     art: a aendert, l liest, e Event (A meldet an B), v erbt (A von B)
#   S Name | Satz | schluessel=Nummer ...      (ohne =Nummer: gehoert dazu, hat aber keine feste Reihenfolge)
#   V Klasse.Feld=Wert; ...                    (Beispielzahlen zum Schritt darueber)
BILDER = '''
== geld | geld | Gold, Diamanten, Kacheln
. Ein Board hält alles Geld. Andere Systeme zahlen ein oder aus.
PC: ResourcePanel HudValueView
HOST: ResourceBoard IncomeClock StatsBoard BuildGridNetMessenger TowerNetMessenger MonsterNetMessenger MineNetMessenger Monster MineClock
F ResourceBoard: Gold=Gold; Diamonds=Diamanten; Tiles=Kacheln; Income=Einkommen
F IncomeClock: _nextIncomeTime=nächste Zahlung
L bau: BuildGridNetMessenger a ResourceBoard TryPayTiles(), AddTiles()
L turm: TowerNetMessenger a ResourceBoard TryPayGold(), AddGold()
L send: MonsterNetMessenger a ResourceBoard TryPayGold(), AddIncome()
L mine: MineNetMessenger a ResourceBoard TryPayDiamonds(), AddTiles()
L beute: Monster a ResourceBoard AddGold()
L miner: MineClock a ResourceBoard AddDiamonds()
L takt: IncomeClock a ResourceBoard PayIncomeTick()
L stat: ResourceBoard a StatsBoard AddGoldEarned()
L ev: ResourceBoard e ResourcePanel RowChanged
L les: ResourcePanel l ResourceBoard GetRow()
L fort: ResourcePanel l IncomeClock GetProgress()
L zeig: ResourcePanel a HudValueView ShowValue()
S Ausgeben | Vier Stellen nehmen Geld. Beispiel: ein Turm für 50 und ein Slime für 25 Gold, dazu eine Kachel. | bau@0 turm@0 send mine@0
V ResourceBoard.Gold=300 → 225; ResourceBoard.Tiles=5 → 4; ResourceBoard.Income=0 → 4
S Einnehmen | Ein totes Monster bringt Gold. Ein Miner bringt Diamanten. | beute miner
V ResourceBoard.Gold=225 → 230; ResourceBoard.Diamonds=0 → 10
S Auszahlung | Alle 30 Sekunden kommt das Einkommen dazu. | takt=1 stat=2
V ResourceBoard.Gold=230 → 234; ResourceBoard.Income=4; IncomeClock._nextIncomeTime=+30 s
S Anzeige | Das Board meldet eine Änderung. Erst dann liest das Panel nach. | ev=1 les=2 zeig=3 fort
V ResourceBoard.Gold=234; ResourceBoard.Diamonds=10; ResourceBoard.Tiles=4; ResourceBoard.Income=4

== bauen | bauen | Eine Kachel legen
. Vom Klick bis zur Kachel, die alle sehen.
PC: BuildBarUI BuildModeController BuildGhost BuildOrderQueue PlayerMotor TilePanel BuildGrid TileView
HOST: BuildGridNetMessenger WaveBoard ResourceBoard StatsBoard
F BuildModeController: _activeTool=Werkzeug
F BuildOrderQueue: _orders=Aufträge
F BuildGrid: _grid=Zelle
F TileView: _tiles=Objekte
F ResourceBoard: Tiles=Kacheln
L tool: BuildBarUI a BuildModeController ToggleTileTool()
L geist: BuildModeController a BuildGhost ShowAt()
L auf: BuildModeController a BuildOrderQueue EnqueueOrder()
L lauf: BuildOrderQueue a PlayerMotor MoveTo()
L rpc: BuildOrderQueue a BuildGridNetMessenger RequestPlaceTileRpc()
L frei: BuildGridNetMessenger l WaveBoard IsCleared()
L zahl: BuildGridNetMessenger a ResourceBoard TryPayTiles(), AddTiles()
L stat: BuildGridNetMessenger a StatsBoard AddTilePlaced()
L grid: BuildGridNetMessenger a BuildGrid SetContent()
L view: BuildGridNetMessenger a TileView PlaceTile(), RemoveTile()
L open: BuildModeController a TilePanel OpenForTile()
L weg: TilePanel a BuildGridNetMessenger RequestRemoveTileRpc()
S Klicken | Slot wählen, dann auf die Zelle klicken. Der Auftrag kommt in die Liste. | tool=1 geist=2 auf=3
V BuildModeController._activeTool=Tile; BuildOrderQueue._orders=0 → 1
S Hinlaufen | Die Figur läuft hin. Erst bei Ankunft geht die Anfrage an den Host. | lauf=1 rpc=2
V BuildOrderQueue._orders=1 → 0
S Host prüft | Ist das eigene Feld leer? Ist eine Kachel da? Dann wird gebucht. | frei=1 zahl=2@0 stat=3
V ResourceBoard.Tiles=5 → 4
S Alle bauen | AnnouncePlaceTileRpc() läuft auf jedem PC. Jeder trägt die Kachel selbst ein. | grid=1 view=2@0
V BuildGrid._grid=Empty → Tile; TileView._tiles=+1
S Entfernen | Klick auf eine Kachel öffnet ihr Fenster. Die Kachel kommt zurück ins Board. | open=1 weg=2 zahl=3@1 grid=4 view=5@1
V ResourceBoard.Tiles=4 → 5; BuildGrid._grid=Tile → Empty; TileView._tiles=−1

== bauen-weg | bauen | Der Weg der Monster
. Die Kacheln sind der Weg. Er muss Eingang und Ausgang verbinden.
PC: DefaultPathBuilder PathConnectivity BuildGrid TileView
HOST: GameClock BuildGridNetMessenger MonsterSpawner RoutePlanner ResourceBoard TowerNetMessenger
F PathConnectivity: _distanceField=Schritte zum Ziel
F BuildGrid: _grid=Zellen; _lockedCells=feste Zellen
F BuildGridNetMessenger: _lastGoodPaths=letzter guter Weg
F RoutePlanner: _forkMemory=Gabelungen
L ein: DefaultPathBuilder l PathConnectivity GetEntryCell(), GetExitCell()
L leg: DefaultPathBuilder a BuildGrid SetContent(), LockCell()
L zeig: DefaultPathBuilder a TileView PlaceTile()
L pruef: GameClock a BuildGridNetMessenger EnforceValidPaths()
L ok: BuildGridNetMessenger l PathConnectivity IsPathValid()
L hat: PathConnectivity l BuildGrid HasTile()
L tint: BuildGridNetMessenger a TileView SetInvalidTint()
L geld: BuildGridNetMessenger a ResourceBoard AddTiles(), TryPayTiles()
L turm: BuildGridNetMessenger a TowerNetMessenger RemoveTowerWithRefund()
L route: MonsterSpawner l RoutePlanner BuildRoute()
L dist: RoutePlanner l PathConnectivity GetDistanceField()
L ort: RoutePlanner l BuildGrid TranslateToSurfacePos()
S Startweg | Beim Start liegt ein gerader Weg. Erste und letzte Zelle sind gesperrt. | ein=1 leg=2 zeig=3
V BuildGrid._lockedCells=2
S Prüfen | Vor jeder Welle: Hängen alle Kacheln zusammen? | pruef=1 ok=2 hat=3
S Reparieren | Ist der Weg kaputt, kommt der letzte gute Weg zurück. Ein Turm im Weg wird erstattet. | geld turm tint
S Route | Für jedes Monster entsteht eine Liste von Wegpunkten. | route=1 dist=2 ort=3
V PathConnectivity._distanceField=29, 28, 27 …

== tuerme | tuerme | Einen Turm stellen
. Die Figur läuft hin, der Host prüft, auf jedem PC stellt der TowerSpawner den Turm hin.
PC: BuildModeController BuildOrderQueue TowerPanel TowerSpawner TowerBase Rig BuildGrid WorldLabelView PathConnectivity
HOST: TowerNetMessenger TowerCatalog TowerDefinition TowerLevelData ResourceBoard StatsBoard
F TowerNetMessenger: _refundPercent=Erstattung
F TowerCatalog: _towerDefinitions=Steckbriefe
F TowerDefinition: _levelTable=Stufentabelle; _displayName=Name
F TowerLevelData: _goldCost=Preis
F ResourceBoard: Gold=Gold
F Rig: _spawnedTowers=Türme je Zelle
F BuildGrid: _grid=Zelle
L auf: BuildModeController a BuildOrderQueue EnqueueOrder()
L rpc: BuildOrderQueue a TowerNetMessenger RequestPlaceTowerRpc()
L weg: TowerNetMessenger l PathConnectivity IsPathValid()
L vor: BuildModeController l PathConnectivity IsPathValid()
L kat: TowerNetMessenger l TowerCatalog GetVillager()
L preis: TowerNetMessenger l TowerDefinition GetFirstLevelData(), GetTotalCost()
L gold: TowerNetMessenger l TowerLevelData GoldCost
L geld: TowerNetMessenger a ResourceBoard TryPayGold(), AddGold()
L stat: TowerNetMessenger a StatsBoard AddTowerBuilt()
L stell: TowerNetMessenger a TowerSpawner PlaceTower(), RemoveTower()
L typ: TowerSpawner l TowerCatalog TryGetDefinition()
L init: TowerSpawner a TowerBase Initialize()
L name: TowerBase a WorldLabelView Show()
L merk: TowerSpawner a Rig RegisterTower(), UnregisterTower()
L grid: TowerSpawner a BuildGrid SetContent()
L wo: TowerNetMessenger l Rig TryGetTower()
L mark: BuildModeController a TowerBase SetDemolishMark()
L ab: BuildModeController a TowerNetMessenger RequestRemoveTowerRpc()
L open: BuildModeController a TowerPanel OpenForTower()
L ab2: TowerPanel a TowerNetMessenger RequestRemoveTowerRpc()
S Auftrag | Die Vorschau ist nur gültig, wenn auch der Weg gültig ist. Nach dem Klick läuft die Figur hin und fragt an. | vor=1 auf=2 rpc=3
S Host prüft | Ist der Weg gültig? Reicht das Gold? Gebaut wird immer zuerst der Villager, er kostet 50. | weg=1 kat=2 preis=3@0 gold=3 geld=4@0 stat=5
V TowerLevelData._goldCost=50; ResourceBoard.Gold=1000 → 950
S Alle stellen | AnnouncePlaceTowerRpc() läuft auf jedem PC. Der TowerSpawner stellt den Turm hin, das Rig merkt ihn sich. | stell=1@0 typ=2 init=3 name=4 merk=5@0 grid=6
V Rig._spawnedTowers=+1; BuildGrid._grid=Empty → Tower; TowerDefinition._displayName=Villager
S Werkzeug Abriss | Der Turm unter der Maus wird gefärbt. Ein Klick reißt ihn ab, 70 Prozent von allem Bezahlten kommen zurück. | mark=1 ab=2 wo=3 preis=4@1 geld=4@1 stell=5@1 merk=6@1 grid=7
V TowerNetMessenger._refundPercent=0,7; ResourceBoard.Gold=950 → 985; Rig._spawnedTowers=−1; BuildGrid._grid=Tower → Empty
S Fenster | Oder im Fenster des Turms verkaufen. | open=1 ab2=2 wo=3 preis=4@1 geld=4@1 stell=5@1 merk=6@1 grid=7
V TowerNetMessenger._refundPercent=0,7; ResourceBoard.Gold=950 → 985; Rig._spawnedTowers=−1; BuildGrid._grid=Tower → Empty

== tuerme-ausbau | tuerme | Ausbilden und ausbauen
. Das TowerPanel fragt an, der Host prüft und bucht.
PC: TowerSpawner TowerBase TowerPanel Rig
HOST: TowerNetMessenger TowerCatalog TowerDefinition TowerLevelData ResourceBoard
F TowerBase: _currentLevel=Stufe
F TowerDefinition: _levelTable=Stufentabelle
F TowerLevelData: _goldCost=Preis
F ResourceBoard: Gold=Gold
L rpc: TowerPanel a TowerNetMessenger RequestTrainTowerRpc(), RequestUpgradeTowerRpc()
L wo: TowerNetMessenger l Rig TryGetTower()
L kat: TowerNetMessenger l TowerCatalog GetVillager(), TryGetDefinition()
L tab: TowerNetMessenger l TowerDefinition GetFirstLevelData(), TryGetLevelData()
L gold: TowerNetMessenger l TowerLevelData GoldCost
L geld: TowerNetMessenger a ResourceBoard TryPayGold()
L tausch: TowerNetMessenger a TowerSpawner TrainTower(), UpgradeTower()
L stufe: TowerSpawner a TowerBase SetLevel(), Initialize()
L lies: TowerBase l TowerDefinition TryGetLevelData()
L ev: TowerSpawner e TowerPanel TowerChanged
S Ausbilden | Aus dem Villager wird eine der vier Klassen. Der Host prüft und bucht, der TowerSpawner tauscht den Turm. | rpc=1@0 wo=2 kat=3 tab=4@0 gold=5 geld=6 tausch=7@0 stufe=8@1
V TowerBase._currentLevel=1
S Ausbauen | Der Turm steigt um eine Stufe, bis 5. Jede Stufe ist eine Zeile der Stufentabelle. | rpc=1@1 wo=2 tab=3@1 gold=4 geld=5 tausch=6@1 stufe=7@0 lies=8
V TowerBase._currentLevel=1 → 2
S Melden | TowerSpawner meldet die Änderung. Das TowerPanel hört zu und zeigt den neuen Stand. | ev=1

== tuerme-panel | tuerme | Das Turm-Fenster
. Der Villager zeigt die vier Klassen, eine Klasse ihren Ausbau. Verkaufen geht in beiden.
PC: BuildModeController TowerPanel TowerSpawner Rig TowerBase TowerCatalog TowerDefinition
HOST: TowerNetMessenger ResourceBoard
F TowerPanel: _cellPos=Zelle; _selectedTypeId=gewählte Klasse
F ResourceBoard: Gold=Gold
L open: BuildModeController a TowerPanel OpenForTower()
L turm: TowerPanel l Rig TryGetTower()
L wert: TowerPanel l TowerBase Definition, LevelData, CurrentLevel
L kat: TowerPanel l TowerCatalog GetVillager(), TryGetDefinition()
L stufe: TowerPanel l TowerDefinition TryGetLevelData(), GetFirstLevelData()
L gold: TowerPanel l ResourceBoard GetRow()
L ref: TowerPanel l TowerNetMessenger GetRefund()
L rpc: TowerPanel a TowerNetMessenger RequestTrainTowerRpc(), RequestUpgradeTowerRpc(), RequestRemoveTowerRpc()
L ev1: ResourceBoard e TowerPanel RowChanged
L ev2: TowerSpawner e TowerPanel TowerChanged
S Öffnen | Klick auf einen eigenen Turm. Das Panel merkt sich die Zelle und liest Turm, Preis und Erstattung. | open=1 turm=2 wert=3 kat=4 stufe=5 gold=6 ref=7
V TowerPanel._selectedTypeId=keine
S Anfragen | Ausbilden, Ausbauen und Verkaufen gehen als Anfrage an den Host. | rpc=1
V ResourceBoard.Gold=950
S Nachziehen | Ändert sich das Gold oder der Turm, melden sich Board und TowerSpawner. Das Panel zeichnet neu. | ev1=1 ev2=1 gold=2 wert=2@2

== tuerme-panel-teile | tuerme | Karten, Knöpfe, Skills
. Die Teile des Turm-Fensters. Gerechnet und entschieden wird nicht in ihnen.
PC: TowerPanel TowerClassCard PriceButton TowerSkillSlot DetailsView CardGrid TowerLevelData SkillDefinition TowerAttackStrategy StatusEffectDefinition
F TowerPanel: _selectedTypeId=gewählte Klasse
L karte: TowerPanel a TowerClassCard Setup(), RefreshDisplay()
L klick: TowerClassCard a TowerPanel SelectClass(), ShowClassInfo()
L knopf: TowerPanel a PriceButton ShowPrice(), ShowLocked()
L skills: TowerPanel l TowerLevelData GetSkills()
L preis: TowerClassCard l TowerLevelData GoldCost
L icon: TowerSkillSlot l SkillDefinition Icon
L slot: TowerPanel a TowerSkillSlot ShowSkill(), ShowEmpty()
L maus: TowerSkillSlot a TowerPanel ShowSkillInfo(), ShowTowerInfo()
L text: TowerPanel l SkillDefinition GetValueText()
L bild: TowerPanel a DetailsView Show()
L raus: CardGrid e TowerPanel MouseLeft
L v1: TowerAttackStrategy v SkillDefinition erbt
L v2: StatusEffectDefinition v SkillDefinition erbt
S Karten | Je Klasse entsteht eine Karte. Ein Klick wählt nur aus, erst der Knopf Train bildet aus. | karte=1 preis=2 klick=3
V TowerPanel._selectedTypeId=keine → Klasse
S Preis | Der PriceButton zeigt den Preis mit Münze oder nennt das fehlende Gold. | knopf=1
S Vorschau | Maus auf eine Karte zeigt die Werte der Klasse, Maus weg zeigt wieder den Turm. | klick=1@1 bild=2 raus=3
S Skills | Erst der Angriff, dann die Effekte beim Treffer. Maus auf einen Slot zeigt Text und Zahlen. | skills=1 slot=2 icon=3 maus=4 text=5 bild=6 v1 v2

== tuerme-angriff | tuerme | Ein Turm schießt
. Vor jedem Schuss wählt der Turm neu. Wie er trifft, sagt seine Strategie (Strategy Pattern).
HOST: TowerLevelData TowerBase Monster TowerAttackStrategy SingleTargetAttackStrategy AreaTargetAttackStrategy ChainAttackStrategy
F TowerBase: _focusedTarget=Ziel; _cooldownLeft=Zeit bis Schuss
F TowerLevelData: _range=Reichweite; _damage=Schaden; _fireInterval=Takt
F Monster: _currentHealth=Leben
L werte: TowerBase l TowerLevelData Range, FireInterval
L ziel: TowerBase l Monster IsAlive, NextWaypointIndex, DistanceToNextWaypoint
L schuss: TowerBase a TowerAttackStrategy Attack()
L treff: TowerBase a Monster TakeDamage(), ApplyStatusEffect()
L ein: SingleTargetAttackStrategy a TowerBase DealHit()
L fl: AreaTargetAttackStrategy a TowerBase DealHit()
L ke: ChainAttackStrategy a TowerBase DealHit()
L v1: SingleTargetAttackStrategy v TowerAttackStrategy erbt
L v2: AreaTargetAttackStrategy v TowerAttackStrategy erbt
L v3: ChainAttackStrategy v TowerAttackStrategy erbt
S Ziel wählen | Vor jedem Schuss neu: das vorderste Monster. Ohne Ziel sucht der Turm nur alle 0,1 s. | werte=1 ziel=2
V TowerLevelData._range=8; TowerLevelData._fireInterval=1; TowerBase._focusedTarget=null → Monster
S Schießen | Der Turm fragt seine Strategie. Die ruft DealHit() zurück. Beispiel: der Villager, 5 Schaden je Sekunde. | schuss=1 ein=2 treff=3 v1
V TowerLevelData._damage=5; TowerBase._cooldownLeft=0 → 1; Monster._currentHealth=65 → 60
S Andere Angriffe | Neue Art zu treffen? Eine neue Klasse, die von TowerAttackStrategy erbt. | fl ke v2 v3

== senden | senden | Ein Monster senden
. Das SendPanel fragt an, der Host prüft und bucht. Das Monster kommt mit der nächsten Welle.
PC: BuildBarUI BuildingSelector SendBuilding SendPanel SendMonsterCardUI DetailsView CardGrid
HOST: MonsterNetMessenger MonsterCatalog ResourceBoard SendStockBoard MonsterSpawner
F MonsterCatalog: _monsterDefinitions=Steckbriefe
F ResourceBoard: Gold=Gold; Income=Einkommen
F SendStockBoard: _stock=Vorrat; _nextRefillTimes=nächstes Auffüllen
F MonsterSpawner: _sendPools=gekauft
L leiste: BuildBarUI a SendPanel ToggleForBuilding()
L wer: BuildingSelector l SendBuilding Rig
L klick: BuildingSelector a SendPanel OpenForBuilding()
L typen: SendPanel l MonsterCatalog GetDefinitionCount(), TryGetDefinition()
L karte: SendMonsterCardUI a SendPanel RequestSendMonster(), ShowMonsterInfo()
L bild: SendPanel a DetailsView Show()
L raus: CardGrid e SendPanel MouseLeft
L rpc: SendPanel a MonsterNetMessenger RequestSendMonsterRpc()
L kat: MonsterNetMessenger l MonsterCatalog TryGetDefinition()
L vor: MonsterNetMessenger a SendStockBoard GetStock(), TryTakeFromStock()
L geld: MonsterNetMessenger a ResourceBoard TryPayGold(), AddIncome()
L pool: MonsterNetMessenger a MonsterSpawner AddToSendPool()
L ev1: ResourceBoard e SendPanel RowChanged
L ev2: SendStockBoard e SendPanel StockChanged
L les: SendPanel l SendStockBoard GetStock()
L neu: SendPanel a SendMonsterCardUI RefreshDisplay(), Setup()
S Karten bauen | Beim Start baut das Panel je Typ im Katalog eine Karte, heute 16. | typen=1 neu=2@1
S Öffnen | Zwei Wege: der Slot in der Leiste oder ein Klick auf das eigene Gebäude. | leiste wer=1 klick=2
S Ansehen | Maus auf eine Karte: Die Werte erscheinen. Maus weg: der Standardtext. | karte=1@1 bild=2 raus=3
S Host prüft | Gibt es den Typ, ist ein Stück im Vorrat, reicht das Gold? Beispiel: ein Slime für 25 Gold. | karte=1@0 rpc=2 kat=3 vor=4@0 geld=5@0
V ResourceBoard.Gold=300 → 275
S Buchen | Ein Stück geht aus dem Vorrat, das Einkommen steigt um 4, der Slime wartet auf die nächste Welle. | vor=1@1 geld=2@1 pool=3
V SendStockBoard._stock=10 → 9; ResourceBoard.Income=0 → 4; MonsterSpawner._sendPools=0 → 1; SendStockBoard._nextRefillTimes=+3 s
S Karten neu | Beide Boards melden sich. Das Panel zeichnet die Karten neu. | ev1=1 ev2=1 les=2 neu=3@0
V ResourceBoard.Gold=275; SendStockBoard._stock=9

== mine | mine | In der Mine kaufen
. Miner, Traglast und Kacheln kosten Diamanten.
PC: BuildBarUI BuildingSelector MineBuilding MinePanel MineCard
HOST: MineNetMessenger MineDefinition MineBoard ResourceBoard
F MineDefinition: _minerCostDiamonds=Preis Miner; _maxMiners=Höchstzahl
F MineBoard: MinersInBuild=im Bau; CarryLoad=Traglast
F ResourceBoard: Diamonds=Diamanten; Tiles=Kacheln
L leiste: BuildBarUI a MinePanel ToggleForMine()
L wer: BuildingSelector l MineBuilding Rig
L klick: BuildingSelector a MinePanel OpenForMine()
L karte: MineCard a MinePanel ShowCardInfo(), OnCardRightClicked()
L rpc: MinePanel a MineNetMessenger RequestBuyMinerRpc(), RequestBuyTileRpc(), RequestCancelMinerRpc()
L preis: MineNetMessenger l MineDefinition MinerCostDiamonds
L geld: MineNetMessenger a ResourceBoard TryPayDiamonds(), AddDiamonds(), AddTiles()
L bau: MineNetMessenger a MineBoard QueueMiner(), CancelMiner()
L ev1: MineBoard e MinePanel MineChanged
L ev2: ResourceBoard e MinePanel RowChanged
L les: MinePanel l MineBoard GetCarryLoad()
L neu: MinePanel a MineCard ShowPrice(), ShowMaximum()
S Öffnen | Zwei Wege: der Slot in der Leiste oder ein Klick auf die eigene Mine. | leiste wer=1 klick=2
S Miner kaufen | Linksklick auf die Karte. Der Host prüft Platz und Diamanten. Beispiel: 50 Diamanten. | rpc=1@0 preis=2 geld=3@0 bau=4@0
V MineDefinition._minerCostDiamonds=50; MineDefinition._maxMiners=6; ResourceBoard.Diamonds=60 → 10; MineBoard.MinersInBuild=0 → 1
S Kachel kaufen | Derselbe Weg. Am Ende steigt die Zahl der Kacheln. | rpc=1@1 geld=2@0,2
V ResourceBoard.Diamonds=60 → 10; ResourceBoard.Tiles=5 → 6
S Karten neu | Die Boards melden sich. Das Panel rechnet die Preise neu. | ev1=1 ev2=1 les=2 neu=3
V ResourceBoard.Diamonds=10; MineBoard.CarryLoad=10
S Abbrechen | Rechtsklick auf die Miner-Karte bricht ab. Der Preis kommt zurück. | karte=1@1 rpc=2@2 bau=3@1 geld=4@1
V MineBoard.MinersInBuild=1 → 0; ResourceBoard.Diamonds=10 → 60

== mine-miner | mine | Ein Miner arbeitet
. Der Host zählt die Zeit. Die Figuren laufen auf jedem PC nur zur Ansicht.
PC: MinerSpawner MinerView Rig
HOST: MineClock MineBoard MineDefinition ResourceBoard
F MineClock: _nextDeliveryTimes=Lieferzeiten
F MineBoard: _placedMiners=Miner im Feld; MinersInBuild=im Bau; CarryLoad=Traglast
F MineDefinition: _walkSeconds=ein Weg; _digSeconds=Graben
F ResourceBoard: Diamonds=Diamanten
L fertig: MineClock a MineBoard FinishMiner()
L holen: MineClock l MineBoard GetMiner(), GetCarryLoad()
L gut: MineClock a ResourceBoard AddDiamonds()
L takt: MineClock l MineDefinition RoundTripSeconds
L zahl: MinerSpawner l MineBoard GetMinerCount(), GetMiner()
L punkte: MinerSpawner l Rig GetMinerStartPoint()
L weg: MinerSpawner l MineDefinition WalkSeconds
L figur: MinerSpawner a MinerView Initialize()
S Fertig gebaut | Nach 10 Sekunden ist der Miner fertig und steht im Feld. | fertig=1
V MineBoard.MinersInBuild=1 → 0; MineBoard._placedMiners=1 → 2
S Figur | Jeder PC sieht den neuen Miner im Board und stellt selbst eine Figur auf. | zahl=1 punkte=2 weg=3 figur=4
V MineBoard._placedMiners=2; MineDefinition._walkSeconds=5,5
S Liefern | Ein Umlauf dauert 5,5 + 5,5 + 1 = 12 Sekunden. Jedes Mal kommen 10 Diamanten. | holen=1 gut=2 takt=3
V MineDefinition._walkSeconds=5,5; MineDefinition._digSeconds=1; MineBoard.CarryLoad=10; ResourceBoard.Diamonds=10 → 20; MineClock._nextDeliveryTimes=+12 s

== welle | welle | Ablauf einer Welle
. Von der Bauzeit bis das letzte Monster weg ist.
PC: WavePanel SendPanel PlayerPanel
HOST: GameClock MonsterNetMessenger MonsterSpawner WaveBoard LivesBoard Monster BuildGridNetMessenger TowerBase ResourceBoard MatchReferee
F GameClock: _phase=Phase; _roundNumber=Runde; _phaseEndTime=Ende Bauzeit; _livingMonsters=noch übrig
F MonsterSpawner: _sendPools=gekauft
F WaveBoard: StartHealth=Anfang; HealthLeft=übrig
F LivesBoard: _playerLives=Leben
F Monster: _currentHealth=sein Leben; _state=lebt oder weg; _waypoints=sein Weg; _monsterStatusEffects=Effekte
L send: SendPanel a MonsterNetMessenger RequestSendMonsterRpc()
L pool: MonsterNetMessenger a MonsterSpawner AddToSendPool()
L valid: GameClock a BuildGridNetMessenger EnforceValidPaths()
L release: GameClock a MonsterSpawner ReleaseWave()
L report: MonsterSpawner a GameClock ReportMonstersReleased()
L start: MonsterSpawner a WaveBoard StartWave()
L init: MonsterSpawner a Monster InitializeMonster()
L hit: TowerBase a Monster TakeDamage()
L health: Monster a WaveBoard RemoveHealth()
L gone: Monster a GameClock ReportMonsterGone()
L gold: Monster a ResourceBoard AddGold()
L lives: Monster a LivesBoard DeductLives()
L evref: LivesBoard e MatchReferee LivesChanged
L evpan: LivesBoard e PlayerPanel LivesChanged
L rclock: WavePanel l GameClock GetPhase(), GetRoundNumber()
L rwave: WavePanel l WaveBoard GetRow(), IsCleared()
S Start | Die Bauzeit ist um. GameClock startet die Welle, MonsterSpawner lässt sie los. Beispiel: 3 Slimes mit je 65 Leben. | send=1 pool=2 valid=3 release=4 report=5 start=6
V GameClock._phase=CombatPhase; GameClock._roundNumber=1; GameClock._livingMonsters=3; MonsterSpawner._sendPools=3 → 0; WaveBoard.StartHealth=195; WaveBoard.HealthLeft=195
S Laufen | Alle 0,5 Sekunden kommt ein Monster. Türme treffen es. Beispiel: ein Treffer eines Villagers mit 5 Schaden. | init=1 hit=2 health=3
V Monster._currentHealth=65 → 60; Monster._state=Alive; WaveBoard.StartHealth=195; WaveBoard.HealthLeft=195 → 190
S Getötet | Nach 12 weiteren Treffern hat das Monster kein Leben mehr. Es meldet sich ab und bringt 5 Gold. | hit=1 health=2 gone=3 gold=4
V Monster._currentHealth=0; Monster._state=Gone; WaveBoard.StartHealth=195; WaveBoard.HealthLeft=190 → 130; GameClock._livingMonsters=3 → 2
S Durchgekommen | Das zweite Monster erreicht das Ziel und kostet 1 Leben. Steht _livingMonsters auf 0, beginnt wieder die Bauzeit. | gone=1 health=2 lives=3 evref=4 evpan=4
V Monster._currentHealth=65; Monster._state=Gone; WaveBoard.StartHealth=195; WaveBoard.HealthLeft=130 → 65; GameClock._livingMonsters=2 → 1; LivesBoard._playerLives=20 → 19
S Anzeige | WavePanel fragt in jedem Bild nach und ändert nichts. Beispiel: Es zeigt „65 / 195“ und „Round 1“. | rclock=1 rwave=2
V GameClock._phase=CombatPhase; GameClock._roundNumber=1; WaveBoard.StartHealth=195; WaveBoard.HealthLeft=65

== welle-monster | welle | Monster und Effekte
. Ein Monster bekommt seine Werte aus dem Steckbrief. Türme können Effekte auflegen.
PC: WorldLabelView
HOST: MonsterSpawner MonsterCatalog MonsterDefinition MonsterSkill Monster TowerBase StatusEffectDefinition SlowEffectDefinition MonsterStatusEffect SlowEffect
F MonsterCatalog: _monsterDefinitions=Steckbriefe
F MonsterDefinition: _maxHealth=Leben; _moveSpeed=Tempo; _bounty=Beute; _displayName=Name
F Monster: _currentHealth=Leben; _moveSpeed=Tempo; _monsterStatusEffects=Effekte
F SlowEffectDefinition: _speedMultiplier=Bremse
F StatusEffectDefinition: _duration=Dauer; _stackable=stapelbar
L kat: MonsterSpawner l MonsterCatalog TryGetDefinition()
L leben: MonsterSpawner l MonsterDefinition MaxHealth, MonsterPrefab
L init: MonsterSpawner a Monster InitializeMonster()
L werte: Monster l MonsterDefinition MoveSpeed, MaxHealth
L skill: Monster a MonsterSkill OnSpawn()
L typ: Monster l MonsterCatalog TryGetDefinition()
L name: Monster a WorldLabelView Show()
L auf: TowerBase a Monster ApplyStatusEffect()
L bau: Monster a StatusEffectDefinition BuildEffect()
L neu: SlowEffectDefinition a SlowEffect new SlowEffect()
L tick: Monster a MonsterStatusEffect Tick()
L mal: Monster l MonsterStatusEffect GetSpeedMultiplier()
L v1: SlowEffectDefinition v StatusEffectDefinition erbt
L v2: SlowEffect v MonsterStatusEffect erbt
S Steckbrief | Der Host holt den Steckbrief aus dem Katalog. Beim Erscheinen kopiert das Monster die Werte. Beispiel: der Slime. | kat=1 leben=2 init=3 werte=4 skill=5
V MonsterDefinition._maxHealth=65; MonsterDefinition._moveSpeed=1,5; MonsterDefinition._bounty=5; Monster._currentHealth=65; Monster._moveSpeed=1,5
S Name zeigen | Auf jedem PC schlägt das Monster seinen Typ im Katalog nach und zeigt Namen und Farbe. | typ=1 name=2
V MonsterDefinition._displayName=Slime
S Effekt auflegen | Der Steckbrief baut den Effekt. Ist die Höchstzahl erreicht, fliegt der schwächste, ein schwächerer neuer ändert nichts. Der Slow stapelt nicht. | auf=1 bau=2 neu=3 v1
V SlowEffectDefinition._speedMultiplier=0,5; StatusEffectDefinition._duration=2 s; StatusEffectDefinition._stackable=aus; Monster._monsterStatusEffects=0 → 1
S Bremsen | In jedem Bild fragt das Monster seine Effekte. Beispiel: Tempo 1,5 mal 0,5 ergibt 0,75. | tick=1 mal=2 v2
V Monster._moveSpeed=1,5 · 0,5 = 0,75; Monster._monsterStatusEffects=1

== leben | leben | Ein Spieler scheidet aus
. MatchReferee hört auf die Leben und räumt bei 0 das Feld.
PC: PlayerPanel DefeatPanel
HOST: Monster LivesBoard MatchReferee PlayerSeatBoard GameClock MonsterSpawner Rig TowerNetMessenger BuildGridNetMessenger
F LivesBoard: _playerLives=Leben
F MatchReferee: _seatResults=Platz und Runde; _matchState=läuft oder zu Ende
F PlayerSeatBoard: _seatStates=Zustand
F GameClock: _roundNumber=Runde
L ab: Monster a LivesBoard DeductLives()
L ev1: LivesBoard e MatchReferee LivesChanged
L ev2: LivesBoard e PlayerPanel LivesChanged
L raus: MatchReferee a PlayerSeatBoard TryEliminateSeat()
L runde: MatchReferee l GameClock GetRoundNumber()
L pool: MatchReferee a MonsterSpawner ClearSendPool()
L mon: MatchReferee a Rig RemoveAllMonsters(), RemovePlayerFigure()
L turm: MatchReferee a TowerNetMessenger RemoveAllTowers()
L kach: MatchReferee a BuildGridNetMessenger RemoveAllTiles()
L ev3: PlayerSeatBoard e DefeatPanel SeatStateChanged
L frag: DefeatPanel l MatchReferee GetMatchState()
S Leben verlieren | Ein Monster kommt durch. Das Board meldet es an zwei Zuhörer. | ab=1 ev1=2 ev2=2
V LivesBoard._playerLives=1 → 0
S Ausscheiden | Bei 0 Leben ist der Sitz raus. Platz und Runde werden notiert. Beispiel: zwei Spieler, Runde 4. | raus=1 runde=2
V PlayerSeatBoard._seatStates=Active → Eliminated; GameClock._roundNumber=4; MatchReferee._seatResults=Platz 2, Runde 4
S Feld räumen | Alles auf dem Feld verschwindet, in dieser Reihenfolge. Die Türme mit einer einzigen Nachricht. | pool=1 mon=2 turm=3 kach=4
S Fenster | Nur wenn das Match weiterläuft, erscheint das DefeatPanel. | ev3=1 frag=2
V PlayerSeatBoard._seatStates=Eliminated; MatchReferee._matchState=Running

== leben-ende | leben | Match-Ende und Endszene
. Es gibt einen einzigen Ausgang: MatchExit. Er sichert erst, dann trennt er das Netz.
PC: IngameMenuPanelUI DefeatPanel MatchExit ActiveUiMode MatchSnapshot SceneLoader EndSceneController
HOST: MatchReferee GameClock LivesBoard ResourceBoard StatsBoard
F MatchSnapshot: Results=Ergebnisse; FinalRound=Runde
F MatchReferee: _matchState=läuft oder zu Ende; _seatResults=Plätze
F StatsBoard: MonstersKilled=getötet; GoldEarned=verdient
F LivesBoard: _playerLives=Leben
L ev: MatchReferee e MatchExit MatchFinished
L q1: DefeatPanel a MatchExit LeaveToEndScene()
L q2: IngameMenuPanelUI a MatchExit LeaveToEndScene()
L zu: MatchExit a ActiveUiMode CloseCurrent()
L runde: MatchExit l GameClock GetRoundNumber()
L cap: MatchExit a MatchSnapshot Capture()
L s1: MatchSnapshot l LivesBoard GetLives()
L s2: MatchSnapshot l ResourceBoard GetRow()
L s3: MatchSnapshot l StatsBoard GetRow()
L s4: MatchSnapshot l MatchReferee GetSeatResult()
L load: MatchExit a SceneLoader Load()
L erg: EndSceneController l MatchSnapshot Results, FinalRound
L menu: EndSceneController a SceneLoader Load()
S Drei Auslöser | Das Match ist vorbei, oder der Spieler klickt auf Quit. | ev q1 q2
V MatchReferee._matchState=Running → Finished
S Sichern | Erst das Ergebnis sichern, dann das Netz trennen. | zu=1 runde=2 cap=3
V MatchSnapshot.FinalRound=4
S Boards ablesen | MatchSnapshot liest alle Boards. Nach dem Trennen sind sie weg. | s1=1 s4=2 s2=3 s3=4
V LivesBoard._playerLives=2; MatchReferee._seatResults=Platz 1; StatsBoard.MonstersKilled=12; MatchSnapshot.Results=2 Spieler
S Endszene | Die Endszene liest nur noch MatchSnapshot. | load=1 erg=2 menu=3
V MatchSnapshot.Results=2 Spieler; MatchSnapshot.FinalRound=4

== sitze | sitze | Wer sitzt wo, und was gehört dazu
. PlayerSeatBoard kennt die Spieler. Rig kennt das Feld.
PC: DefeatPanel
HOST: BuildGridNetMessenger TowerNetMessenger MineNetMessenger MonsterNetMessenger MonsterSpawner PlayerSpawner PlayerSeatBoard Rig MatchReferee Monster
F PlayerSeatBoard: _assignedClients=Spieler je Feld; _seatStates=Zustand; _rigs=die Felder
F Rig: _grid=BuildGrid; _view=TileView; _connectivity=PathConnectivity; _router=RoutePlanner; _monsters=Monster hier; _figure=Figur
L w1: BuildGridNetMessenger l PlayerSeatBoard TryGetActiveRigId()
L w2: TowerNetMessenger l PlayerSeatBoard TryGetActiveRigId()
L w3: MineNetMessenger l PlayerSeatBoard TryGetActiveRigId()
L w4: MonsterNetMessenger l PlayerSeatBoard TryGetActiveRigId()
L ziel: MonsterSpawner l PlayerSeatBoard GetSendTarget()
L id: PlayerSpawner l PlayerSeatBoard GetRigId()
L fig: PlayerSpawner a Rig SetPlayerFigure()
L an: MonsterSpawner a Rig RegisterMonster()
L ab: Monster a Rig UnregisterMonster()
L raus: MatchReferee a PlayerSeatBoard TryEliminateSeat()
L leer: MatchReferee a Rig RemoveAllMonsters()
L weg: Rig a Monster RemoveWithoutReward()
L ev: PlayerSeatBoard e DefeatPanel SeatStateChanged
S Wer fragt? | Jede Anfrage beginnt gleich: Welches Feld gehört dir, und spielst du noch? | w1 w2 w3 w4
V PlayerSeatBoard._assignedClients=Client 0 → Feld 1; PlayerSeatBoard._seatStates=Active
S Figur aufstellen | Beim Start bekommt jedes Feld seine Figur. | id=1 fig=2
V Rig._figure=null → Figur
S Monster zählen | Das Board nennt das Sendeziel. Jedes Monster meldet sich dort an und wieder ab. | ziel=1 an=2 ab=3
V Rig._monsters=0 → 1 → 0
S Feld räumen | Scheidet ein Spieler aus, nimmt das Rig alle Monster weg. | raus=1 leer=2 weg=3 ev
V PlayerSeatBoard._seatStates=Active → Eliminated; Rig._monsters=5 → 0

== figur | figur | Laufen und Schauen
. Jeder PC steuert nur die eigene Figur und die eigene Kamera.
PC: IngameMenuPanelUI ClickCommandInput ActiveUiMode ClickMarker StrategyCamera PlayerMotor BuildOrderQueue
HOST: PlayerSpawner PlayerSeatBoard Rig
F PlayerMotor: _agent=NavMeshAgent
F StrategyCamera: _ownFigure=eigene Figur
F BuildOrderQueue: _orders=Aufträge
F Rig: _spawnPoint=Startpunkt; _figure=Figur
L id: PlayerSpawner l PlayerSeatBoard GetRigId(), TryGetRig()
L ort: PlayerSpawner a Rig GetPlayerSpawnPoint(), SetPlayerFigure()
L warp: PlayerSpawner a PlayerMotor WarpToSpawnRpc()
L zu1: ClickCommandInput l IngameMenuPanelUI IsOpen
L weg: ClickCommandInput a ActiveUiMode CloseCurrent()
L stop: ClickCommandInput a BuildOrderQueue CancelAllOrders()
L geh: ClickCommandInput a PlayerMotor MoveTo()
L ring: ClickCommandInput a ClickMarker Instantiate()
L bau: BuildOrderQueue a PlayerMotor MoveTo()
L zu2: StrategyCamera l IngameMenuPanelUI IsOpen
L folg: StrategyCamera l PlayerMotor IsOwner, transform
S Aufstellen | Der Host stellt jedem Spieler seine Figur auf sein Feld. | id=1 ort=2 warp=3
V Rig._figure=null → Figur
S Erst weglegen | Liegt ein Werkzeug in der Hand, legt der erste Rechtsklick es nur weg. Erst der nächste läuft. | zu1=1 weg=2
S Rechtsklick | Ein Laufbefehl löscht alle Bau-Aufträge. Beispiel: 3 Aufträge. | zu1=1 stop=2 geh=3 ring=4
V BuildOrderQueue._orders=3 → 0
S Bau-Auftrag | Ohne Rechtsklick führt die Bauliste die Figur. | bau=1
V BuildOrderQueue._orders=3 → 2
S Kamera | Die Kamera sucht die eigene Figur und springt zu ihr. | zu2=1 folg=2
V StrategyCamera._ownFigure=gefunden

== menue | menue | Vom Menü ins Match
. Das Menü kennt nur den Vertrag ISessionService, nicht Relay selbst.
PC: HostOptionsPanel MainMenuController LobbyPanel ISessionService RelaySessionService LoadingScreenController SceneLoader
F HostOptionsPanel: _playerLimit=Spielerzahl
F RelaySessionService: _session=Session
F LoadingScreenController: _displayedProgress=Balken
F SceneLoader: _sceneNames=Szenen
L opt: MainMenuController a HostOptionsPanel SetUpEntrance()
L solo: MainMenuController a ISessionService StartSolo(), Create(), Join()
L impl: RelaySessionService v ISessionService erbt
L lobby: MainMenuController a LobbyPanel SetMaxPlayers(), RefreshRoleView()
L lade: MainMenuController a LoadingScreenController BeginNetworkLoad(), WatchNetwork()
L szene: LoadingScreenController a SceneLoader LoadNetwork()
L ende: ISessionService e MainMenuController SessionEnded
S Allein spielen | Ein eigener Host ohne Lobby, dann direkt ins Match. | opt=1 solo=2@0 lade=3@0 szene=4
V HostOptionsPanel._playerLimit=1
S Welt erstellen | Create() meldet sich an, erstellt die Session und liefert den Code. WatchNetwork() hört ab dann auf das Netz. | opt=1 solo=2@1 lade=3@1 lobby=4 impl
V HostOptionsPanel._playerLimit=4; RelaySessionService._session=null → Session
S Match starten | Der Host drückt Start. Alle laden GameWorld. | lade=1@0 szene=2
V LoadingScreenController._displayedProgress=0 → 1; SceneLoader._sceneNames=GameWorld
S Verbindung weg | Bricht die Session ab, zeigt das Menü wieder den Mehrspieler-Bereich. | ende=1
V RelaySessionService._session=Session → null

== menue-lobby | menue | In der Lobby
. Für jeden Spieler gibt es ein LobbyPlayer-Objekt im Netz. Nur der Host schreibt hinein.
PC: HostOptionsPanel LobbyPanel LobbyPlayerRow LobbyChat PlayerPanel
HOST: LobbyPlayerSpawner LobbyPlayer
F LobbyPlayer: _playerName=Name; _isReady=bereit; _pingMs=Ping
F LobbyPanel: _rows=Zeilen
F LobbyChat: _lines=Verlauf
L spawn: LobbyPlayerSpawner a LobbyPlayer Instantiate()
L name: LobbyPlayer l HostOptionsPanel PLAYER_NAME_KEY
L reg: LobbyPlayer a LobbyPanel Register(), Unregister()
L bind: LobbyPanel a LobbyPlayerRow Bind()
L ready: LobbyPanel a LobbyPlayer SetReadyServerRpc()
L ev: LobbyPlayer e LobbyPlayerRow OnValueChanged
L chat: LobbyChat a LobbyPlayer SendChatMessageServerRpc()
L show: LobbyPlayer a LobbyChat Show()
L own: PlayerPanel l LobbyPlayer FindOwnLobbyPlayer()
S Beitreten | Ein Spieler kommt dazu. Auf jedem PC entsteht eine neue Zeile. | spawn=1 name=2 reg=3@0 bind=4
V LobbyPlayer._playerName=Isor; LobbyPanel._rows=1 → 2
S Bereit | Klick auf Ready. Die Zeile hört auf den Wert und setzt den Haken. | ready=1 ev=2
V LobbyPlayer._isReady=false → true
S Chat | Die Zeile geht an den Host und von dort an alle. | chat=1 show=2
V LobbyChat._lines=+1
S Name im Match | LobbyPlayer lebt im Match weiter. So kennt PlayerPanel den Namen. | own=1
V LobbyPlayer._playerName=Isor

== fenster | fenster | Nur ein Fenster zur Zeit
. ActiveUiMode merkt sich, wer dran ist. Wer neu kommt, schließt den Alten.
PC: BuildModeController ClickCommandInput PanelBase IngameMenuPanelUI PanelBlockerUI ActiveUiMode IUiMode TilePanel TowerPanel SendPanel MinePanel
F ActiveUiMode: _currentMode=wer dran ist
F PanelBase: _panelRoot=das Fenster
L claim: PanelBase a ActiveUiMode Claim(), Release()
L werk: BuildModeController a ActiveUiMode Claim(), Release()
L esc: IngameMenuPanelUI a ActiveUiMode CloseCurrent(), Claim()
L neben: PanelBlockerUI a ActiveUiMode CloseCurrent()
L rechts: ClickCommandInput a ActiveUiMode CloseCurrent()
L exit: ActiveUiMode a IUiMode ExitMode()
L v1: PanelBase v IUiMode erbt
L v2: BuildModeController v IUiMode erbt
L v3: IngameMenuPanelUI v IUiMode erbt
L p1: TilePanel v PanelBase erbt
L p2: TowerPanel v PanelBase erbt
L p3: SendPanel v PanelBase erbt
L p4: MinePanel v PanelBase erbt
S Fenster öffnen | Beispiel: MinePanel geht auf, während das Werkzeug aktiv ist. Das Werkzeug wird beendet. | claim=1@0 exit=2
V ActiveUiMode._currentMode=Werkzeug → MinePanel
S Werkzeug nehmen | Auch ein Werkzeug ist ein Modus. Es schließt ein offenes Fenster. | werk=1@0 exit=2
V ActiveUiMode._currentMode=MinePanel → Werkzeug
S Schließen | Escape, Klick oder Rechtsklick neben das Fenster. Auch ein Werkzeug legt der Rechtsklick weg. | esc=1@0 neben=1 rechts=1 exit=2
V ActiveUiMode._currentMode=MinePanel → null
S Wer erbt? | Ein neues Fenster erbt von PanelBase. Öffnen und Schließen bringt es dann schon mit. | p1 p2 p3 p4 v1
S Der Vertrag | Wer IUiMode erfüllt, kann beendet werden. | v1 v2 v3

== fenster-teile | fenster | Bausteine der Fenster
. Kleine Teile, die mehrere Fenster benutzen.
PC: ResourcePanel PlayerPanel HudValueView SendPanel MinePanel DetailsView CardGrid BuildingSelector SendBuilding MineBuilding
L w1: ResourcePanel a HudValueView ShowValue()
L w2: PlayerPanel a HudValueView ShowValue()
L d1: SendPanel a DetailsView Show()
L d2: MinePanel a DetailsView Show()
L c1: CardGrid e SendPanel MouseLeft
L c2: CardGrid e MinePanel MouseLeft
L o1: BuildingSelector a SendPanel OpenForBuilding()
L o2: BuildingSelector a MinePanel OpenForMine()
L r1: BuildingSelector l SendBuilding Rig
L r2: BuildingSelector l MineBuilding Rig
S Ein Wert | HudValueView zeigt nur, was es bekommt. | w1 w2
S Die Details | Bild, Name und Text. Verlässt die Maus die Karten, kommt der Standardtext. | c1 c2 d1 d2
S Gebäude anklicken | Der Klick fragt: Welches Gebäude, und gehört es mir? | r1=1 o1=2 r2=1 o2=2

== muster | - | Wohin gehört mein neues Skript?
. Fast jedes System hat diese fünf Stationen. Das Beispiel: einen Miner kaufen.
PC: MinePanel HudValueView ResourcePanel
HOST: MineNetMessenger MineBoard
R MinePanel: Panel: fragt an
R MineNetMessenger: NetMessenger: prüft
R MineBoard: Board: hält die Zahlen
R ResourcePanel: Panel: hört das Event
R HudValueView: View: zeigt nur an
F MineBoard: MinersInBuild=im Bau; _placedMiners=Miner im Feld
L p: MinePanel a MineNetMessenger RequestBuyMinerRpc()
L n: MineNetMessenger a MineBoard QueueMiner()
L e: MineBoard e ResourcePanel MineChanged
L r: ResourcePanel l MineBoard GetReadyMinerCount()
L v: ResourcePanel a HudValueView ShowValue()
S Der Weg | Immer dieselbe Runde: fragen, prüfen, schreiben, melden, zeigen. | p=1 n=2 e=3 r=4 v=5
V MineBoard.MinersInBuild=0 → 1
'''

# Muster-Tabelle: Was baue ich? | Endung | Ordner | Vorbild | Aufgabe
MUSTER = '''
Ein Fenster mit Knöpfen | Panel | HUD | MinePanel | Zeigt an und schickt Anfragen. Entscheidet nichts.
Anfragen an den Host | NetMessenger | Ordner des Systems | MineNetMessenger | Prüft die Anfrage und bucht sie. Hält keine Zahlen.
Zahlen je Spieler | Board | GameState oder Ordner des Systems | MineBoard | Hält Werte. Nur der Host schreibt. Meldet mit einem Event.
Etwas mit Zeit | Clock | wie das Board | MineClock | Schaut auf die Uhr und ruft das Board.
Nur Anzeige | View | HUD | HudValueView | Zeigt, was es bekommt. Kennt kein Board.
Liste aller Typen | Catalog | Ordner des Systems | TowerCatalog | Asset mit allen Steckbriefen. Der Platz in der Liste ist die Nummer fürs Netz.
Feste Werte eines Typs | Definition | Ordner des Systems | MineDefinition | Asset (ScriptableObject). Ändert sich im Match nie.
Figuren erzeugen | Spawner | Ordner des Systems | MinerSpawner | Stellt Objekte in die Welt.
'''

# Paare, die bewusst nicht gezeichnet sind, in jedem Bild: A>B
IMMER_WEG = '''
'''
