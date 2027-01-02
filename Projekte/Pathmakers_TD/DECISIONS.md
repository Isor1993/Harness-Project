# DECISIONS.md — Entscheidungen Pathmakers TD

Ownership: Nur Entscheidungen zum Spielkonzept Pathmakers TD
(Arbeitstitel; Weg-Bau-Tower-Defense, seit dem 2026-10-20 das
Semester-Spiel des Moduls 5FSC0XD101_P) — was entschieden wurde,
warum, und welche
Alternativen verworfen wurden. Kein Plan (ROADMAP), keine
Design-Absicht (GDD), kein Ereignis. Die Wahl zwischen den
Semester-Konzepten gehört der Uni-Schicht.
Format: `## JJJJ-MM-TT — Titel` mit **Was** / **Warum** / **Verworfen**.
Älteste oben, wie in einer Chronik.

## 2026-10-13 — Eigene Schicht und Arbeitstitel „Isor's Detour"

Was: Die Weg-Bau-TD bekommt eine eigene Projekt-Schicht
`Projekte/Isors_Detour/` mit GDD, DECISIONS und ROADMAP. Arbeitstitel
ist **Isor's Detour**; der Store-Name wird erst vor einem Release
entschieden.
Warum: Das Konzept wird parallel zu Isor's Outbreak bis zum vollen GDD
ausgearbeitet (`Uni/DECISIONS.md` → „2026-10-13 — Zwei Konzepte
parallel bis zur Wahl der Dozentin"); ein eigenes Konzept braucht eine
eigene Schicht (`Kern/DOC_RULES.md`, Abschnitt 10). „Detour" (Umweg)
beschreibt den Kern: Die Spieler bauen den Monstern den Umweg selbst.
Der Name stellt das Spiel in die Reihe „Isor's …".
Verworfen: das Konzept als Variante in der Outbreak-Schicht führen
(zwei Spiele in einer Schicht wären nicht getrennt herausnehmbar).

## 2026-10-16 — Versus mit Income-Senden als Kernmodus

Was: Isor's Detour ist ein Versus-Spiel für bis zu vier Spieler: Jeder
baut nur auf seinem eigenen Gebiet derselben Karte, feste Wellen laufen
bei allen, und mit verdientem Einkommen schicken sich die Spieler
zusätzliche Monster. Solo ist ein Übungsmodus — dieselbe Partie gegen
eine einfache Sende-KI. Team-Varianten (2v2) sind mögliche Erweiterung,
nicht Teil der ersten Version. Gebaut wird von Anfang an
multiplayer-tauglich.
Warum: Den Wiederspielwert erzeugt der Gegner — eine Karte trägt viele
Partien, der Content-Bedarf bleibt klein. Als reines Solo-Spiel hätte
das Konzept nach Isors Einschätzung zu wenig Spielspaß und bräuchte
viel Hand-Content (es müsste eher wie Isle of Arrows gebaut werden).
Die Gebiets-Trennung vermeidet Baukonflikte zwischen Spielern und hält
den Netzwerk-Teil überschaubar; Netzwerk nachträglich einzubauen wäre
teurer, als von Anfang an so zu bauen. Income-Senden ist
Genre-Konvention (Wintermaul Wars als Isors Vorbild, dazu Legion TD),
keine Kopie: Der USP — laufende Figur und der Weg selbst als
Ressource — bleibt eigen.
Verworfen: Koop mit gemeinsamen Leben als Kern (die Wellen müssten
allein fordern — mehr Hand-Content und eine zweite Balancing-Fläche);
beide Modi zugleich (genau die „zu vielen ineinandergreifenden
Systeme" aus dem Dozentinnen-Feedback vom 2026-10-12, `Uni/LOG.md`);
Solo als reiner Festwellen-Modus ohne Sende-KI (ohne Senden übt man
das Kernspiel nicht).

## 2026-10-16 — Gebaut wird über die laufende Figur

Was: Alles Bauen läuft über die Figur in dritter Person: Sie läuft zum
Bauplatz, verlegt Wegkacheln, baut Türme und rüstet sie auf. Kein
Cursor-Bauen aus der Draufsicht.
Warum: Die Figur ist Teil des USP — keines der Vergleichsprodukte
kombiniert laufende Figur, Weg als Ressource und Versus-TD. Dazu Isors
Einschätzung: Über die Figur lassen sich kleine Features und Upgrades
leichter andocken, und das Bausystem bleibt einfacher, weil der Bauort
immer an der Position der Figur hängt.
Verworfen: Bauen per Cursor und Menü ohne Figur — schneller zu bauen,
aber der sichtbare Unterschied zu Wintermaul Wars und Legion TD fiele
weg.

## 2026-10-16 — Arbeitstitel neu: Pathmakers TD

Was: Der Arbeitstitel wechselt von Isor's Detour zu **Pathmakers TD**;
die Schicht heißt jetzt `Projekte/Pathmakers_TD/`. Der Store-Name wird
weiterhin erst vor einem Release entschieden. Löst den Arbeitstitel-Teil
des Eintrags „2026-10-13 — Eigene Schicht und Arbeitstitel ‚Isor's
Detour'" ab; die Schicht-Entscheidung daraus gilt unverändert.
Warum: Der alte Name gefiel Isor nicht (2026-10-16). Der neue trägt
Mechanik und Genre im Namen — die Spieler bauen den Weg selbst — und
legt kein Setting fest, solange das Kapitel „Thema, Aussehen und
Story" noch offen ist.
Verworfen: Waylay, Road to Ruin, Maze Rivals (Claudes weitere
Vorschläge); am alten Namen festhalten.

## 2026-10-16 — Rundentakt und Bauregeln

Was: Eine Partie läuft in Runden. Die Bauphase hat einen festen Timer
(Richtwert ~60 Sekunden; der genaue Wert ist Balancing und fällt im
Test). Danach starten die feste Welle und alle Monster aus den
Sende-Queues bei allen Spielern zugleich; die nächste Bauphase beginnt
erst, wenn die ganze Karte leer ist. Wegkacheln werden nur in der
Bauphase gelegt oder geändert; alles andere — Türme bauen und
aufrüsten, Monster in die Sende-Queue legen — geht jederzeit, auch
während des Kampfes.
Warum: Die Karte-leer-Bedingung garantiert jedem Spieler dieselbe
Bauzeit vor der nächsten Welle (Isors Kernargument). Der eine
synchronisierte Wellenstart ist zudem netzwerkfreundlich. Der feste Weg
während des Kampfes hält die Figur beschäftigt, ohne dass sich der Weg
unter laufenden Monstern ändert — die offene Sackgassen-Frage
schrumpft damit auf den Zustand beim Wellenstart. Vorbild der
Rundenstruktur: Legion TD 2.
Verworfen: durchlaufende Wellen im festen Takt wie in WMW (bestraft
die Laufwege der Figur); Bauen nur in der Bauphase (die Figur stünde
im Kampf nutzlos herum); freies Weg-Ändern auch im Kampf (bräuchte
sofort eine Regel für Monster auf dem geänderten Weg).

## 2026-10-16 — Wirtschaft: Gold, Diamanten, Kacheln

Was: Drei Ressourcen, jede mit genau einer Quelle. **Gold** kommt aus
getöteten Monstern und bezahlt Türme und Upgrades. **Diamanten**
kommen als Einkommen zu Beginn jeder Bauphase; alle starten mit
demselben Betrag. Senden kostet Diamanten und erhöht dauerhaft das
eigene Diamanten-Einkommen; außerdem kaufen Diamanten Arbeiter.
**Kacheln** bauen die Arbeiter laufend in der Mine ab; der Weg ist
ihre einzige Senke. Startwerte (kleiner Kachel-Vorrat, ein Arbeiter)
sind Richtwerte und fallen im Test. Builder-Upgrades sind keine
Diamanten-Senke der ersten Version; sie bleiben als Idee im
GDD-Entwurf.
Warum: Getrennte Systeme mit je einem Regler lassen sich einzeln
balancen (Isors Kernargument). Gegen den Income-Schneeball wirkt ein
eingebautes Gegengewicht: Gesendete Monster werfen beim Verteidiger
Gold ab — Aggression füttert dessen Türme mit. Die Kette Diamanten →
Arbeiter → Kacheln macht den Weg-Ausbau zur Investitionsentscheidung
gegen das Senden.
Verworfen: Kacheln als feste Rundenzuteilung und Senden ohne
Income-Effekt (Claudes Vereinfachungsvorschläge — weniger Systeme,
aber auch weniger Strategie, und nicht Isors Modell); Kacheln direkt
für Diamanten kaufen (die Arbeiter-Kette ist die interessantere
Entscheidung); Abbau durch die Spielfigur selbst (zöge Bauzeit vom
Puzzle ab).

## 2026-10-16 — Turm-Set der ersten Version

Was: Vier Türme, je genau eine Rolle: Pfeilturm (schnelles Einzelziel,
günstig), Kanonenturm (Flächenschaden, langsamer Takt), Frostturm
(verlangsamt im Umkreis, kaum Schaden), Scharfschütze (sehr hoher
Schaden, sehr langsamer Takt, große Reichweite). Upgrades linear in
drei Stufen — mehr Schaden, etwas Reichweite, beim Frost stärkeres
Verlangsamen —, keine Verzweigungen. Fliegende Gegner gibt es in der
ersten Version nicht, damit auch keinen Anti-Luft-Turm. Ob Türme als
Bauwerke oder als Spielfiguren dargestellt werden (wie in WMW), bleibt
offen und entscheidet sich im Thema-Kapitel an der Asset-Lage (GDD →
„Turm-Darstellung").
Warum: Vier Rollen erzeugen Kombinationsspiel (Frost vor
Scharfschütze, Kanone gegen Massen-Sends), bleiben aber klein genug
für Zeit- und Asset-Budget: vier Türme mal drei Stufen sind zwölf
Zustände, über Aufsätze und Farben lösbar statt über eigene Modelle.
Drei spürbare Stufen schlagen zehn unmerkliche. Flieger ignorieren
den Weg und hebeln damit den Kern aus — der Weg ist die Verteidigung.
Verworfen: großes Turm-Sortiment wie in WMW (zu viele Assets, zu viel
Balancing); verzweigte Upgrade-Pfade (benannte Erweiterung statt
Version eins); fliegende Gegner samt Anti-Luft-Turm.

## 2026-10-16 — Gegnertypen der ersten Version

Was: Vier Typen: Normal (Allrounder der festen Wellen), Schnell
(wenig Leben, hohes Tempo), Tank (viel Leben, langsam), Boss (sehr
zäh, mit einer Aura, die die Monster um ihn herum stärkt). Der Boss
läuft nicht in den festen Wellen, sondern kommt nur als Send — um
einiges teurer als alles andere. Die festen Wellen eskalieren pro
Runde über Anzahl und Leben von Normal, Schnell und Tank; das
Sende-Sortiment sind alle vier Typen mit Preisen in Diamanten. Keine
Flieger (siehe „2026-10-16 — Turm-Set der ersten Version").
Warum: Die Typen spiegeln die Turm-Rollen — Masse bestraft fehlende
Fläche, Tank und Boss fehlenden Einzelschaden, Schnelle fehlendes
Verlangsamen; so bleibt kein Turm nutzlos und keine Lücke unbestraft.
Ein Sortiment für Wellen und Sends zugleich halbiert Assets und
Balancing-Fläche.
Verworfen: eigene Send-Einheiten getrennt von den Wellen-Gegnern
(doppelte Assets und doppeltes Balancing); ein eigener Schwarm-Typ
(Masse entsteht schon über die Anzahl normaler Gegner); der Boss als
fester Wellen-Meilenstein, etwa jede fünfte Runde (Claudes Vorschlag —
Isor will den Boss als Druckmittel der Spieler, nicht als
Kalenderereignis).

## 2026-10-16 — Sende-Ziel und Gabelungs-Regel

Was: Niemand wählt sein Sende-Ziel: Die Spieler stehen in einer festen
Reihenfolge, jeder schickt immer an den Nächsten in der Liste.
Scheidet ein Spieler aus, rückt dessen Nachfolger als Ziel nach. An
Gabelungen teilen sich die Monster in der ersten Version strikt
abwechselnd — eines links, eines rechts; eine Zufallsvariante wird
später geprüft.
Warum: Ohne Zielwahl gibt es kein Zusammenrotten gegen den Führenden
und keinen Ziel-Dialog in der Oberfläche — Senden bleibt ein Knopf.
Das Nachrücken hält den Ring geschlossen, solange mehr als ein
Spieler lebt. Die abwechselnde Teilung ist vorhersagbar (der Spieler
kann sein Layout durchrechnen), trivial umzusetzen und im Netzwerk
deterministisch; Zufall würde gute Planung bestrafen und bräuchte
synchronisierte Würfe.
Verworfen: freie Zielwahl beim Senden (Oberflächen-Aufwand und
Gang-up-Dynamik); Gruppenteilung 50:50 (läuft bei ungeraden Zahlen
ohnehin auf Abwechseln hinaus); Zufall an der Gabelung schon in
Version eins (als spätere Ergänzung notiert).

## 2026-10-16 — Siegbedingung: letzter Überlebender

Was: Jeder Spieler hat einen Lebensvorrat (Richtwert 20). Ein Monster,
das sein Ziel erreicht, verschwindet und kostet ein Leben; der Boss
kostet deutlich mehr (Richtwert 5). Bei null Leben scheidet der
Spieler aus, der letzte Überlebende gewinnt. Es gibt keine feste
Partielänge: Die Wellen-Eskalation begrenzt jede Partie von selbst,
Zielwert 15 bis 25 Minuten.
Warum: Das Ausscheiden war in Isors Sende-Ring schon angelegt (das
Nachrücken des Ziels setzt es voraus). Die Eskalation beantwortet die
Dozentinnen-Frage nach der Partielänge, ohne ein eigenes
Punktesystem zu brauchen.
Verworfen: feste Partielänge mit Punktwertung (bräuchte ein
Wertungssystem und nähme dem Ausscheiden die Schärfe).

## 2026-10-16 — Welt-Struktur: eine Karte, vier gleiche Gebiete

Was: Eine zusammenhängende Welt, aufgeteilt in vier Gebiete. Die
Gebiete sind immer gleich groß und funktional identisch (gleiche
Kachelfläche, gleiche Lage von Start- und Endpunkt) und unterscheiden
sich nur kosmetisch leicht. Jeder Spieler baut und bewegt sich nur in
seinem Gebiet; die Monster laufen vom festen Startpunkt des Gebiets
zu dessen Endpunkt. Bei weniger als vier Spielern bleiben die
übrigen Gebiete leer; die Karte ändert ihre Größe nicht. Die
Gebietsgröße in Kachelplätzen fällt im Prototyp.
Warum: Funktional identische Gebiete sind im Versus Pflicht, sonst
entscheidet die Karte statt der Spieler. Eine gemeinsame Welt statt
getrennter Platten lässt die Spieler die Nachbarn sehen — man sieht
die eigene gesendete Welle drüben ankommen, das trägt die
Schadenfreude des Sendens. Die feste Größe hält das Balancing
unabhängig von der Spielerzahl; die offene Spielfeldgröße-Frage ist
damit beantwortet.
Verworfen: vier getrennte Platten (nimmt dem Versus die
Sichtbarkeit); ein Feld, das mit der Spielerzahl wächst (verändert
das Balancing je Besetzung).

## 2026-10-16 — Kamera und Bausystem

Was: Zwei Kamera-Zustände: Beim Laufen hängt die Kamera an der Figur
(dritte Person, schräg von oben); daneben ein freier Blick, der sich
mit der Maus über das eigene Gebiet bewegen lässt. Gebaut wird per
Geisterbild: Ein halbtransparentes Vorschaubild hängt an der Maus,
der Linksklick bestätigt, und die Figur läuft selbst zur Baustelle
und baut dort. Übergänge, Zoom und Feinverhalten fallen im Prototyp.
Warum: Die Folgekamera trägt das Körperliche der Figur, der freie
Blick das Puzzle — aus der Schulterperspektive plant sich kein
Layout (Isors Modell; Vorbild fürs Geisterbild: WMW). Der
Hinlauf-Zwang hält die Laufwege als Spielelement am Leben, obwohl
mit der Maus gezielt wird: Zielen ist bequem, Bauen bleibt
Wegstrecke.
Verworfen: nur eine Folgekamera (die Übersicht fürs Planen fehlt);
Bauen am Standort der Figur ohne Maus-Vorschau (präzise, aber zäh);
Sofort-Bau an der Mausposition ohne Hinlaufen (entwertete die
Figur).

## 2026-10-16 — Persistenz: jede Partie für sich

Was: Zwischen den Partien bleibt nichts außer den Einstellungen.
Keine Freischaltungen, kein Spielerfortschritt, kein Inventar, keine
Charakterwerte; laufende Partien werden nicht gespeichert.
Freischaltbares (neue Türme, Skins, Statistiken) ist eine benannte
Erweiterung, falls nach der Alpha Luft ist.
Warum: Hält den Umfang klein (Dozentinnen-Feedback vom 2026-10-12:
Qualität vor Umfang) und beantwortet die Prüflisten-Fragen nach
Inventar und Stats als bewussten Ausschluss statt als Lücke.
Verworfen: Meta-Fortschritt schon in der ersten Version (ein zweites
Speichersystem und eine weitere Balancing-Fläche ohne Gewinn für den
Kern).

## 2026-10-16 — Oberfläche: Sende-Gebäude, Aktionsleiste, verdeckte Sends

Was: Jedes Gebiet hat einen Wirtschaftsbereich nach
Legion-TD-Vorbild: Dort stehen die Mine mit den Arbeitern und das
Sende-Gebäude, und beides wird jederzeit direkt per Mausklick
bedient — kein Hinlaufen. Am Sende-Gebäude stehen die vier Monster
mit ihren Diamanten-Preisen, an der Mine werden Arbeiter gekauft;
die Spielfigur ist allein fürs Bauen von Wegen und Türmen
zuständig. Die Figur hat unten eine Aktionsleiste; ob als sichtbare
Quick-Slots (Isors Favorit, im Outbreak-GDD schon erprobt), als
Befehlsfeld nach WMW-Art oder als Radialmenü, entscheidet der
Prototyp. Eingehende Sends werden nicht angezeigt: Was ein Gegner
geschickt hat, sieht man erst, wenn es mit dem Wellenstart
losläuft. Der Rest des HUD: Ressourcen samt Einkommen,
Rundenanzeige mit Timer und Bereit-Knopf, Turm-Feld mit
Aufrüst-Knopf, Lebensstände aller Spieler; Menüfolge Hauptmenü →
Lobby mit Join-Code → Endbildschirm mit Platzierung.
Warum: Klare Rollentrennung — die Wirtschaft (Senden, Arbeiter) ist
Management und läuft per Maus, das Bauen bleibt das körperliche
Spiel der Figur. Senden muss jederzeit sofort gehen, gerade mitten
im Kampf; ein Hinlauf-Zwang stünde dem im Weg. Verdeckte Sends
halten die Spannung hoch (Isor).
Verworfen: Sende-Leiste im HUD (Claudes Vorschlag — das Gebäude
verortet die Wirtschaft sichtbar in der Welt); Hinlaufen zum
Sende-Gebäude (Claudes Lesart — zäh und im Kampf unpraktisch);
Anzeige der eingehenden Sende-Queue (nähme die Überraschung).

## 2026-10-17 — Wellenmodell: nur Sends, keine automatischen Wellen

Was: Es gibt keine automatischen Wellen. Die Welle, die bei Timer null
startet, besteht ausschließlich aus den Monstern, die die Gegner per
Send in die Queue gelegt haben. Löst die Festwellen-Teile der Einträge
„2026-10-16 — Versus mit Income-Senden als Kernmodus", „2026-10-16 —
Rundentakt und Bauregeln" und „2026-10-16 — Gegnertypen der ersten
Version" ab; Rundenstruktur (Karte-leer-Tor), Sende-Ring und Typen-Set
gelten unverändert.
Warum: So war das Spiel von Isor von Anfang an gemeint (Wintermaul
Wars als Haupt-Vorbild); das Festwellen-Modell stand als
Missverständnis im GDD und fiel beim gemeinsamen Kapitel-Durchgang
auf. Ohne automatische Wellen gibt es nur eine Monster-Quelle und eine
Balancing-Fläche — Druck, Eskalation und Partie-Ende kommen aus dem
Einkommens-Wettrüsten der Spieler selbst.
Verworfen: feste Wellen plus Sends (Legion-TD-Modell — stand im GDD,
war nie Isors Absicht); eine kleine automatische Grundwelle als
Druckquelle (verwässerte das reine Send-Modell).

## 2026-10-17 — Stillstand wird wirtschaftlich bestraft, nicht per Regel

Was: Schickt niemand, passiert nichts — die Karte ist bei Timer null
sofort leer, die nächste Bauphase beginnt direkt. Es gibt keine
Zwangsregel gegen Passivität. Dafür neu: ein Gold-Startvorrat neben
dem Diamanten-Vorrat, damit die ersten Türme vor dem ersten Send
stehen; beide Startwerte fallen im Spieltest.
Warum: Wer nie schickt, baut kein Einkommen auf und verliert das
Wettrüsten — Passivität bestraft sich selbst, eine Regel wäre doppelt.
Ohne Gold-Startvorrat träfe ein Früh-Rush auf ein turmloses Gebiet,
weil Gold sonst nur aus Kills kommt.
Verworfen: eine Mindest-Send-Pflicht (Regelballast); eine automatische
Grundwelle (siehe „Wellenmodell: nur Sends").

## 2026-10-17 — Einkommen: fester Wert je Monstertyp, ein Timer

Was: Das Grundeinkommen ist null. Jeder Monstertyp trägt neben dem
Preis einen festen Einkommens-Wert, der sich beim Senden dauerhaft
aufaddiert. Ausgezahlt wird bei Timer null, im selben Moment wie der
Wellenstart; es gibt genau einen Timer. Monster haben feste Werte —
die Eskalation kommt allein aus dem Wettrüsten, stärkere Varianten
sind benannte Erweiterung. Löst die Auszahlung „zu Beginn jeder
Bauphase" aus „2026-10-16 — Wirtschaft: Gold, Diamanten, Kacheln" ab.
Warum: Isors Modell aus der WMW/Legion-Tradition; Legion TD bestätigt
das dauerhafte Einkommen je Send (Recherche 2026-10-17). Ein Timer
heißt ein scharfer Moment pro Runde und eine Uhr im HUD; Ansparen und
Wellen-Aussetzen funktionieren darin bereits, weil die Auszahlung am
Timer hängt, nicht am eigenen Send.
Verworfen: ein separater, freilaufender Income-Timer (Isors Idee, nach
gemeinsamer Abwägung zurückgezogen — zwei Uhren, und lange
Kampfphasen würden zu Income-Farmen); Auszahlung zu Beginn der
Bauphase (das andere Ende derselben Phase, aber gegen die Konvention
der Vorbilder und ohne eigenen Vorteil).

## 2026-10-17 — Solo: Sandbox mit Selbst-Senden, ohne Sieg

Was: Wer allein spielt, startet dieselbe Partie als Sandbox: Gesendete
Monster kommen ins eigene Gebiet, die Sende-KI entfällt. Solo kann man
nicht gewinnen — die Partie läuft endlos, bis die Leben aufgebraucht
sind; der Endbildschirm zeigt die erreichte Runde statt der
Platzierung. Löst den Solo-Teil („Übungsmodus gegen eine einfache
Sende-KI") aus „2026-10-16 — Versus mit Income-Senden als Kernmodus"
ab.
Warum: Selbst-Senden hält die komplette Send-Mechanik solo erlebbar
(Queue, Income, Timing) und macht den Modus zum Testfeld für Builds
(Isors Idee). Im reinen Send-Modell wäre eine KI zudem die einzige
Monster-Quelle — sie zu bauen stünde in keinem Verhältnis zum Zweck.
Einfach halten (Isor).
Verworfen: die Sende-KI (ein Baustein mehr, deckt den Testzweck
schlechter); eine Solo-Siegbedingung (bräuchte künstliche
Wellenziele, die es ohne automatische Wellen nicht gibt).

## 2026-10-17 — Weg: Standardweg ab Start, Zusammenhang, gerade Linie

Was: Zu Partiebeginn liegt in jedem Gebiet ein vorgegebener
Standardweg vom Start- zum Endpunkt; auch dessen Kacheln dürfen
abgebaut und versetzt werden. Als Weg zählt nur, was zusammenhängend
am Startpunkt beginnt — Kacheln ohne Verbindung sind Vorrat auf dem
Feld. Endet der Weg vor dem Ziel, laufen Monster vom Wegende in
gerader Linie zum Endpunkt. Die Kachel-Sperre hängt nicht mehr an der
Bauphase, sondern am eigenen Gebiet: Verlegt wird, solange dort keine
Monster unterwegs sind — wer früh leerkämpft, erspielt sich Bauzeit.
Schließt die offene Sackgassen-Frage; löst „Wegkacheln nur in der
Bauphase" aus „2026-10-16 — Rundentakt und Bauregeln" ab.
Warum: Der vorverlegte Standardweg gibt Runde eins einen vollständigen
Weg und neuen Spielern ein funktionierendes Vorbild — ohne eigene
Logik, denn er besteht aus denselben Kacheln wie alles andere (Isors
Idee, von der Prioritäts-Variante auf vorverlegte Kacheln
vereinfacht). Die gerade Linie bestraft sich selbst (kurzer Weg heißt
weniger Beschuss) und braucht deshalb weder Ausnahmen noch Zwang; die
Zusammenhang-Regel macht eindeutig, was die Monster nehmen. Die neue
Kachel-Sperre macht aus dem Warten auf den Langsamsten eine Belohnung
und kollidiert mit nichts, weil nach dem eigenen Rundenende nichts
Neues ins Gebiet kommt (Sends starten erst mit dem Wellenstart).
Verworfen: der Standardweg als eigene Wegfindung mit priorisierten
Spieler-Kacheln (Isors Vorbehalt: Trick-Gefahr, dazu doppelte Logik);
Monster warten am unfertigen Wegende (ein nie fertiger Weg würde
Monster blockieren — Exploit); lose Kachel-Inseln als Weg (nicht
definiert, welche die Monster nehmen).

## 2026-10-17 — Türme nie auf Kacheln; Sende-Ring im Uhrzeigersinn

Was: Türme stehen nie auf Wegkacheln, nur auf der freien Fläche
daneben. Die feste Sende-Reihenfolge folgt der Anordnung der Gebiete
im Uhrzeigersinn.
Warum: Türme auf dem Weg vermengten Weg-Bau und Turm-Bau und
belasteten die Wegfolge-Logik. Der Uhrzeigersinn macht den „Nächsten
in der Liste" auf der Karte ablesbar — das Sende-Ziel ist immer ein
sichtbarer Nachbar, die eigene Welle kommt in Sichtweite an.
Verworfen: Türme auf Kacheln als Blockade-Mechanik (ein anderes
Spiel); eine zufällige Ring-Reihenfolge (nicht ablesbar).

## 2026-10-17 — Boss-Aura bleibt bewusst ein Spieltest-Regler

Was: Der Boss trägt eine Aura, die Monster um ihn herum beeinflusst;
ob sie zäher oder schneller macht, entscheidet der Spieltest. Im GDD
als geplanter Regler formuliert, nicht als offene Frage.
Warum: Isor will die Wirkung nicht festlegen, bevor sie spielbar ist;
die Regler-Formulierung beantwortet die Prüfliste trotzdem als
Entscheidung.
Verworfen: die jetzige Festlegung auf „weniger Schaden in der Aura"
(Claudes Vorschlag).

## 2026-10-17 — Thema: stilisiert und entspannt, Wächter, keine Story

Was: Freundliche Fantasy-Welt, stilisierter Cartoon-Look mit
Toon-Shading, an Anime-Looks wie Genshin Impact angelehnt; der Ton ist
entspannt und beruhigend. Türme sind Spielfiguren („Wächter"), keine
Bauwerke — die offene Turm-Darstellung aus „2026-10-16 — Turm-Set der
ersten Version" ist damit entschieden. Eine Story gibt es bewusst
nicht. Der eigene Toon-Shader bleibt Absicht im GDD-Entwurf, steht
aber nicht als Zusage im Abgabetext (Isor noch unsicher);
Asset-Kandidaten (alle frei) sind im Entwurf datiert notiert.
Warum: Stilisiert wie Isors übrige Spiele (Wiedererkennung im
Portfolio), die beste freie Asset-Lage, und Figuren-Packs mit
Animationen gibt es frei (Quaternius CC0, Bug Knight TD Pack) — die
Asset-Lage trägt die Figuren-Entscheidung. „Bewusst keine Story"
beantwortet die Prüflisten-Frage als Entscheidung: Das Genre trägt
ohne Hintergrundgeschichte (Isor).
Verworfen: ein Story-Rahmen „Wettstreit der Wegmacher" (Claudes
Vorschlag — unnötig); ein echter Anime-Charakter-Look aus
Kauf-Assets (Kaufschwelle, freie Lage dünn); Türme als Bauwerke
(Figuren-Packs sind größer in der Auswahl und lebendiger).

## 2026-10-17 — Restkapitel spiegeln den Aufbau des Outbreak-GDDs

Was: Zeitplan (Meilensteine ohne Kalenderdaten), Technische Daten,
Entwicklungsumgebung und Vorgehensweise/Qualitätssicherung folgen
bewusst Aufbau und Ton der entsprechenden Outbreak-Kapitel; die vier
Messlatten aus dem Freigabe-Feedback (klarer Fokus,
Gameplay-Feedback, einheitlicher Stil, passender Sound) stehen
wörtlich in der Vorgehensweise.
Warum: Die Dozentin vergleicht zwei Dokumente — gleiche Struktur
macht die Wahl zum Inhaltsvergleich statt zum Formatvergleich, und
die erprobte Netz-Grundlage samt Werkzeugkette ist tatsächlich
dieselbe.
Verworfen: ein eigener Aufbau je Dokument (Mehraufwand ohne Nutzen
für die Wahl).

## 2026-10-20 — Prototyp von Anfang an im Netz

Was: Der Spieleprototyp (Abgabe 27.11., `Uni/Semester_3/STUNDENPLAN.md`)
wird von Beginn an als Multiplayer gebaut: Übernommen wird die erprobte
Its-DOT-Grundlage — NGO mit Relay und Join-Code, Lobby, Menü-Kette —,
und die Spielerfigur entsteht als Owner-Movement nach dem fertigen
B1-Movement-Design (`Projekte/Its_DOT/DECISIONS.md`, Einträge vom
2026-10-18/19). Konkretisiert fürs Prototyp-Vorgehen, was „2026-10-16 —
Versus mit Income-Senden als Kernmodus" mit „von Anfang an
multiplayer-tauglich" schon festhielt.
Warum: Multiplayer ist Isors erklärtes Lernziel — seine Spiele sollen
Multiplayer werden —, und der Prototyp ist laut Aufgabe der Ort zum
Ausprobieren. Die erprobte Basis macht den Aufpreis klein; Movement und
Bauen nachträglich netzfähig zu machen wäre genau das technische
Risiko, vor dem der Aufgabentext warnt („kreative Risiken ja,
technische Risiken nein" — `Uni/Semester_3/VORJAHR_AUFGABEN.md` →
„3 · Spieleprototyp").
Verworfen: erst solo bauen und das Netz vor der Alpha nachrüsten
(schneller am ersten fühlbaren Weg-Bau, und die Solo-Sandbox wäre als
Abgabe zulässig — aber Umbau-Risiko, und der Wettrüst-Test mit echten
Mitspielern fehlte im Erkenntnis-PDF).

## 2026-10-20 — Prototyp-Schnitt: Isors Reihenfolge, Wächter spät

Was: Der Prototyp wird in Bausteine geschnitten (P-B1 Fundament im
Netz bis P-B8 Mine; Liste und Schätzungen in der ROADMAP → „Prototyp —
Bausteine"). Die Reihenfolge ist Isors Entwurf: Figur, Weg-Bau, Karte,
Gegner, Takt und Senden, Ressourcen; der erste Wächter bewusst erst
als P-B7, die Mine als Streichkandidat zuletzt. Fester Prüfpunkt nach
P-B4: Liegt der Stand hinter der Schätzung, wird das Vorziehen des
Wächters besprochen.
Warum: Reihenfolge und Schätzungen stammen von Isor; die Schätzungen
tragen bewusst einen Multiplayer-Aufschlag (Beleg: die ehrliche
B1-Nachschätzung bei It's D.O.T). Der Turm ist nach Isors Einschätzung
ein eigener, risikoarmer Baukasten, der die Systeme davor braucht, um
richtig benutzbar und sichtbar zu sein. Der benannte Preis: Der
Spaß-Test — Weg-Länge gegen Feuerkraft, das Testziel des Prototyps —
wird erst mit P-B7 möglich; dafür steht der Prüfpunkt. P-B1 bis P-B7
füllen mit ~55–64 h das Bau-Budget bis zum 27.11. komplett, deshalb
ist die Mine faktisch Alpha-Material (Notlösung: Kachel-Kauf-Knopf),
und Playtests samt Erkenntnis-PDF bekommen fest die letzte Woche.
Verworfen: den Wächter direkt nach dem Gegner-Baustein ziehen (Claudes
Vorschlag — der Spaß-Test käme früher, aber gegen Isors
Baukasten-Argument); die Mine als Pflichtteil des Prototyps.

## 2026-10-20 — Projekt-Start: frisches Repo, gezielte Übernahme

Was: Neues Repo `Pathmakers-TD` mit frischem Unity-Projekt
`PathmakersTD`; in `Kern/PFADE.md` kommt dafür die Marke
`PROJEKT_PATHMAKERS`. Die Netz- und Menü-Teile werden gezielt aus dem
Its-DOT-Projekt übernommen, das Projekt wird nicht kopiert.
Warum: Namens-Muster wie `Its-DOT`/`ItsDOT`; die gezielte Übernahme
ist der am 2026-10-17 erprobte Weg (MainMenu-Migration, Its-DOT) und
schleppt keine Outbreak-Reste mit (Testarea, Movement-Rohbau).
Verworfen: das Its-DOT-Projekt als Kopie weiterführen (schneller am
Start, aber toter Bestand im Semester-Repo).

## 2026-10-21 — Steuerung: Befehlsklick statt Direktsteuerung

Was: Die Spielerfigur wird per Befehlsklick gesteuert
(Warcraft-3-Modell): Rechtsklick aufs Feld setzt das Laufziel, die
Figur läuft selbst hin; WASD bewegt die freie Kamera, eine
Rückfokus-Taste holt sie zur Figur (Taste und Kamera-Details fallen in
der Design-Runde). Bewegung über Unitys NavMeshAgent; kein Sprung,
kein Sprint — nur Beschleunigen und Bremsen, ein Tempo-Upgrade bleibt
benannte Erweiterung. Löst die Direktsteuerung („Figur läuft per
Tastatur") und die Folgekamera aus „2026-10-16 — Kamera und
Bausystem" ab; Geisterbild-Bauen per Linksklick, Hinlauf-Zwang und
der freie Planungs-Blick gelten unverändert.
Warum: Das Steuerungs-Kapitel hatte Isors Absicht nie getroffen — wie
beim Wellenmodell stand ein Missverständnis im GDD und fiel beim
Baustein-Design auf (Isor: „ich habe gemeint, dass wir Modell B schon
immer machen"). Direktsteuerung fühlt sich mit der schrägen
Draufsicht nach Isors Einschätzung schlecht an, und die Maus gehört
dem Bauen. NavMeshAgent statt Eigenbau: simpel und effektiv (Isor),
weicht Gebäuden von Haus aus aus, der Aufgabentext erlaubt im
Prototyp ausdrücklich zweckdienliche Werkzeuge
(`Uni/Semester_3/VORJAHR_AUFGABEN.md` → „3 · Spieleprototyp"), und
der Pathfinding-Unterricht folgt am 17.12. ohnehin.
Verworfen: die dokumentierte Direktsteuerung per WASD samt
Folgekamera (Modell A — kollidiert mit der Bau-Maus und dem
Kamera-Gefühl der Draufsicht); ein eigener Klick-Motor ohne NavMesh
(spart nichts und verliert das Ausweichen); das
Rigidbody-Movement-Design aus Its-DOT B1 (für Physik-Slapstick
begründet, den Pathmakers nicht hat — übernommen wird nur die
Schichten-Trennung Input/Befehl/Bewegung).

## 2026-10-21 — Spielerfigur V1: Klick-Befehl, Agent-Werte, Marker

Was: Der Laufbefehl ist ein Strahl von der Kamera durch den
Mauszeiger auf den Ground-Layer; nur ein Boden-Treffer wird zum Ziel,
ungültige Klicks verpuffen still, über der Oberfläche blockt das
EventSystem den Befehl. Rechtsklick-Halten zieht das Ziel gedrosselt
nach — gleich in V1. Am Treffer blitzt ein Klick-Ring auf (V1). Die
Agent-Werte leben direkt am NavMeshAgent im Inspector; Startwerte
speed 5, acceleration 16, angularSpeed 720, stoppingDistance 0,1,
autoBraking an. Im Befehls-Code sitzt von Anfang an die Prüfung „ist
dieses Ziel erlaubt?", die in V1 immer ja sagt — die Gebietsgrenze
selbst fällt in P-B3 (Richtung: Befehls-Filter plus Grenz-Collider,
NavMesh-Areas nur bei Pfad-Ausreißern).
Warum: Das Warcraft-Verhalten hält den Code klein, weil nur gültige
Treffer überhaupt Befehle werden; Halten und Marker sind Komfort mit
kleinem Preis (Isors Abwägung: lieber gleich fertig). Werte am
Agenten statt gespiegelt: ein Besitzer je Zahl, und Tuning im
Play-Mode wirkt sofort — Isors Spiegel-Sorge beruhte auf der
Verwechslung von NavMesh (geteilte Fläche) und Agent
(Instanz-Komponente je Figur). Ein Sammel-SO nach dem
Awake-Seed-Muster kommt, sobald der erste Nicht-Agent-Wert auftaucht.
Verworfen: Fehlerton oder Meldung bei ungültigem Klick (Rauschen);
das Spiegeln der Agent-Werte im Player-Skript (zweiter Besitzer
derselben Zahl, dazu die stille Laufzeit-Falle der Awake-Kopie); die
Grenz-Technik schon in V1 (im Gym gibt es keine Gebiete).

## 2026-10-21 — Kamera V1: fester Blick, Komfort mit Schaltern

Was: Eigenes Kamera-Skript (StrategyCamera): fester Blickwinkel ~55°
nach unten, Starthöhe 14 m, keine Drehung. WASD schiebt parallel zum
Boden, das Mausrad zoomt die Höhe zwischen Min und Max, die Leertaste
springt beim Tippen zur eigenen Figur und klebt an ihr, solange sie
gehalten wird. Freiflug-Grenze und Edge-Pan sind gleich eingebaut,
beide mit An/Aus-Schalter im Inspector, Start: aus.
Warum: Der feste Blick hält das Layout lesbar (WC3-Vorbild), und die
Maus dreht die Kamera nicht, weil sie dem Bauen gehört. Die Schalter
sind Isors Settings-Vorsorge — heute Inspector-Haken, später die
fertigen Andockstellen fürs Einstellungs-Menü; Edge-Pan bleibt beim
Editor-Testen aus, weil die Kamera sonst wegläuft, sobald die Maus
Richtung Inspector wandert. Bewusster Budget-Aufschlag von rund einer
Stunde für vier kleine Komfort-Teile (Isor).
Verworfen: Cinemachine (Blackbox — dieselbe Linie wie in der
B1-Runde); eine Orbit-Kamera mit Maus-Drehung (kollidiert mit der
Bau-Maus); den Komfort auf die Ausbauliste schieben (Isor: jedes
Teil ist unter einer halben Stunde, und dann ist es fertig).

## 2026-10-21 — Figur im Netz und Skript-Zuschnitt

Was: Gespawnt wird über einen PlayerSpawner in der Spielszene nach
dem LobbyPlayerSpawner-Muster — der Host erzeugt je verbundenem
Client eine Figur am Spawn-Punkt und übergibt die Ownership; das
PlayerPrefab-Feld am NetworkManager bleibt leer. Owner-Weiche in
OnNetworkSpawn: ClickCommandInput und NavMeshAgent laufen nur beim
Owner, Fremde bekommen die Position über das NetworkTransform mit
Owner-Autorität; die Kamera ist rein lokal. Skripte: PlayerMotor
(kapselt den Agent, MoveTo), ClickCommandInput und ClickMarker unter
Scripts/Player/, StrategyCamera unter Scripts/CameraControl/,
PlayerSpawner unter Scripts/NetWorking/, Prefab Player unter
Prefabs/Player/. Eingaben laufen über die neue Action-Map „Gameplay"
(Command, CameraMove, CameraZoom, FocusPlayer). Bau-Reihenfolge:
NavMesh und Prefab-Rohbau → Spawner und Netz-Gerüst → Motor und
Klick-Befehl → Kamera → Marker und Komfort → Netz-Test mit zwei
Instanzen.
Warum: Auto-Spawn über das PlayerPrefab-Feld stellte die Figur schon
in die Lobby; das Spawner-Muster ist erprobt, und Isor kennt es aus
dem eigenen Code. Die Schichten-Trennung Input → Befehl → Bewegung
ist die übernommene Versicherung aus dem B1-Design, falls der
Unterbau je wechselt. Die Action-Map ist die Controller-Vorsorge:
Support ist Polish-Ziel — später kommen Bindings dazu statt
Code-Umbau (Isor: ohne Support drohen Minuspunkte, und manche
Eingaben brauchen je Gerät eigene Lösungen).
Verworfen: der NGO-Auto-Spawn über das PlayerPrefab-Feld; harte
Tasten-Abfragen statt Actions; Sprint- oder Dash-Felder auf Vorrat
(das Tempo-Upgrade ist später genau ein Agent-Feld).

## 2026-10-23 — Kacheln als Objekte auf flachem Baubereich

Was: Der Baubereich jedes Gebiets ist flach; Hügel sind Kulisse
außenrum und gehören zum Karten-Blockout (ROADMAP → „P-B3 · Karte +
Spawns"). Jede Wegkachel ist ein eigenes flaches Prefab mit echter
Dicke (Richtwert 5–10 cm), die Oberseite liegt leicht über dem Boden.
Das Prefab wird bei einem Meter Kantenlänge gebaut; der Grid-Manager
skaliert es beim Erzeugen auf die Zellgröße. Die Belegung lebt als
Tabelle im Grid-Manager — die Kachel-Objekte sind reine Optik, die
Daten sind die Wahrheit.
Warum: Auf flachem Boden ist das Raster reine Mathematik (Mausstrahl
auf den Boden, Zellindex aus X und Z, konstante Höhe) — kein
Anschmiegen, kein schiefes Geisterbild. Kacheln als Objekte tragen
alles, was das GDD verlangt: das Geisterbild (dasselbe Prefab,
halbtransparent), die lose Vorratskachel auf dem Feld (ein Anstrich
kann kein Ding sein), den Abbau und die Asset-Pläne (Kenney-Kacheln
sind Meshes). Die Dicke verhindert Z-Fighting zweier deckungsgleicher
Flächen. Die Trennung Daten gegen Optik hält das Netz klein (nur
Zellindizes reisen) und gibt der Wegfolge in P-B4 eine Tabelle statt
Objekte; einige hundert simple Platten-Meshes sind für Unity
unkritisch.
Verworfen: der Weg als Textur oder Splatmap im Boden (Laufzeit-Malen
ist Shader-Territorium, lose Kacheln und Geisterbild passen nicht ins
Modell, fertige Kachel-Assets blieben ungenutzt); papierdünne Flächen
exakt auf Bodenhöhe (Z-Fighting); unebener Baubereich.

## 2026-10-23 — Bau-Erlebnis: Kategorie-Leiste und Objekt-Panel

Was: Die Aktionsleiste der Figur ist eine Quick-Slot-Leiste mit
Kategorien statt Produkten — zwei Slots auf Dauer: Kacheln und Wächter
(ab P-B7). Die Slots entstehen datengetrieben aus einer
Kategorie-Liste, tragen Zifferntasten, Esc oder Rechtsklick verlässt
den Bau-Modus. Bauen: Slot wählen → Geisterbild snappt aufs Raster →
Linksklick erteilt den Auftrag, Shift-Klicks hängen weitere an;
ausstehende Aufträge bleiben als nummerierte Geisterbilder stehen, die
Figur arbeitet sie in Bestell-Reihenfolge ab und baut in V1 sofort bei
Ankunft (eine Bauzeit je Kachel bleibt vorgemerkter Tuning-Regler).
Verwalten: Klick auf ein liegendes Objekt öffnet dessen Panel — bei
Kacheln „Abbauen" (sofort, ohne Hinlauf, Vorrat plus eins), später
Aufrüsten und die Wächter-Wahl am gebauten Platz (Sockel-Muster).
Panel-Form am Platz und Preisaufteilung entscheidet die
P-B7-Design-Runde. Entscheidet die offene Leisten-Frage aus
„2026-10-16 — Oberfläche: Sende-Gebäude, Aktionsleiste, verdeckte
Sends" (Quick-Slots); Geisterbild und Hinlauf-Zwang aus „2026-10-16 —
Kamera und Bausystem" gelten fürs Legen unverändert.
Warum: Die häufigste Aktion des Spiels ist das Weg-Legen — Slot plus
Shift-Reihe kostet für einen Weg von 40 Kacheln rund 41 Handgriffe,
ein Kontextmenü am Feld über 80 (Isors eigener Modell-Vergleich,
Claudes Rechnung). Kategorien statt Produkte lösen Isors
Skalierungs-Sorge: Die Leiste wächst nie, die Auswahl wandert in das
Objekt-Panel, das fürs Abbauen und Aufrüsten ohnehin entsteht — ein
Muster für alles Liegende, zugleich das Vorbild aus Wintermaul Wars
(Basis bauen, am Gebäude spezialisieren). Abbauen ohne Hinlauf ist
Isors Entscheidung und konsequent: Verwalten ist Fernbedienung wie
Mine und Sende-Gebäude, der Hinlauf ist der Preis fürs Erschaffen.
Mausrad-Slotwechsel kollidiert mit dem Kamera-Zoom; der Controller
läuft später über die Action-Map (eine Rad-Darstellung der Slots
bleibt dort denkbar).
Verworfen: ein Kreismenü per Linksklick aufs Feld als Bau-Einstieg
(Isors zweites Modell — fürs Massen-Legen doppelt so teuer und kippte
die Geisterbild-Entscheidung); ein Slot je Produkt (skaliert nicht,
Isors eigener Einwand); Abbauen mit Hinlauf (Claudes
Konsistenz-Vorschlag — Isor: im Panel wegmachen ist schöner;
Playtest-Merkposten in ROADMAP → „P2 · Playtests und Erkenntnis-PDF");
Mausrad zum Slot-Blättern.

## 2026-10-23 — Raster: Zellgröße als Wert, Rig als Prefab

Was: Die Zellgröße (Startwert 2 m) ist ein serialisiertes Feld am
Grid-Manager — genau ein Besitzer, jeder Verbraucher fragt ihn. Das
ganze Weg-Bau-System ist ein Prefab („Rig"): Grid-Manager mit
Start-Marker als Kind und Kachel-Prefab als Referenz; die
Welt-zu-Zelle-Rechnung zieht die eigene Transform-Position ab, Breite
und Höhe der Rasterfläche in Zellen stehen im Inspector. Testarea:
eine Instanz, frei hingestellt; echte Karte (P-B3): vier Instanzen, je
Gebiet eine. Ungültig in P-B2: belegte Zelle, außerhalb der Fläche,
Vorrat null — das Geisterbild färbt um, der Klick verpufft still;
keine Reichweiten-Grenze, weit bestellen bestraft der Hinlauf von
selbst. Verbundene und lose Kacheln sehen in V1 gleich aus (Isor); die
Zusammenhang-Prüfung ab dem Start-Marker läuft trotzdem und zeigt sich
nur als Editor-Gizmo. Die Farbwahl gültig/ungültig fällt am echten
Bild — nie Rot gegen Grün, und ein zweiter Träger (Form oder Symbol)
ist Pflicht nach dem Barrierefreiheits-Absatz des GDD.
Warum: Der Inspector-Wert ist Isors Tuning-Linie aus P-B1 (Werte am
Besitzer, Live-Drehen im Play-Mode); das Kachel-Prefab bei einem Meter
plus Skalierung durch den Manager hält die Zellgröße an einer Stelle.
Der Ursprung an der eigenen Position macht das Rig frei verschiebbar —
Isors Anforderung, das System aus der Testarea unverändert in neue
Szenen zu übernehmen — und die vier funktional gleichen Gebiete der
Karte werden zu vier Instanzen statt zu Sonderlogik. Stilles Verpuffen
ist die Linie des Klick-Befehls aus P-B1. Das Gizmo hält die Prüfung
testbar, ohne die vertagte Spieler-Optik festzulegen.
Verworfen: das Raster ab Weltursprung (nicht verschiebbar); die
Zellgröße je Verbraucher gespiegelt (zweiter Besitzer derselben Zahl);
eine sichtbare Verbunden-gegen-lose-Optik schon in V1 (Claudes
Vorschlag — Isor: erstmal gleich lassen, Optik später; Merkposten in
ROADMAP → „P3 · Polish-Merkliste"); Fehlerton oder Meldung bei
ungültigem Klick.

## 2026-10-23 — Netz: Host als Buchhalter, Verkündung an alle, Vorhersage als Erweiterung

Was: Die Belegungstabelle gehört dem Host — sein Exemplar ist das
Original, jede Änderung läuft über ihn. Durchs Netz reisen nur
Zellindizes plus die ClientId des Legers je Kachel (fürs Gebiets-Recht
ab P-B3); Kacheln sind keine NetworkObjects. Ablauf: Die Anfrage reist
erst im Ankunftsmoment der Figur (ServerRpc), der Host prüft Tabelle
und Vorrat, trägt ein und verkündet per ClientRpc an alle — auch an
den Absender; jeder Rechner baut die Kachel-Optik aus derselben
Verkündung. Clients halten eine lokale Tabellen-Kopie nur für die
Geisterbild-Vorprüfung; ist die Zelle bei Ankunft belegt, verpufft der
Auftrag still. Als Sofort-Feedback dient eine rein lokale Quittung im
Bau-Moment (Geisterbild rastet sichtbar ein, später ein Bau-Sound).
Abbauen läuft denselben Weg. Benannte Erweiterung: Client-Vorhersage —
der Owner zeigt die Kachel sofort, der Host verifiziert, eine
Ablehnung rollt zurück (Kachel weg, Vorrat zurück). Auslöser wäre
spürbares Zögern beim Nahbau in den Playtests; Umbau-Schätzung 2–4 h,
begrenzt auf PathGridNet und die Auftragsliste. Skript-Zuschnitt:
PathGrid (Tabelle, Welt-zu-Zelle, Zusammenhang, Gizmo), PathGridNet
(Anfrage, Host-Prüfung, Verkündung), BuildModeController (Slot-Zustand,
Geisterbild, Klicks — nur Owner) und TileGhost unter Scripts/Building/;
BuildOrderQueue (Auftragsliste der Figur, ruft PlayerMotor.MoveTo)
unter Scripts/Player/; BuildBarUI und TileInfoPanelUI unter
Scripts/UI/. Die Action-Map „Gameplay" wächst um Slot-Tasten und
Abbrechen. Bau-Reihenfolge: Grid und Legen rein lokal im Gym →
Geisterbild und Leiste → Auftragskette mit dem Motor → Netz-RPCs →
Abbau-Panel → Zwei-Instanzen-Test über Relay.
Warum: Bauen ist geteilter Weltzustand — anders als das Owner-Movement
braucht er eine Instanz, deren Reihenfolge gilt: Klicken zwei Spieler
zugleich dieselbe Zelle, entscheidet die Eingangs-Reihenfolge beim
Host, statt dass zwei Rechner zwei verschiedene Welten zeigen. Über
Relay läuft ohnehin jedes Paket durch den Host (Stern-Topologie) —
„jeder verkündet selbst" spart kein Paket und kauft das Desync-Risiko.
Die Verkündung an alle inklusive Absender heißt ein einziger Code-Pfad
ohne Vorläufig-Zustand und ohne Rückrollen. Die Netz-Antwort
(0,06–0,15 s über Relay) versteckt der Hinlauf der Figur; im Nahbau
trägt die lokale Quittung — Klick sofort beantwortet, Ergebnis kurz
danach, das Muster aus Warcraft 3. Das RPC-Paar statt NGO-NetworkList:
drei nachvollziehbare Schritte statt Sync-Blackbox (dieselbe Linie wie
gegen Cinemachine), und einen Late-Join gibt es im Spiel nicht.
Verworfen: Client-Vorhersage schon in V1 (Isors eigene Herleitung —
korrekt samt Cheat-Einschätzung, aber sie löst ein Problem, das der
Hinlauf schon löst, und kostet einen Rückroll-Pfad an jeder Kachel);
Verkündung an alle außer dem Absender (zweiter Code-Pfad ohne
Ersparnis); ein NetworkObject je Kachel (Overhead für Objekte, die
sich nie bewegen); NetworkList für die Belegung.

## 2026-10-25 — Leiste: Grundzustands-Panel, Tasten-Zuordnung, HUD-Ordner

Was: Die Leiste trägt drei runde Panels (Isors Entwurf): links das
Grundzustands-Panel — es leuchtet von selbst, wenn kein Werkzeug in der
Hand ist, und wirkt per Klick als Alles-aus-Knopf; es ist nie ein
anwählbarer Pflicht-Modus. Daneben Kacheln und Wächter als
Werkzeug-Toggles. Die Zifferntasten folgen den Werkzeugen (1 Kacheln,
2 Wächter ab P-B7), nicht der Panel-Anordnung; das Grundzustands-Panel
hat keine Taste, sein Tasten-Äquivalent ist Esc; eine dritte
Slot-Action liegt ungenutzt als Reserve. Ingame-UI-Skripte liegen
unter Scripts/HUD/ (BuildBarUI, später TileInfoPanelUI); Scripts/UI/
behält Menü-Kette und generische UI-Helfer. Präzisiert Leisten- und
Skript-Zuschnitt aus „2026-10-23 — Bau-Erlebnis: Kategorie-Leiste und
Objekt-Panel" und „2026-10-23 — Netz: Host als Buchhalter, Verkündung
an alle, Vorhersage als Erweiterung".
Warum: Laufen geht laut Steuerungs-Entscheidung immer (Rechtsklick) —
ein Bewegen-Modus mit Klickzwang widerspräche ihr; als Anzeige erhält
das linke Panel Isors Drei-Panel-Bild trotzdem. Das häufigste Werkzeug
gehört auf die schnellste Taste. Die HUD-gegen-Menü-Trennung ist Isors
Ordner-Entscheidung: Die Ingame-Anzeigen wachsen (Ressourcen, Timer,
Objekt-Panel) und bleiben so sauber von der Menü-Kette getrennt.
Verworfen: „Bewegen" als anwählbarer Modus (Klickzwang vor der
häufigsten Handlung); Taste 1 für das linke Panel (Anordnung schlüge
Werkzeug); BuildBarUI unter Scripts/UI (Claudes Zuschnitt — von Isor
mit der Ingame-gegen-Menü-Grenze begründet überstimmt).

## 2026-10-28 — Szenen-Ordnung: drei Körbe, SYSTEM als Trennstrich

Was: Drei Ordnungs-Fragen mit je eigenem Zuhause: Der Skript-Ordner
sortiert nach Fachgebiet (Building/Player/HUD/NetWorking/GameFlow), die
Szene nach der Frage „beschreibt es diese Welt, oder bietet es einen
Dienst?", der Netz-Besitz bestimmt den Träger (Persönliches aufs
Spieler-Prefab, Gemeinsames auf ein Szenen-Objekt). Die Szene hybrid:
`---SYSTEM ---` ist nur ein Trennstrich, die Dienste (Kamera, Licht,
PlayerSpawner, TestareaBootstrap, GameNetwork) bleiben Wurzel-Objekte;
World und UI sind echte Parents, die nie bewegt oder skaliert werden.
Das Rig heißt jetzt PathBuildingRig und bleibt als Ganzes versetzbar —
die benannte Ausnahme unter World.
Warum: Isors Anforderung „sauber, von Namen her verstehen, nicht quer
verteilt" — mit Blick auf die Erweiterung (Türme). Echte Parents
vererben ihre Transform: Ein verschobenes SYSTEM-Parent nähme Kamera
und Dienste mit, Netz-Identitäten in Kind-Ebenen geraten in
Transform-Sync-Fallen, und der NetworkManager koppelt sich ohnehin
selbst von jedem Parent ab. World und UI dagegen gruppieren Inhalte,
die zusammen stehen bleiben.
Verworfen: SYSTEM als echtes Parent (Isors eigener Verdacht „da könnte
es Probleme geben" — bestätigt); NavMesh unter SYSTEM (Isors
Selbstkorrektur: es beschreibt die Welt, keinen Dienst).

## 2026-10-28 — Netz-Träger GameNetwork, ein Skript je gemeinsamem System

Was: PathGridNet wohnt auf GameNetwork — einem leeren Szenen-Objekt mit
NetworkObject an der Wurzel der Testarea —, nicht auf dem
Spieler-Prefab. Folgen des Trägers für das RPC-Paar Brief/Durchsage:
Das Objekt gehört dem Host, der Brief steht deshalb auf
InvokePermission Everyone und liest den
Absender aus dem Netcode-Stempel (SenderClientId); die Durchsage ist
auf InvokePermission Server verriegelt. Erweiterungsregel: ein
Netz-Skript je gemeinsamem System — Türme reisen später als weiteres
Reisegepäck (int für den Bau-Typ) durch dasselbe Methodenpaar, kein
TowerNet je Bau-Sorte. API-Stand dazu: Seit NGO 2.7 gilt das
universelle [Rpc(SendTo…)]-Attribut (Namen enden auf Rpc,
InvokePermission statt RequireOwnership); ServerRpc/ClientRpc aus der
Design-Runde vom 2026-10-23 sind Alt-Bestand, das Projekt läuft auf
NGO 2.13.
Warum: Isors eigener Träger-Entwurf („ein separates Objekt, da drauf
alles, was Netzwerk tut"): Der Spieler existiert beim Szenenstart noch
nicht und gehört genau einem Client — die Belegung ist aber
Gemeinschaftszustand; Besitz bestimmt den Träger. Ein Skript je System
hält das Gemüse im richtigen Korb, wenn die Systeme wachsen.
Verworfen: PathGridNet auf dem Spieler-Prefab (falscher Besitz, falsche
Lebenszeit); ein Netz-Skript je Bau-Typ (verteilt ein System über
viele Dateien).

## 2026-10-28 — Gym-Testweg: NetworkManager-Prefab und TestareaBootstrap

Was: Der NetworkManager ist jetzt ein Prefab
(Assets/Prefabs/Networking) — eine Konfigurations-Quelle für Menü-Weg
und Testarea. TestareaBootstrap (Scripts/GameFlow, Script Execution
Order −100) instanziiert es beim Play direkt in der Testarea und ruft
StartHost; der Singleton-Guard lässt den Menü-Weg unberührt, dort
existiert der Manager schon. Regel daraus: Verdrahten in der
Awake-Phase, Netz-Dienste starten in der Start-Phase — Netcode
registriert seine Nachrichtentypen zwischen OnEnable und Start.
Warum: Menü-freier Play-Klick macht jede Netz-Iteration billig, und
der Host ist selbst Client — der Solo-Lauf im Gym deckt damit den
kompletten RPC-Pfad ab, nur den zweiten Bildschirm nicht (dafür bleibt
der Relay-Test). StartHost im Awake wirft die ILPP-Ausnahme „Allowed
Count: 0" (GitHub-Issue #2986) — Claudes Awake-Rat war falsch, Isors
Umsetzung jeweils korrekt.
Verworfen: der NetworkManager fest in der Testarea-Szene (zweite
Konfigurations-Quelle, Duplikat beim Menü-Weg); StartHost im Awake
(gemessen am ILPP-Fehler); ein StartClient-Knopf im Gym (Mehr-Spieler
testet erst der Multiplayer Play Mode ab P-B3 — ROADMAP).

## 2026-10-29 — Lauf-Konflikt: manueller Befehl storniert die Bestellungen

Was: Ein manueller Laufbefehl (Rechtsklick) leert die komplette
Bestell-Warteschlange — CancelAllOrders in der Kasse zerstört die
Quittungs-Geister, leert Schlange und Auftrags-Flag; der
ClickCommandInput ruft es vor jedem MoveTo. Kein Rückkehr-Zwang.
Anlass: Isors Exploit-Fund im Gym — Bestellung plus Wegklicken baute
bei Ankunft fern, weil HasArrived zielbezogen ist (am aktuellen
Laufziel angekommen), die Kasse es aber auftragsbezogen las (an der
Baustelle angekommen). Bekannter Nebeneffekt: Auch im Bau-Modus
storniert der Rechtsklick die Shift-Reihe, weil der Laufbefehl immer
gilt; der P3-Merkposten „Rechtsklick legt das Werkzeug weg" zieht das
später glatt.
Warum: Die Figur gehorcht dem letzten Befehl — eine Figur, die sich
nach dem Umweg eigenmächtig zur Baustelle zurückzieht, fühlt sich wie
Kontrollverlust an (Isors Spielgefühl-Urteil gegen Claudes
Rückkehr-Empfehlung), zugleich die RTS-Konvention. Nur den aktuellen
Auftrag abzubrechen ginge nicht: Die Kasse zöge im nächsten Frame den
nächsten aus der Schlange und überschriebe den Spieler-Befehl sofort.
Verworfen: das Rückkehr-Modell (Kasse prüft bei Ankunft die Zelle und
schickt die Figur zurück — der kleinste Fix, aber das falsche Gefühl);
Dulden als P3-Merkposten (der geschenkte Hinlauf hätte die
P2-Messrunde zum Fern-Abbau verfälscht); Abbruch nur des aktuellen
Auftrags.

## 2026-10-29 — Abbau-Weg: Grundzustand-Klick, Layer-Erkennung, kein Besitz-Check

Was: Der Verwalten-Klick gilt nur im Grundzustand (kein Werkzeug in
der Hand); im Bau-Modus bleibt Linksklick der Bau-Auftrag. Kacheln
liegen auf dem eigenen Layer PathTile (den BoxCollider trug das Prefab
schon); die Zelle kommt aus der Transform-Position des getroffenen
Objekts, nicht aus dem Treffpunkt — Seitenwand-Treffer liegen auf der
Zellgrenze und runden sonst in die freie Nachbarzelle. TileInfoPanelUI
wohnt auf dem immer aktiven HUD-Objekt und schaltet das Panel-Kind
über eine Referenz; der Abriss-Brief prüft beim Host nur „besetzt?" —
einen Besitz-Check gibt es in P-B2 nicht (ein gemeinsames Gym-Grid;
das Gebiets-Recht kommt mit P-B3, voraussichtlich als Gebiets- statt
Kachel-Prüfung). Die mitreisende Absender-Id bleibt ungenutzt (TODO
im Code).
Warum: Layer sind die grobe Klick-Kategorie, die Feinheit liefert der
Treffer selbst (Objekt samt Komponenten) — das skaliert, ohne je
Objekt-Sorte einen der 29 Layer zu verbrauchen (Isors Sorge); ein
Skript auf dem Panel, das es selbst abschaltet, könnte sich nie wieder
einschalten (Fehlerbild aus Isor's Tower, `Kern/STOERUNGEN.md`-Umfeld
2026-09-01).
Verworfen: selbstgebaute Id-Komponenten fürs Erkennen (der Raycast
liefert das getroffene Objekt gratis); ein Sicherheits-Reset der
gemerkten Zelle auf (0,0) — (0,0) ist eine gültige Zelle, ein Reset,
der Gültigkeit vortäuscht, ist gefährlicher als keiner; eine
Besitz-Tabelle je Kachel schon jetzt (Beschluss vom 2026-10-23:
Gebiets-Recht ab P-B3); Panel-Öffnen auch im Bau-Modus
(P3-Merkposten, Spielgefühl).

## 2026-10-29 — Karten-Blockout: vier gleiche Gebiete, Fluss-Kreuz, ein Terrain

Was: Ein Gebiet ist 50 × 70 Zellen (Zelle 2 m): 10 Zellen Baumring
ringsum (Deko, unbegehbar), darin das Bau-Raster 30 × 30, direkt
darunter der Wirtschaftsbereich 20 × 30 (vorerst unbegehbar — ob die
Figur ihn je betritt, ist offen). Vier Gebiete im 2×2, getrennt durch
ein 10 Zellen breites Fluss-Kreuz; gesamt 110 × 150 Zellen =
220 × 300 m. Alle vier Gebiete **identisch ausgerichtet**: Start-Marker
rechts mittig am Raster (Monster und Figuren-Spawn, leicht versetzt),
Ziel-Marker links mittig, Standardweg als gerade Linie — die Rigs sind
reine verschobene Prefab-Instanzen, nie rotiert oder gespiegelt. Die
Szene heißt **GameWorld** (Haupt-Spielszene; Testarea bleibt das Gym).
Boden ist **ein** Unity-Terrain: Der Fluss ist eine modellierte Senke,
das NavMesh zerfällt beim Backen in vier Inseln (Böschung steiler als
Max Slope, zusätzlich ein NavMesh Modifier Volume „Not Walkable" über
dem Wasser als doppelter Boden) — keine Zonen-Zuweisung nötig, der
Agent kommt schlicht nicht rüber. Blockout-Texturen je **Zone** (Wasser
blau, Wald dunkelgrün, Bau-Raster Gras, Wirtschaft Stein); die
GDD-Zeile „Gebiete optisch leicht verschieden" bleibt bewusst der
Optik-Phase. Alle Maße sind Inspector-Regler; Prüfwert für die
Messrunden: Raster-Querung ~17 s bei 3,5 m/s Agententempo.
Warum: Quadratisches Raster baut Formen leichter nach; 50×50 empfand
Isor als zu groß. Der Fluss ist sichtbare und technische Grenze in
einem. Identische Ausrichtung ist maximal fair, erfüllt die
GDD-Vorgabe „gleiche Lage von Start und Ziel" wörtlich und vermeidet
nie getestete Rig-Rotationen (Isor: „gespiegelt fühlt sich komisch
an"). Ein Terrain statt vier heißt ein Bake und eine Fläche; die
Gebietsgröße war laut GDD ausdrücklich im Prototyp zu bestimmen.
Verworfen: 50×50-Bau-Raster (zu groß); vier Terrains oder Planes;
zur Karten-Mitte gespiegelte Gebiete; NavMesh-Zonen je Spieler
zuweisen (das Insel-Prinzip erledigt es); Gebiets-Unterscheidungs-Optik
schon im Blockout.

## 2026-10-29 — Spielstart: zufällige Game-Id, MatchSetup, Lade-Timeout

Was: Beim Spielstart würfelt der Host einmal die Zuordnung
Spieler → Game-Id 1–4 (Gebiete im Uhrzeigersinn: 1 oben links, 2 oben
rechts, 3 unten rechts, 4 unten links) und verkündet sie an alle.
Gebiet, Figuren-Spawn und Kamera-Start hängen an der Game-Id, nicht an
der Beitritts-Reihenfolge. Träger ist ein eigenes Netz-Skript
**MatchSetup** auf GameNetwork (Ein-Skript-je-System-Regel). Verankert
wird die Zuordnung an der **stabilen UGS-PlayerId**; die flüchtige
ClientId ist nur Laufzeit-Zweitschlüssel. Lade-Phase: Verliert ein
Spieler beim Laden die Verbindung, warten die anderen bis zu einer
Minute, dann wird er entfernt und das Spiel startet ohne ihn
(Umsetzung, sobald der Menü-Weg auf GameWorld zeigt). Sichtbar wird
die Game-Id simpel: als Zahl über der Spielerfigur und einmal im
Gebiet platziert — bewusst keine Farb-Codierung (Isors Farbsehen;
Nachentscheid vom selben Abend).
Warum: Der Zufall entkoppelt die Kartenposition von der
Lobby-Reihenfolge — niemand kennt sein Gebiet vorab, fair für alle
(Isors Entwurf). Netcode vergibt die ClientId in Beitritts-Reihenfolge
und bei jedem Reconnect **neu** — wer je einen Rejoin will, braucht
von Anfang an einen stabilen Schlüssel, und die PlayerId der
UGS-Anmeldung ist genau das.
Verworfen: Gebietszuordnung nach Lobby-Reihenfolge (vorhersehbar,
unfair); die Game-Id nur an die ClientId hängen (stirbt beim ersten
Reconnect).

## 2026-10-29 — Verbindungsverlust: Gebiet friert ein, Rejoin als vorbereitete Erweiterung

Was: Fliegt ein Spieler mitten im Spiel raus, läuft das Spiel weiter;
seine Figur despawnt, sein Gebiet friert ein — die Kacheln bleiben,
denn die Belegung lebt beim Host. Ein Rejoin ist im Prototyp **nicht
gebaut, aber vorbereitet**: Das „Original-Datenpaket" (Isors Wort)
existiert als Host-Belegungstabelle ohnehin, die Durchsage-Empfänger
sind tolerant (Schon-vorhanden-Wächter), und die Game-Id hängt an der
stabilen PlayerId. Der spätere Anbau wäre ein **Willkommenspaket**:
ein gezielter Zustands-Brief des Hosts an den Rückkehrer mit allen
belegten Zellen samt Leger-Id; Schätzung 2–4 h. Gebaut wird er — wenn
überhaupt — erst, wenn das Spiel ansonsten so gut wie fertig ist
(Isors Nachentscheid vom selben Abend); bis dahin gilt nur die
Vorsorge.
Warum: Durchsagen sind Ereignisse — wer sie verpasst hat, erfährt sie
nie; ohne die PlayerId-Verankerung wäre ein Rejoin ein
Architektur-Umbau, mit ihr ein Anbau. Anlass ist Isors Sorge, ein
fehlender Wiedereinstieg könnte in der Bewertung negativ auffallen —
ob das stimmt, klärt eine Unterrichts-Frage, nicht eine Vorab-Baustelle.
Präzisiert den Netz-Entscheid vom 2026-10-23: „Late-Join gibt es
nicht" gilt für den laufenden Prototyp-Spielstand, nicht als Verbot
der Erweiterung.
Verworfen: Rejoin sofort bauen (Prototyp-Budget); das Spiel bei
Verbindungsverlust anhalten oder abbrechen (bestraft die drei
Verbliebenen).

## 2026-10-29 — Meilenstein-Plan: immer eine Version voraus

Was: Interne Fertig-Ziele je Uni-Meilenstein, jeweils rund eine
Version vor dem Abgabetermin (Termine besitzt
`Uni/Semester_3/STUNDENPLAN.md`): Zur Prototyp- und Pitch-Abgabe
(27.11., Präsentation 03.12.) ist der Stand Alpha-nah — Bausteine bis
P-B7 gebaut, Slides und Erkenntnis-PDF deutlich vor dem Termin. Die
Alpha (fällig 08.01.) ist intern Ende November bis Mitte Dezember
fertig — zusätzlich zur Prototyp-Latte heißt das Win-/Lose-Condition,
Core-Feature-complete, stabil. Die Weihnachtslücke (18.12.–03.01.,
kein Unterricht) ist die Optik-Phase: Assets, Shader, Effekte, GUI,
Sound — genau der Beta-Inhalt. Die Beta (fällig 29.01.) ist intern
Anfang Januar fertig, der Goldmaster (fällig 12.02.) Ende Januar; der
Februar ist Feinschliff, Projektreflexion (19.02.) und Portfolio
(26.02.) — und Puffer für Steuer, Stream und Harness. Die benotete
Zwischenprüfung „Projektplanung" (18.12.) speist sich direkt aus
diesem Plan. Ins Pitch-GDD kommen die offiziellen Uni-Termine samt
Pufferzeiten; der interne Vorsprung steht bewusst nicht im GDD.
Warum: Der Vorsprung ist der Puffer für Notfälle, Extras und das
echte Leben — „lieber ausbauen als verlieren" (Isor); dieselbe Linie
wie Fertig-vor-fällig im Semesterplan. Die Krankschreibungs-Tage bis
zum 04.11. sind das Fenster, in dem der Vorsprung wachsen soll. Die
GDD-Vorgabe verlangt realistische Zeitabläufe mit Pufferzeiten — der
interne Plan ist genau dieser Puffer.
Verworfen: auf die Uni-Termine planen (kein Puffer, jede Störung
schlägt durch); den internen Vorsprung ins GDD schreiben (das GDD
trägt die offiziellen Zusagen, nicht die private Latte).

## 2026-10-30 — Meilenstein-Etappen: Fertig-Linien, Inhalte, Wochenplan-Ritual

Was: Die fünf Abgabe-Milestones in Etappen durchentschieden (voller
Zuschnitt: ROADMAP → „Meilenstein-Plan"). Die tragenden Beschlüsse:
**Fertig heißt rund eine Woche vor der Abgabe** — die Fertig-Linien
sind 20.11. (Feature-Stopp Prototyp; gilt nicht für
Core-Loop-Essentielles), 11.12. (benotete GDD-Fassung), 26.12.
(Alpha; Isors Wahl statt 19.12. — zwei Wochen Puffer, die Rest-Ferien
gehören der Optik), 22.01. (Beta), 05.02. (Gold), 16.02./21.02.
(Reflexion/Portfolio). Diese Linien samt Inhalts-Milestones gehen ins
Pitch-GDD — sie sind die verlangten „realistischen Zeitabläufe mit
Pufferzeiten"; privat bleibt nur die Ambition „eine Version voraus".
P-B8 wird gebaut (nicht mehr Default-Streichkandidat), als letzter
Prototyp-Baustein mit Streichrecht im Notfall. Die benotete
Projektplanung bekommt den festen Abschnitt **„Plan gegen
Wirklichkeit"**: Schätzung gegen Grindstone-Messung je Baustein.
Alpha: Win/Lose simpel (Leben null → raus, letzter gewinnt, zurück
ins Menü), erste Spur Audio/Asset als Pipeline-Test. Beta: die
GDD-Zusage „vier Wächter × drei Stufen, vier Gegnertypen" **bleibt**
— Stufen sind Wert-Ausbauten übers Objekt-Panel, Assets kommen aus
den im GDD benannten freien Packs; ins G2 kommt der
Absicherungs-Satz, dass die Stufen-Feinabstimmung in den Messrunden
liegt. Sound: Grundvertonung aus Bibliotheken, der
Audio-Unterricht (ab 18.01.) veredelt. Gold: Messrunden, P3-Polish,
Code-Aufräum-Pass, finale GDD-Fassung; Rejoin-Entscheidung erst am
05.02.-Stand. Dazu das **Wochenplan-Ritual**: sonntags (im
Pflegetag-Takt) wird der Wochenplan aufgestellt und lebt als
oberster Abschnitt der Status-Tafel — was diese Woche gebaut wird,
was schon fertig ist.
Warum: Etappen-Vorgehen auf Isors Wunsch — ein Milestone je
Chat-Block, gezielt beantwortbar. Die Pufferwoche ist zugleich die
Abgabe-Fabrik (Playtests, PDF, Slides, Build entstehen erst mit
fertigem Spiel). Die 4×3-Stufen-Zusage bleibt, weil die Stufen im
eigenen Design Zahlen sind, keine Content-Stücke — der Panel-Weg
existiert seit P-B2.
Verworfen: Alpha-Fertig-Linie 19.12. (Claudes Vorschlag — Isor: zwei
Wochen Puffer reichen, drei wären zu viel); Statistiken, Spielerprofil
und Rematch im GDD (Zusatz-Ideen, sonst wird der Umfang
unrealistisch); ein Trailer für die Gold-Präsentation (gehört nicht
zum Semesterprojekt, vielleicht später); die Wächter-Stufen aufs GDD
kürzen (unnötig — Stufen sind leichtgewichtig).

## 2026-10-30 — Werkzeug-Politik: Tools und Formeln schreibt die AI

Was: Editor-Tools werden gemeinsam designt, aber von der AI **komplett
fertig** geschrieben — kein Block-für-Block; ebenso die Herleitung und
Umsetzung mathematischer Algorithmen (etwa das Monster-Routing).
Selbst getippt werden Tools nur, wenn ein Semesterprojekt es fordert.
Jedes so entstandene Skript wird im Datei-Header deklariert
(`Author: … (design), Claude AI (code)` plus Description-Zeile).
Tool-Skripte tragen das Präfix `Tool_` — eine bewusste Abweichung vom
reinen PascalCase, damit sie im Project-Fenster als Werkzeuge erkennbar
sind. Erstes Stück: `Tool_MapLayout.cs`, ein Gizmo-Zeichner als
GameObject-Komponente statt EditorWindow, alle Inspector-Felder mit
Tooltip. Normaler Spiel-Code bleibt unberührt Isors Lernstoff
(Gerüst plus TODOs, Isor tippt).
Warum: Isors Lernzeit gehört der Spiel-Logik, die er verteidigen und
wiederverwenden muss; Tool- und Formel-Code selbst zu tippen ist ihm
Zeitverschwendung. Die GameObject-Form statt EditorWindow, weil das
Tool nur zeichnet und Werte hält — ein Fenster brächte Editor-API ohne
Nutzen. Die Deklaration, damit bei Abgaben nie Unklarheit entsteht,
was von wem stammt.
Verworfen: Tools Block für Block wie Spiel-Code (übt nichts, was Isor
üben will); EditorWindow-Form (Mehraufwand ohne Mehrwert).

## 2026-10-30 — GameWorld-Anker: Terrain und Kreuz-Mitte

Was: Feste Welt-Anker der Szene GameWorld: Fluss-Kreuz-Mitte bei
(100, 0, 150) — dort sitzt das MapLayout-Tool —, Terrain 250×320 m auf
Position (−25, −100, −10) mit 600 m Höhenspielraum, Spielfeld
x −10…210 / z 0…300. Bau-Raster-Ecken (SW, zugleich Rig-Positionen):
G1 (10, 0, 220) · G2 (130, 0, 220) · G3 (130, 0, 60) · G4 (10, 0, 60),
je 30×30 Zellen à 2 m. Rig-Kinder: EnemySpawnPoint lokal (60, 0, 30)
rechts mittig, EnemyDespawnPoint lokal (0, 0, 30) links mittig — leere
GameObjects ohne Collider, Anzeige kommt per Gizmo.
Warum: Das Terrain größer als das Spielfeld, damit der Rand nie ins
Leere fällt; die krummen Anker folgen aus Kreuz-Mitte minus halber
Terrain-Größe. Marker ohne Collider, damit Bau- und Klick-Raycasts
nichts Fremdes treffen. Die Zahlen stehen hier, damit keine Session
sie aus der Szene zurückrechnen muss.
Verworfen: Marker als sichtbare Primitive (Collider im Raycast-Weg).

## 2026-10-30 — Monster-Lauf: Wander-Modell, Rollback, Solo-Lernraum

Was: Das Lauf- und Gültigkeits-Design des Kern-Systems, in sieben
Punkten. **(1)** Monster laufen ausschließlich auf Kacheln, nie auf
Gras; sie nutzen kein NavMesh, sondern folgen vorberechneten
Wegpunkten (Zellmittelpunkte, Höhe Kachel-Oberkante) — das NavMesh
gehört allein der Spielfigur. **(2) Wander-Modell:** Jedes Monster
merkt sich besuchte Kacheln; an echten Gabelungen splitten die Monster
abwechselnd, auch in längere Arme; betreten wird nur, was das Ziel ohne
besuchte Kacheln noch erreicht. Sackgassen und Ringe bleiben
unbetretener Vorrat. Beweisbar: kein Kreisel, jede Ankunft, kein
verbotenes Layout — flächig geklebte Kacheln („Klumpen") zählen als
eine Kreuzung und werden auf kürzestem Weg durchquert. **(3)
Gültigkeit:** Spawn-Zelle und Ziel-Zelle verbunden, geprüft nach jedem
Legen/Entfernen; ungültig → alle Kacheln färben sich (vorerst Rot,
Farbwahl in den Settings als benannte Erweiterung), gebaut werden darf
weiter. **(4) Rollback („Last known good"):** Beim Wellenstart gültig →
Stand wird neuer Rückfallpunkt (Kopie der Belegungstabelle beim Host,
nur im Arbeitsspeicher); ungültig → letzter gültiger Stand wird
wiederhergestellt, Türme im Weg entfernt und voll erstattet (Kauf plus
Upgrades), überzählige Kacheln 1:1 in den Vorrat. Der Standardweg
garantiert Runde 1 — per Induktion existiert immer ein Rückfallpunkt.
**(5)** Feste Eintritts- und Austritts-Zelle neben Spawn- und
Ziel-Marker; der Standardweg ist die gerade Kachel-Linie dazwischen.
**(6)** Routen-Anzeige (Pfeile auf den Kacheln: sieben
Richtungs-Kombinationen, per Drehung vier Sprites) nur im Solo, dort
per Schaltfläche an- und abschaltbar; Multiplayer zeigt nur die
Warnfärbung. **(7)** Solo fragt beim Start einmal „Tutorial — ja/nein?"
für Info-Tipps; die Architektur dazu: eine zentrale Weg-Rechnung
(Ausbau von `PathConnectivity`) rechnet einmal pro Kachel-Änderung und
hält das Ergebnis, alle Leser (Gizmo, Warnfärbung, Rollback,
Monster-Routen) fragen nur ab. Gebaut wird in Ausbaustufen entlang der
Abhängigkeiten: erst Flood Fill plus Gizmo (P-B3), dann Gültigkeit und
Rollback, zuletzt das Routing.
**Ersetzt:** die Gerade-Linie-Regel aus „2026-10-17 — Weg: Standardweg
ab Start, Zusammenhang, gerade Linie" (Monster betreten nie mehr Gras;
Standardweg und Kachel-Sperre bleiben) und die Gabelungs-Teilung aus
„2026-10-16 — Sende-Ziel und Gabelungs-Regel" (das Abwechselnd lebt im
Wander-Modell weiter, die Sende-Ziel-Regel bleibt unberührt).
Warum: Isors Kernargument — die Karte ist zu groß zum Abzählen; wenn
Monster eine gebaute Abzweigung grundlos ignorieren, ist das
unerklärlicher Frust, also nehmen sie jede echte Gabelung. Das
Wander-Modell gibt maximale Baufreiheit (Verlängerungen und Schleifen
sind Strategie, keine Fehler) und bleibt deterministisch
netzwerk-synchron, weil alles aus denselben Host-Kacheldaten
vorberechnet wird. Rollback statt Bestrafung: Die Warnung ist die
ganze Bauphase sichtbar, die Strafe ist nur verlorene Bauzeit — volle
Erstattung hält sie mild. Solo/Multiplayer-Trennung: Im Sandkasten
lernen, im Versus Können zeigen.
Verworfen: Monster warten oder laufen gerade Linie bei unfertigem Weg
(ersetzt — die Welle startet nie auf ungültigem Stand); lokale
Raycast-KI je Monster (kann „kürzer" nicht wissen, Physik-Abfragen für
eine Frage, die die Datentabelle beantwortet); reines
Kürzeste-Route-Modell (ignoriert ungleich lange Gabelungen — Isors
Frust-Szenario); Wasser-Modell „nur Richtung Ziel" (ignoriert
Umweg-Arme, dasselbe Problem); 2×2-Bauverbot (unnötig, sobald Klumpen
als eine Kreuzung zählen); Zufalls-Split (bestraft Planung, bräuchte
synchronisierte Würfe — bleibt Prüf-Variante); Schritt-/Zeitlimit
gegen Ringe (würde auch ehrliche lange Wege treffen); Routen-Anzeige
auch im Multiplayer (nähme dem Versus die Könnens-Probe).

## 2026-10-31 — Bau-Regel: gebaut wird nur bei vollem Weg

Was: Ein Bau-Auftrag wird bei Ankunft nur ausgeführt, wenn der
NavMeshAgent seinen Weg vollständig gehen konnte — der Motor bekommt
neben `HasArrived` die zweite Eigenschaft `HasFullPath`
(`pathStatus == PathComplete`), und die Queue baut nur, wenn beide
wahr sind; Verwerfen räumt trotzdem auf (Geist weg, nächster
Auftrag). Kein eigener Reichweiten-Regler: „kurz davor" ist die
`stoppingDistance` des Agents, einstellbar am Player-Prefab.
Verworfen wird still; ein „geht nicht"-Feedback und die
Vorab-Prüfung beim Hovern (Geist gar nicht erst zeigen, wenn kein
Weg hinführt) stehen auf der P3-Merkliste.
Warum: Der Agent klemmt unerreichbare Ziele auf den Inselrand und
meldet dort „angekommen" — ohne das Tor entstand die Kachel trotzdem
(gefunden beim ersten GameWorld-Lauf, sichtbar gemacht durch den
Falsch-Rig-Bug). Das Wissen über Wege gehört dem Motor („the only
place that talks to the NavMeshAgent"), die Queue fragt nur —
deshalb kein Abstandsmessen in der Queue.
Verworfen: eigenes `_buildReach`-Feld in der Queue (doppelter
Besitzer neben stoppingDistance); Distanz messen statt den
NavMesh fragen (pathStatus beantwortet genau diese Frage).

## 2026-10-31 — Rig-Zuweisung: Brett statt Brief, Zuweisung statt Suche

Was: Die beim Spielstart gewürfelte Zuordnung Game-Id → Spieler
(Beschluss „Spielstart", 2026-10-29) wird als **Schwarzes Brett**
geteilt: MatchSetup schreibt sie host-seitig in einen
Netzwerk-Zustand (NetworkVariable/NetworkList), den Netcode auf
alle Rechner spiegelt; jeder liest, wann er bereit ist. Befüllt wird
das Brett per **Losbeutel**: alle ClientIds in eine lokale Liste, je
Runde einen zufälligen Index ziehen, den Gezogenen hinten ans Brett
anhängen (Platz = Game-Id) und aus dem Beutel entfernen — Zufall ohne
Dopplung, lokal gemischt, weil jede Brett-Änderung gefunkt würde. MatchSetup
ist Szenen-Objekt auf GameNetwork und hält die vier Rigs als
Inspector-Felder — gespawnte Figuren (BuildOrderQueue u. a.) holen
ihr Rig per Anfrage an MatchSetup, nie mehr per Szenen-Suche
(`FindFirstObjectByType` ist in der GameWorld mit vier Rigs
grundsätzlich falsch und obendrein deprecated — Instance-ID-Ordnung,
nicht Hierarchie). Grid und View gehören paarweise zum Rig.
Warum: Durchsagen sind Ereignisse — wer beim Senden nicht bereit
ist, erfährt sie nie (dasselbe Argument wie im
Verbindungsverlust-Beschluss); das Brett löst das Spawn-Timing von
selbst und ist zugleich die Rejoin-Vorsorge. Auslöser war der
Falsch-Rig-Bug vom 2026-10-31: Die Suche lieferte Rig 4, Laufziel
und Quittungs-Geist lagen im fremden Gebiet.
Verworfen: RPC-Durchsage als Transport (verpassbar); eine bessere
Suchfunktion (FindAnyObjectByType — „irgendeins von vier" kann nie
richtig sein); Rig-Suche per GameObject-Name (String-Kopplung).

## 2026-10-31 — Bau-Input gehört dem Spieler: ein BuildModeController

Was: Der BuildModeController zieht vom Rig-Prefab auf ein einzelnes
Szenen-Objekt (`BuildMode` unter `---SYSTEM---`) — es gibt eine Maus,
einen Spieler, ein aktives Werkzeug, also einen Controller. Sein Grid
holt er zur Laufzeit von MatchSetup (gleiches Muster wie die
BuildOrderQueue); der TileGhost wird ebenfalls eine einzelne
Szenen-Instanz statt ein Kind je Rig. Die Testarea bekommt dieselbe
Struktur (MatchSetup mit Ein-Rig-Array), damit beide Szenen eine
Architektur teilen. Dazu Isors fester Maßstab, ab jetzt Leitlinie:
Architektur-Sauberkeit hat Vorrang vor Umbaugröße — Besitzfrage
zuerst, bewusste Ausbaustufen sind erlaubt, werden aber als Naht
benannt.
Warum: In der Vier-Rig-GameWorld lauschten vier Controller auf
dieselben globalen Input-Actions; ihre Baumodus-Zustände liefen beim
ersten Platzieren auseinander (nur der gültige legt das Werkzeug weg),
wonach fremde Controller im Verwalten-Modus Panels mit fremden
Zellindizes öffneten. Vier Kopien, von denen drei schlafen, würden die
falsche Aussage „Input ist Rig-Sache" einbetonieren — der Kopf des
Skripts sagt selbst „Local only, like the camera".
Verworfen: vier Controller mit Selbst-Abschaltung der fremden
(Minimal-Änderung, aber falscher Besitz); den Controller auf die
Spielerfigur legen (gespawntes Prefab kann Ghost, Panel und Actions
nicht halten — dasselbe Szenen-Referenz-Problem wie bei der Queue).

## 2026-11-02 — Standardweg: lokal gebaut, Startzustand ist Szenen-Wissen

Was: Die gerade Start-Linie (Beschluss „Monster-Lauf", Punkt 5) baut
jeder Rechner beim Szenen-Start **selbst**: das neue
`DefaultPathBuilder`-Skript am Rig holt die Eintritts-/Austritts-Zelle
von `PathConnectivity` (dort wurde die Marker-Rechnung öffentlich und
bekam das Austritts-Geschwister) und legt je Zelle das bekannte Paar
Grid-Belegen plus View-Kachel — in `Start`, weil Grid und View ihre
Tabellen in `Awake` bauen. Dabei wird die Ein-Schreibstelle-Regel
**präzisiert**, nicht gebrochen: „Die Durchsage ist die einzige
Stelle, die Grid und View schreibt" gilt für **Laufzeit-Änderungen
durch Spieler**; Anfangszustand ist Szenen-Wissen und wird lokal
geschrieben — wie das Terrain, das auch niemand funkt.
Warum: Die Linie leitet sich vollständig aus Daten ab, die jeder
Rechner identisch besitzt (Szene, Marker, Rastermaße) — dieselbe
Rechnung ergibt überall dasselbe Ergebnis, es gibt nichts zu
übertragen. Der Netz-Weg hätte die PathGridNet-Vier-Rig-Naht sofort
fällig gemacht und Ereignisse für Anfangszustand benutzt — exakt die
Verpassbarkeit, gegen die das Brett gebaut wurde.
Verworfen: Host verkündet jede Start-Kachel per Durchsage (dreißig
Nachrichten für etwas, das jeder selbst weiß; verpassbar; zieht die
Vier-Rig-Naht vor); Linie ins Brett legen (Brett ist für Zustand, der
sich je Match unterscheidet — die Linie ist immer gleich).

## 2026-11-02 — Kachel-Sperre: nur Eintritts- und Austritts-Zelle

Was: Gesperrt gegen Abriss sind genau **zwei** Zellen je Gebiet — die
Eintritts- und die Austritts-Zelle der Start-Linie. Das Wissen wohnt
im `PathGrid` (Daten-Besitzerin: Liste `_lockedCells`, `LockCell`,
`IsLocked`, kein Unlock — die Sperre gilt das ganze Match), gesetzt
vom `DefaultPathBuilder` nach dem Legen, geprüft host-seitig als
zweiter Wächter in `RequestRemoveTileRpc` — formgleich mit dem
`IsOccupied`-Wächter, Ablehnung still. Die Kacheln **dazwischen**
bleiben abreißbar: Umbauen ist die Strategie, Gültigkeits-Warnung und
Rollback fangen den Rest. Bauen auf gesperrte Zellen blockt schon der
vorhandene Belegt-Wächter, da gesperrte Zellen immer belegt sind.
Warum: Ohne Eintritt oder Austritt gibt es keinen gültigen Weg mehr,
den Umbauen retten könnte — der Rollback hätte keinen Rückfallpunkt
mit diesen Zellen, wenn sie je frei würden. Alles darüber hinaus zu
sperren würde dem Spieler Strategie wegnehmen.
Verworfen: die ganze Start-Linie sperren (nimmt das Umbauen, also das
Spiel); Sperre im Netz-Skript halten (PathGridNet ist Transport, das
Grid ist die Daten-Besitzerin); Spieler-Feedback beim abgelehnten
Abriss (P3-Merkliste, zusammen mit dem Panel-Verhalten der End-Zellen
— Playtest entscheidet, ob sie Panel und Upgrades bekommen).

## 2026-11-02 — Monster: der Host simuliert, alle anderen zeigen an

Was: Monster sind host-gespawnte NetworkObjects. Die **Simulation**
(Bewegung Zellmitte zu Zellmitte, Ankunfts-Prüfung, Leben-Abzug,
Despawn) läuft ausschließlich beim Host hinter einer `IsServer`-Wache —
das Spiegelbild der `IsOwner`-Wache der Spielerfigur; die
**Darstellung** (Mesh, später Healthbar und Effekte) läuft überall.
Positionen reisen per NetworkTransform mit Server-Autorität (dort die
Werkseinstellung — nichts umzustellen). Keine Physik, kein NavMesh:
Der Host schiebt die Position selbst, das NavMesh bleibt den
Spielerfiguren.
Warum: Ein laufendes Monster ist laufender Weltzustand, und jeder
geteilte Zustand hat bei uns genau einen Schreiber („Host als
Buchhalter", 2026-10-23 — dasselbe Prinzip wie Kachel-Durchsage und
Game-Id-Brett). Lokale Simulation driftet, weil Frames nie gleich
getaktet sind; sobald Folgenreiches an der Position hängt
(Turmschuss, Leben-Abzug), kippen die Stände in verschiedene
Ergebnisse, und keiner wäre „der richtige". Der Host-Weg heilt
Abweichungen von selbst: Das nächste Positions-Paket überschreibt mit
der Wahrheit. Abgrenzung zum Standardweg-Beschluss: Die Linie ist
einmaliges Szenen-Wissen, ein Monster lebt durch Zeit — die
Prüffrage „könnte ein Rechner das Ergebnis falsch haben?" trennt die
beiden.
Verworfen: Monster lokal auf jedem Rechner (Drift, vier Wahrheiten);
Lockstep (alle simulieren bitgleich, nur Eingaben reisen — braucht
festen Tick, deterministische Ganzzahl-Mathematik und identische
Reihenfolge von allem, eine Abweichung spaltet die Partie ohne
Reparaturweg; kauft Bandbreite, die erst bei Einheiten-Massen à la
RTS fehlt, nicht bei ein paar Dutzend Monstern). Client-Vorhersage
bleibt benannte Erweiterung wie beim Netz-Beschluss vom 2026-10-23.

## 2026-11-02 — Monster-Typen: Steckbrief-Assets statt Klassen-Pyramide

Was: Es gibt **ein** Monster-Skript (den Läufer) und je Monster-Typ
ein ScriptableObject als Steckbrief: Tempo, Leben, Diamant-Preis,
Einkommens-Plus, Leben-Kosten am Ziel, Optik. Ein neuer Typ ist ein
neues Asset, null Zeilen Code; der Boss ist dieselbe Klasse mit
dickeren Zahlen (Leben-Kosten 5, Siegbedingungs-Beschluss
2026-10-16). Übers Netz reist nur die Typ-Nummer — die Steckbriefe
sind Szenen-Wissen, identisch auf jedem Rechner; ein Array der
Steckbriefe macht den Index zur Bedeutung (dasselbe
Platz-ist-Bedeutung-Muster wie SceneId und Game-Id). Vererbung
entsteht erst beim ersten echten **Verhaltens**-Unterschied (das
fliegende Monster: anderes Laufen) — dann an der Stelle, die der
Unterschied verlangt.
Warum: Klassen folgen Verhalten, Assets folgen Zahlen. Grunt und Boss
unterscheiden sich nur in Zahlen; eine Klasse, deren Inhalt „andere
Werte im Konstruktor" ist, trägt kein Verhalten und ist bei der
Abgabe schwer zu verteidigen. Neue Typen ohne Code-Änderung können
nichts Bestehendes brechen (Isors Maßstab „nicht tausendmal
anfassen"), Balancing läuft im Inspector zwischen zwei Play-Läufen —
konsequente Fortsetzung des Awake-Seed-Musters.
Verworfen: MonsterBase-Hierarchie auf Vorrat (die Trennstelle würde
heute geraten statt vom echten Unterschied diktiert — eine falsch
sitzende Hierarchie umzubauen ist teurer als eine richtige später
einzuziehen); Zahlen je Typ im Prefab statt im SO (je Typ ein
Prefab-Klon, Werte doppelt gepflegt).

## 2026-11-02 — HUD-Panels: eine abstrakte Basisklasse

Was: Alle Info-Panels erben von `InfoPanelUI` (abstrakt): Die Basis
besitzt den Panel-Root und das Paar `ShowPanel`/`OnCloseClicked`,
jeder Erbe seinen Kontext und seine Knöpfe — `TileInfoPanelUI` die
Zelle samt Abriss, `SendBuildingPanelUI` den Sende-Knopf. Braucht ein
Erbe Kontext beim Öffnen, überlädt er `ShowPanel` (gleicher Name,
andere Parameter) und ruft das geerbte Zeigen. Kein „Base"-Suffix im
Namen: `abstract` ist das Compiler-Gesetz, der Name bleibt der
Ist-ein-Satz (`TileInfoPanelUI : InfoPanelUI`).
Warum: Isors eigener Vorschlag vor dem zweiten Panel — geteiltes
Verhalten plus ein konkreter zweiter Fall ist der richtige Zeitpunkt
für Vererbung; der zweite Erbe war danach fast gratis. Merksatz:
gemeinsamer **Code** → Basisklasse, gemeinsame **Fähigkeit** ohne
Code → Interface (das kommt später z. B. als IDamageable über
Monster, Gebäude und Türme hinweg).
Verworfen: Interface statt Basisklasse (hätte Panel-Root und beide
Methodenkörper in jeden Erben kopiert — genau das Duplikat, das weg
sollte); Kachel-Wissen in der Basis (`_net`/`_cellPos` gehören dem
Kachel-Erben — Besitzfrage); Name „InfoPanelBase" (Namens-Bitte statt
Compiler-Gesetz).
Nachtrag 2026-11-03/04: Die Überlade-Lösung ist abgelöst — von außen
klopft man an die Namens-Tür des Erben (`OpenForTile(cell, rigId)`,
`OpenForBuilding()`), das geerbte `ShowPanel` ist **protected**: das
Zeigen bleibt Familiensache (Türen-Regel; Auslöser war Isors zweimal
angemahnte Namenskritik an der Doppelbedeutung von ShowPanel).
Schließen bleibt public für den X-Knopf. Dazu kamen die
Ein-Panel-Regel in die Basis (statisches Feld `_currentOpenPanel` —
die Datenstruktur erzwingt die Regel) samt `CloseOpenPanel` als
statischem Dienst, und das Ziehen des Kachel-Werkzeugs schließt das
offene Panel („die letzte Absicht gewinnt"). Diese Spezialfälle sind
Zwischenstand: Die Bühne (Eintrag 2026-11-04) löst sie ab, sobald sie
fertig gebaut ist.

## 2026-11-02 — Sende-Panel: zwei Wege hinein, nur das eigene Gebäude

Was: Das Sende-Panel öffnet auf **zwei** Wegen — HUD-Knopf (OnClick →
geerbtes `ShowPanel`, null neuer Code) und Welt-Klick aufs
Sendegebäude. Der Welt-Klick läuft im neuen `SendBuildingSelector`
(Spieler-Eingabe, wohnt beim BuildModeController-Objekt): Raycast nur
auf die **generische** Layer `Clickable`, dann Ausweis-Kontrolle per
`TryGetComponent<SendBuilding>`, dann Game-ID-Vergleich — das
`SendBuilding` am Würfel trägt seine Besitzer-Game-ID als
Szenen-Wissen (wie die Rig-Reihenfolge), der Selector vergleicht mit
der eigenen aus MatchSetup. Die UI-Wache ist Komfort; die echte Wache
steht host-seitig im Brief-Empfänger.
Warum: Beide Wege sind beschlossenes UX (Isor: Spieler wollen beides).
Layer sind knapp (32, Bitmaske vor dem Treffer) — sie bleiben grobe
Türsteher-Kategorien; **was** getroffen wurde, sagt die Komponente:
Compiler-geprüft statt vertippbarer Tag-String, und sie liefert das
Objekt gleich mit, das die Game-ID sowieso tragen muss.
Verworfen: eine Layer je Objektsorte (skaliert nicht über 32);
Tag-Vergleich (String, liefert nichts in die Hand); Klick-Code im
BuildModeController (Auswählen ist kein Bauen — anderer Besitzer).
Benannte Nähte, Aufräum-Runde auf grünem Stand beschlossen: die
Ein-Panel-Regel in der Basis (heute können zwei Panels zugleich
offen stehen) und der Klick-Verteiler — ein Ray, der per Ausweis
verteilt — fällig ab dem **dritten** Klickbaren (Türme). Eingelöst
am 2026-11-03/04: Die Ein-Panel-Regel steht in der Basis, und der
Klick-Verteiler-Entscheid ist bestätigt — er kommt mit P-B7.

## 2026-11-03 — Sende-Brief: nur die Typ-Nummer reist

Was: Der `MonsterSpawner` (GameNetwork, bei den gemeinsamen Systemen)
empfängt `RequestSendMonsterRpc(int monsterTypeIndex)` — der Brief
trägt **nur die Typ-Nummer**. Der Katalog (`MonsterDefinition[]`,
Platz = Nummer, Grunt = 0) ist Szenen-Wissen. Der Host wacht
(Nummer im gültigen Fenster, Absender auf dem Brett — die ClientId
liefert der RPC selbst), baut die Route selbst (V1: Eintritts- bis
Austritts-Zelle des eigenen Rigs über PathConnectivity und
TranslateToWorldPos; das Ring-Ziel kommt mit P-B5) und spawnt in
drei Schritten: Instantiate, `InitializeMonster` (lokal füttern),
`NetworkObject.Spawn()`. **Spawn ist die Durchsage** — ein eigenes
Announce-RPC gibt es nicht. Wegpunkte, Steckbrief und Lebenspunkte
bleiben host-lokal; kein `SpawnWithOwnership`, Monster gehören dem
Server.
Warum: Dem Host nichts erzählen, was er selbst nachschlagen kann
(dieselbe Regel wie beim Kachel-Brief); die Gäste simulieren nicht
und brauchen die Daten nicht — die Spawn-Durchsage trägt nur
Katalognummer, Netz-ID und Position, die Hülle entsteht je Rechner
aus der eigenen Prefab-Liste. Die spätere Diamanten-Wache gehört
genau hierhin: Das Konto wird Host-Brett, das UI graut nur aus —
UI höflich, Host misstrauisch.
Verworfen: Wegpunkte oder Werte im Brief (Host weiß sie selbst, ein
Client könnte lügen); eigenes Announce-RPC (der NGO-Spawn ist die
Durchsage schon); Kosten-Prüfung nur im Client (veraltete Kopie,
Doppelklick-Rennen, manipulierbar).

## 2026-11-04 — Spawn-Reise: der Spawner fragt das NavMesh, platziert wird per Warp-Brief

Was: Der `PlayerSpawner` prüft jeden Spawnpunkt mit
`NavMesh.SamplePosition` (Suchradius als Inspector-Feld; Fehlschlag =
Editor-LogError, kein Spawn), instanziiert am Treffer und schickt dem
Owner **nach** dem Spawn einen Warp-Brief: `WarpToSpawnRpc(Vector3)`
mit `SendTo.Owner`, der Motor ruft `_agent.Warp(...)` — die einzige
legale Platzierung eines NavMeshAgents. Die Wurzel des Player-Prefabs
steht auf 0/0/0 (Isor genullt, sie stand bei −404/1/31). Grundlage
ist der NGO-Quellcode statt Spekulation: `NetworkSpawnManager.cs`
Zeile 935 instanziiert **ohne** Position, Zeile 946 setzt sie erst
danach — auf Gast-Rechnern wird ein Spieler in der Prefab-Pose
geboren, und bei Owner-Autorität zählt danach allein der Stand des
Owner-Rechners. Der Warp-Brief setzt deshalb genau dort an, wo die
Wahrheit wohnt. Doppeltest Host + Client danach grün.
Warum: Die Spawn-Jagd vom 2026-11-03 fand drei gestapelte Ursachen
(Spawnpunkte auf Y=0 unterm NavMesh, Prefab-Wurzel weit abseits,
Agent klemmt nach rohem Versetzen) — jede Einzelmaßnahme wirkte nur
halb, und erst der Quelltext-Beweis erklärte, warum der Client-Spieler
„halb in der Erde" hing, obwohl der Inspector richtige Werte zeigte
(zwei Zeitpunkte: Geburt gegen Abgleich).
Verworfen: Y-Werte von Hand nachsetzen (heilt das Symptom, nicht die
Geburt in der Prefab-Pose); auf Synchronize Transform vertrauen (läuft
einmalig beim Spawn und verliert gegen die Owner-Autorität);
Transform direkt setzen ohne Warp (der Agent schnappt zurück).

## 2026-11-04 — Rig-Naht gezogen: Variante A, der Brief nennt sein Rig

Was: Alle vier Bau-Briefe im `PathGridNet` tragen als ersten Parameter
`int rigId` — Anfragen wie Durchsagen. Der Host wacht als
Revier-Wache: `GetGameId(SenderClientId) != rigId` → stille Ablehnung;
danach holt er Grid und View aus dem Rig-Register des Bretts
(`MatchSetup.GetRigGrid` und neu `GetRigView` samt `_rigViews`-Feld).
`rigId == gameId` ist Spielregel, keine Namensdopplung: das Brett sagt
*wer*, der Brief *wo*. Sender halten ihre Id als Feld (der
BuildModeController löst sie mit dem Grid auf, die Queue über
`OwnerClientId`); das Kachel-Panel bekommt sie beim Öffnen mitgegeben
(`OpenForTile(cell, rigId)`), weil es kein NetworkBehaviour ist. Eine
`IsInside`-Wache im Controller schließt zugleich das Leck, dass sich
Panels fremder Kacheln öffnen ließen. Ergebnis im Doppeltest: Jeder
baut nur noch auf dem eigenen Feld. Der `MonsterSpawner` war bereits
rig-richtig und blieb unangetastet.
Warum: Vorgezogen aus der benannten Naht vom 2026-10-31 („bis dahin
von Hand auf Rig_1 verdrahtet"), weil der Multiplayer-Doppeltest sonst
gegen ein falsch verdrahtetes Brett getestet hätte. Variante A behält
die eine Mailbox und macht die Adresse zum Briefinhalt — dieselbe
Host-misstrauisch-Linie wie alle bisherigen Wachen.
Verworfen: Variante B, ein Netz-Skript je Rig (vier Mailboxen, mehr
Szenen-Verdrahtung, kein Gewinn bei vier Rigs); Grid und View je
Aufruf frisch suchen statt Register (wiederholte Suche — und die
Zuordnung gehört dem Brett, Besitzfrage); den Parameter nach gameId
umbenennen (der Brief adressiert ein Rig; dass der Wert der Game-Id
gleicht, ist Spielregel und steht im Glossar).

## 2026-11-04 — Bühne statt Spezialfälle: IUiMode und ActiveUiMode (Bau gestartet)

Was: Die UI-Exklusivität wird verallgemeinert. Jeder UI-Modus — die
Info-Panels, das Kachel-Werkzeug, später der Sende-Ring — implementiert
`IUiMode { void ExitMode(); }`; eine statische Registratur
`ActiveUiMode` (`Claim`/`Release`) hält, wer auf der Bühne steht, und
lässt beim Claim den Vorgänger abtreten. Ablage nach der neuen
Interface-Regel: `Scripts/Interfaces/UiMode/IUiMode.cs` (**gebaut am
2026-11-04, Block 1**) und `Scripts/UiMode/ActiveUiMode.cs`
(Block 2, offen). Nach dem Umbau fallen die Spezialfälle: das statische
`_currentOpenPanel` samt `CloseOpenPanel` in der Panel-Basis und das
Panel-Schließen im `ToggleTileTool`.
Warum: Isors Befund — Panel-gegen-Panel und Werkzeug-gegen-Panel waren
schon zwei Paar-Spezialfälle, und jeder neue Modus hätte weitere Paare
erzeugt („unsere Architektur wird grad schlechter"). Die Bühne macht
Exklusivität zu einer Regel mit genau einem Besitzer.
Verworfen: Observer-Events zwischen den Beteiligten (mehr Verdrahtung,
Reihenfolge unklar, und es blieben Paare); beim Zwischenstand bleiben
(trägt nicht über P-B5 hinaus).
Nachtrag 2026-11-05/07: Blocks 2 und 3 sind gebaut, die
Alt-Spezialfälle (`_currentOpenPanel`, `CloseOpenPanel`,
Panel-Schließen im Werkzeug) sind gelöscht — Sichtprüfung sechs
Punkte grün (LOG). Korrektur zum Block-1-Halbsatz oben: Das `public`
am Interface-Vertrag **bleibt bewusst stehen** (Isor, 2026-11-05: es
zeigt direkt, was es ist — Lesbarkeit schlägt die Redundanz-Regel);
die ursprüngliche Fassung dieses Eintrags behauptete das Gegenteil.

## 2026-11-04 — Aufräum-Durchgang: das Ordnungssystem angewandt

Was: Das neue Kern-Ordnungssystem (`Kern/DECISIONS.md` 2026-11-04,
Regeln in `CODE_GUIDELINES.md`) in einem Durchgang auf den ganzen
Bestand angewandt — Isor im Editor, Claude mit Arbeitsliste und
Datei-Kontrolle. Projektspezifische Festlegungen dabei:
**`Scripts/Sending/`** ist eigenes System (SendBuilding +
SendBuildingSelector; der Sende-Ring aus P-B5 kommt dazu) — das
Wort „Building" im Namen macht das Sendegebäude nicht zum Bausystem.
`MonsterSpawner` → `Monsters/` (Netz ist sein Werkzeug, nicht sein
Fach), `BuildOrderQueue` → `Building/` (liegt nur netz-bedingt auf
dem Spieler-Prefab). Beide Szenen tragen die drei Zonen; die
NavMesh-Blocker heißen englisch (`NavBlock_River_…`) und wohnen in
World — die Sperre liegt an einem Ort. `MatchSetup` bleibt auf
GameNetwork: NetworkBehaviour braucht einen gespawnten Netz-Träger,
ein eigenes Empty hätte die Brett-Synchronisation still beendet.
Funde des Kontroll-Laufs: Material mit Textur-Kürzel
(`T_ClickMarkerRing.mat` → `M_`), LobbyPlayer-Prefab war beim
Umbenennen zu „P_NetworkManager" geworden (Skript-Beweis per GUID,
Namenstausch in zwei Schritten, nichts gebrochen — Unity referenziert
GUIDs, nicht Namen). Play-Test Host + Client danach sauber.
Warum: Isors Stopp vor der Weiterarbeit — zu viele Baustellen ohne
sichtbares Ordnungssystem; Regeln standen verstreut und der Bestand
wich ab. Die System-Frage statt Träger-Frage löst genau die Fälle,
die ihn störten (Send-Zeug unter Player, Spawner unter Networking).
Verworfen: Sendegebäude in `Building/` lassen (Wortgleichheit ist
kein Sortierkriterium) · MatchSetup auf ein eigenes Szenen-Empty
(sichtbarer, aber funktional tot) · Testarea von den Regeln
ausnehmen (gerade dort wird umgebaut).
Offen als Merkposten: `Settings/`-Template-Reste (SampleSceneProfile,
Mobile_*) erst nach Graphics-Prüfung anfassen · Testarea-Wandnamen
(„WallVerical", Leerzeichen) bei Gelegenheit · `Assets/Editor/`
entsteht erst mit dem ersten reinen Editor-Skript ·
MainMenu-Zonen erst bei der Menü-Überarbeitung (Isor, 2026-11-04).

## 2026-11-07 — Werkzeug-Politik präzisiert: Formeln ja, Code nein

Was: Der Algorithmen-Teil der Werkzeug-Politik vom 2026-10-30 ist
geändert: Bei mathematischen Algorithmen (etwa dem Monster-Routing)
liefert Claude **nur Herleitung und Formeln** — den Code tippt Isor,
wie allen übrigen Spiel-Code. Komplett von Claude geschrieben (und im
Header deklariert) werden weiterhin ausschließlich Editor-Tools. Löst
aus dem Eintrag „2026-10-30 — Werkzeug-Politik" den Halbsatz „ebenso
die Herleitung und **Umsetzung** mathematischer Algorithmen" ab; der
Tool-Teil samt `Tool_`-Präfix und Deklaration gilt unverändert.
Warum: Isors Einspruch beim Routing-Start — ein Algorithmus ist
Spiel-Logik, die er bei der Abgabe verteidigen muss, kein Werkzeug
neben dem Spiel. „Du gibst mir Formeln, an die ich mich halte; ich
tippe trotzdem."
Verworfen: das Routing komplett von Claude schreiben lassen (stand so
in ROADMAP und Politik — übt genau das nicht, was das Semester prüft).

## 2026-11-07 — Zellinhalt statt Belegt-Bit: CellContent, zwei Fragen

Was: Die Bau-Tabelle im `PathGrid` speichert je Zelle ein
`CellContent`-Enum statt eines bool: `Empty` (zwingend Mitglied 0 — ein
frisches Enum-Array ist lauter Nullen, die Tabelle startet gratis
leer), `Tile`, `Tower` (vorgemerkt, erster Schreiber kommt mit P-B7);
Reihenfolge für immer fix (Enum-Sicherheit), Neues hängt hinten an.
Darauf zwei Fragen mit zwei Besitzern: `IsOccupied` ist die
**Bau-Frage** (belegt?, außerhalb zählt als belegt — Vertrag
unverändert), neu `HasTile` die **Lauf-Frage** (trägt die Zelle eine
Kachel?, außerhalb zählt als nein — da läuft niemand). `SetContent`
ersetzt `SetOccupied`; alles Laufende (`CollectReachableCells`,
`CanReachExit`) fragt `HasTile`. Ablage: eigener Ordner
`Scripts/Enums/<System>/`, **eine Datei je Enum** — spiegelt die
Interface-Regel vom 2026-11-04.
Warum: Türme sind sicher, und ein bool kann „belegt" nicht von
„begehbar" trennen — das Routing wäre später über Turm-Zellen
gelaufen. Isors Forderung an der richtigen Stelle: Wir brauchen die
Unterscheidung **jetzt** (das Routing ist ihr erster Verbraucher),
also wird sie richtig gebaut statt als Fassade über dem bool —
Architektur-Sauberkeit vor Umbaugröße. Der zentrale Enums-Ordner mit
System-Unterordnern ist Isors Vorschlag, analog zu den Interfaces.
Verworfen: `HasTile` als Fassade über dem bool (Claudes erster
Vorschlag — nach Umbaugröße statt Zuständigkeit sortiert, von Isor
gekippt); alle Enums gesammelt in einer Datei (beim Suchen und in der
Versionsgeschichte unhandlich); das Enum in `PathGrid.cs` deklarieren
(fachlich gleichwertig, gegen die Ordner-Einheitlichkeit).

## 2026-11-07 — Wander-Routing: Planen beim Spawn, Zähler je Gabelungszelle

Was: Das Wander-Modell (Beschluss 2026-10-30) wird so umgesetzt:
**(1)** Der neue `WanderRouter` (ein Skript je Rig, `Building/`) baut
die **komplette Route beim Spawn** auf dem Host; das Monster läuft
stumpf seine fertige Wegpunktliste ab wie bisher — es denkt unterwegs
nicht. Sicher ist das durch die bestehende Kachel-Sperre „verlegt wird
nur, solange keine Monster im Gebiet unterwegs sind" (2026-10-17): Das
Gitter ist während des Laufs eingefroren. **(2)** An jeder Zelle
entsteht die **Kandidatenliste frisch** (Nachbar hat Kachel + nicht
besucht + `CanReachExit` ohne die Besucht-Liste sagt Ja) — einen
gespeicherten Kacheltyp gibt es nicht, der „Typ" liegt in den
Nachbarn. **(3)** Das Abwechseln an Gabelungen trägt ein
**Zähler je Gabelungszelle** — Hausname seit der Refactor-Runde:
das **Gabelungs-Gedächtnis** (`_forkMemory`) —
(`Dictionary<Vector2Int, int>`, Schlüssel
= Zelladresse): Wahl = `zähler % kandidatenzahl`, danach +1; gefragt
wird nur bei mehr als einem Kandidaten, und der Zähler lebt die ganze
Partie — so verteilt sich der Monsterstrom an jeder Gabelung
zuverlässig auf alle Arme, die Dreier-Kreuzung gratis mit. Ein Nein
von `CanReachExit` ist eine normale Antwort (Sackgassen-Arm steht
nicht zur Wahl), kein Fehler. Benannte Naht: Live-Umplanen bei
Kachel-Änderung als Ausbaustufe (Router rechnet Restrouten auf ein
Umbau-Ereignis neu) — mit der Einfrier-Regel in V1 ohne Anwendungsfall.
Warum: Besitz-Trennung — der Router besitzt das Planen, das Monster
das Laufen; `Monster` frisst heute schon eine Wegpunktliste, nur der
Absender wechselt. Der Zähler je Zelle ist die einzige geprüfte
Variante ohne Parity-Falle: Ein globaler Zähler (und ebenso einer je
Kreuzungs-Typ) kommt bei zwei Gabelungen auf der Strecke an der ersten
immer mit demselbem Rest an — alle Monster biegen gleich ab, die
Verteilung friert ein. Ein Richtungs-Enum als gespeicherter Wert
scheitert daran, dass das Angebot einer Zelle je Ankunftsrichtung und
Besucht-Liste anders ausfällt.
Verworfen: Entscheiden beim Schritt statt beim Spawn (Monster würde
Planer und Läufer zugleich, Flutfüllungen in jedem Schritt — als
Live-Reaktion durch die Einfrier-Regel ohnehin unnötig); ein globaler
0/1-Wechsler und ein Zähler je Kacheltyp (Isors Kandidaten — beide
Parity-Falle, dazu beruhte die Typ-Zählung „12 Varianten" auf einer
festen Laufrichtung, die es auf Schlängelwegen nicht gibt);
gespeicherte letzte Richtung je Gabelung (veraltet je Besucher).

## 2026-11-08 — Lauf-Regel: Distanzfeld statt Abwechseln an jeder Gabelung

Was: Die Monster laufen nur noch **kürzeste Wege zum Ausgang**; das
Abwechseln (Zähler je Gabelungszelle, Beschluss 2026-11-07) greift nur
noch bei **Gleichstand** mehrerer gleich kurzer Arme. Umsetzung:
**(1)** `PathConnectivity` bekommt ein **Distanzfeld** (*flow field*) —
eine Flutfüllung vom Ausgang, die jeder Wegzelle ihre Schrittzahl bis
zum Ziel gibt. **(2)** Das Sieb in `WanderRouter.CollectCandidates`
schrumpft auf einen Vergleich: Kandidat ist ein Nachbar genau dann,
wenn seine Distanz um 1 kleiner ist als die der aktuellen Zelle.
Besucht-Liste und `CanReachExit`-Aufruf fliegen aus dem Sieb —
zahl-abwärts kann weder kreisen noch in Sackgassen laufen
(`CanReachExit` bleibt für Bau-Regel und Gizmo bestehen). **(3)** Das
Feld wird **gecacht mit Dirty-Flag**: `PathGrid` zählt bei jedem
Legen/Abreißen einen Änderungszähler hoch; `PathConnectivity` merkt
sich Feld samt Zählerstand und rechnet nur neu, wenn der Zähler
abweicht. Mit der Einfrier-Regel (kein Bauen, solange Monster laufen)
rechnet so faktisch das erste Monster jeder Runde einmal, der Rest
liest gratis — Isors „einmalig zu Rundenbeginn", ohne an den
P-B5-Takt gekoppelt zu sein und ohne Reset-Pflicht. Benannte Nähte:
Live-Umplanen bei Kachel-Änderung (durch die Einfrier-Regel in V1
ohne Anwendungsfall) und Monster, die live am Feld laufen statt mit
gebackener Wegpunktliste (erst bei Einheitenzahlen, die die Liste
teuer machen).
Warum: Der erste Routing-Sichttest (2026-11-08) zeigte: Abwechseln an
**jeder** Gabelung erzeugt Umwege, die vom Ziel wegführen — kein
Spieler kann den Lauf vorhersehen, Wege „ergeben keinen Sinn" (Isors
Befund samt Soll-Skizzen). Spieler-Erwartung im TD ist der kürzeste
Weg; Splitten soll es nur zwischen gleich kurzen Wegen geben. Das
Distanzfeld ist dafür das Genre-Standardmuster und macht den Code
einfacher statt komplexer (ein Vergleich statt drei Prüfungen, ein
Zustand weniger). Besitz-Trennung bleibt: `PathConnectivity` liefert
Fakten (Zahlen), `WanderRouter` trifft die Wahl (Zähler bei
Gleichstand), Spawner und Monster bleiben unberührt.
Verworfen: Abwechseln an jeder Gabelung beibehalten (gespielt
widerlegt, s. o.); Distanzfeld frisch pro Spawn ohne Cache (Claudes
V1-Vorschlag — funktional gleichwertig und simpler, aber „einmal pro
Runde" ist das richtige Modell, und der Zähler-Cache kostet nur drei
Zeilen im PathGrid); Rundenbeginn-Condition im `MonsterSpawner`
(Isors erster Kandidat — hängt am P-B5-Takt, den es noch nicht gibt,
braucht eine Reset-Pflicht, die vergessen werden kann, und zieht
Feld-Pflege in den Spawner, dem sie nicht gehört); A*-Pfadsuche je
Monster (teurer und fehleranfälliger, wenn alle Einheiten zum selben
Ziel wollen).

## 2026-11-08 — Monster-Höhe: Brett besitzt die Kacheldicke, Steckbrief den Körper

Was: Wegpunkte liegen auf der **Lauffläche**: `PathGrid` bekommt
`_tileHeight` (Inspector, 0,1 — die gemessene Kacheldicke) und
`TranslateToSurfacePos` (Zellmitte plus Kacheldicke);
`WanderRouter.BuildRoute` übersetzt damit. Das Monster hebt sich
**selbst**: `HeightOffset` im Monster-Steckbrief (halbe Körperhöhe,
Grunt 1,0), beim Spawn einmal und an jedem Wegpunkt-Ziel angewandt.
`TranslateToWorldPos` bleibt unverändert — Geisterbild, Gizmos und
Platzierung rechnen weiter mit dem Boden.
Warum: Zwei Besitzer, zwei Werte — ein Monster soll die Kacheldicke
nicht kennen (dickere Kacheln hießen sonst alle Steckbriefe
nachziehen), das Brett nicht die Körpergröße. Die Hand-Eichung
(0,85/0,9) entpuppte sich als „halbe Kapselhöhe minus
TileHeight-Irrtum"; nach der Korrektur auf 0,1/1,0 tragen beide
Zahlen wörtliche Bedeutung (Regel fürs nächste Monster: HeightOffset
= halbe Körperhöhe, fertig).
Verworfen: ein kombinierter Offset je Monster-SO inklusive
Kacheldicke (Isors erster Gedanke, von ihm selbst zur
Zwei-Werte-Trennung geschärft); `TranslateToWorldPos` anheben (hätte
Geisterbild und Platzierung mit verschoben).

## 2026-11-08 — Prüfpunkt P-B4: Plan halten, Bau-Komfort als P-B6a vorgezogen

Was: Der im Meilenstein-Plan vorgesehene Prüfpunkt nach P-B4 ist
entschieden: **P-B7 (erster Wächter) wird nicht vorgezogen** — es
bleibt bei P-B5 → P-B6 → P-B7. Neu eingeschoben wird **P-B6a
„Bau-Komfort"** (~2–3 h) zwischen P-B6 und P-B7: Halte-Bauen (bei
gehaltener Maustaste ziehen, Geisterbilder zeigen die Reihe,
Loslassen baut) und der Abriss-Modus als drittes Werkzeug — beide von
der P3-Merkliste vorgezogen.
Warum: Das Vorzieh-Argument (früher Spaß-Test) ist schwach geworden —
das Risiko-Stück des Prototyps war das Routing, und es läuft seit
heute; der Wächter braucht Gold und Preise aus P-B6, um sinnvoll
testbar zu sein. Bau-Komfort rückt vor, weil jede Testrunde bis zur
Abgabe Wege baut und abreißt — das Werkzeug verzinst sich ab dem
ersten Playtest (Isors Testschmerz vom 08.11.: „alles zu löschen ist
echt schwer").
Verworfen: P-B7 vorziehen (s. o.); Bau-Komfort sofort vor P-B5
(hätte den P-B5-Start am Soll-Sonntag gekostet); Bau-Komfort auf P3
lassen (der Testschmerz bliebe bis zur Pufferwoche).

## 2026-11-08 — Rundentakt: feste kurze Bauphase ohne Bereit-Knopf

Was: Der Rundentakt wird eine Zwei-Phasen-Maschine:
`RoundPhase { BuildPhase = 0, CombatPhase }` (Enum-Sicherheit: 0 ist
der Startwert, Reihenfolge fix, Neues hinten). Die **Bauphase ist fest
kurz** — Startwert 10 Sekunden, Inspector-Wert —, einen Bereit-Knopf
gibt es **nicht** mehr (löst diesen Teil des Oberflächen-Beschlusses
vom 2026-10-16 ab; das Karte-leer-Tor von dort bleibt). Timer null →
Wellenstart → Kampfphase; die endet, wenn die Karte leer ist, und das
zählt die **Uhr selbst** über einen Lebend-Zähler (Spawner meldet +1,
Monster −1 bei Tod wie bei Ankunft). Zuschnitt: neues Skript
`GameClock` (Host-Logik, wohnt auf dem GameNetwork-Objekt, Ablage
`Scripts/GameState/` neben dem LivesBoard), synchronisiert je Phase
den **Endzeitpunkt** statt eines tickenden Werts — die Clients rechnen
den Countdown selbst. Dazu schon in P-B5 ein Minimal-HUD
(`GameClockUI`: Phase plus Countdowns), damit der Takt testbar ist.
Enums als je eine Datei in `Scripts/Enums/GameState/` (Ordner-Regel
vom 2026-11-07).
Warum: Die lange Bauphase samt Bereit-Knopf stammt aus der Zeit vor
dem „Bauen jederzeit im leeren Gebiet"-Modell — gebaut wird faktisch
während der Kampfphase des Gegners, die Bauphase ist nur noch die
Atempause zwischen den Wellen. Kurz und fest heißt: kein UI-Baustein,
kein Warten auf Trödler, und jeder hat vor jeder Welle dieselbe
garantierte Mindest-Bauzeit. Den Endzeitpunkt statt des Zählers zu
synchronisieren spart den Dauer-Netzverkehr eines tickenden Werts.
Verworfen: Bereit-Knopf (verkürzt nur eine Phase, die jetzt ohnehin
nur 10 Sekunden lang ist, und kostet UI plus Netz-Logik); 30 Sekunden
Bauphase (Isors erster Probewert — kollabierte in der Runde mit den
„10–15 Sekunden nach Karte leer" zu einem einzigen Timer-Wert);
tickender synchronisierter Countdown (Netzverkehr ohne Gegenwert).

## 2026-11-08 — Sende-Ring: SeatState am Brett, Ziel beim Wellenstart

Was: Das MatchSetup-Brett bekommt je Platz einen Zustand:
`SeatState { Empty = 0, Active, Eliminated }` — **nie da** und
**ausgeschieden** sind absichtlich zwei Werte, weil spätere Anzeigen
sie verschieden behandeln (Zuschauen, Karten-Verdunkelung,
Spieler-Übersicht, Statistik); den ersten `Eliminated`-Schreiber baut
erst die Win/Lose-Etappe (M3). Das Sende-Ziel liefert das Brett über
`GetSendTarget(gameId)`: nächster `Active`-Platz im Uhrzeigersinn
(Game-Id hochzählen, nach 4 kommt 1), nicht-aktive Plätze werden
übersprungen; ist der Absender allein aktiv, ist er selbst das Ziel —
das deckt Solo (Beschluss 2026-10-17) und den Fall „alle anderen
ausgeschieden" mit derselben Regel. **Aufgelöst wird das Ziel beim
Wellenstart**, nicht beim Einzahlen in den Pool: Wer zwischen
Einzahlung und Welle ausscheidet, wird sauber übersprungen.
Warum: Der Ring selbst ist seit dem 2026-10-17 beschlossen
(Uhrzeigersinn, Platz 1 oben links, Game-Id fest am Platz); offen
waren leere Plätze, Ausgeschiedene und der Zeitpunkt. Ein bool
„belegt" hätte die zwei Abwesenheits-Sorten verschmolzen — dieselbe
Falle wie beim Belegt-Bit im PathGrid (2026-11-07), diesmal vorab
vermieden statt nachgebaut. Späte Auflösung macht den Pool dumm und
das Brett zur einzigen Wahrheit über Plätze.
Verworfen: Ziel beim Einzahlen festschreiben (ein Ausscheiden
dazwischen schickte Monster an einen leeren Platz); bool statt Enum
(s. o.); `Eliminated` jetzt schon beschreiben (es gibt noch kein
Ausscheiden — nur der Wert wird reserviert).

## 2026-11-08 — Sende-Pool: Schnappschuss bei Timer null

Was: Je Spieler sammelt ein **Sende-Pool** die gekauften Monster;
eingezahlt werden darf **jederzeit**, auch mitten im Kampf. Beim
Wellenstart (Timer null) zieht der Host einen **Schnappschuss**: Nur
was zu diesem Moment im Pool liegt, läuft in dieser Welle — alles
später Eingezahlte gehört zur nächsten. Gespawnt wird der
Schnappschuss nicht auf einen Schlag, sondern im **Ausschüttungs-Takt**
(Abstand zwischen zwei Spawns, Inspector-Wert). Die Pools wohnen im
`MonsterSpawner` — der besitzt schon Katalog, Wache und Spawnen; der
heutige Sofort-Spawn (V1-Vermerk) wird zum Einzahlen umgebaut. Dass
sich Monster auf der Kachel überlappen können, ist **akzeptiert**
(Genre-Standard; Slow-Effekte und schmale Wege stauchen jede
Kolonne); ein kosmetischer Spur-Versatz von etwa ±0,3 Kachelbreiten
geht als Merkposten auf die P3-Liste.
Warum: Der Schnappschuss schließt das Loch zwischen „Einzahlen
jederzeit" und dem Karte-leer-Tor: Ohne ihn könnte stetes Nachfüllen
die Kampfphase des Gegners endlos verlängern und ihm die Bauphase
dauerhaft stehlen. Isor kam in der Runde unabhängig auf dieselbe
Regel — der Konsens wurde festgestellt, nicht verhandelt. Der
Ausschüttungs-Takt ist fürs Auge und für die Türme: eine Kolonne
statt eines Klumpens.
Verworfen: Pool nur in der Bauphase befüllbar (nähme dem Senden die
Jederzeit-Qualität, die seit dem 2026-10-16 beschlossen ist);
Nachfüllen läuft in die laufende Welle (das Loch, s. o.); alles auf
einen Schlag spawnen (Klumpen statt Kolonne).

## 2026-11-08 — Einkommen: eigene freilaufende Uhr

Was: Das Einkommen bekommt einen **eigenen Timer**, unabhängig vom
Rundentakt: Tick alle 30 Sekunden (Inspector-Wert), laufend ab
Spielstart, egal welche Phase gerade ist. Das löst den Teil „Income
bei Timer null — genau ein Timer" des Beschlusses vom 2026-10-17
bewusst ab. Grundeinkommen null, wachsen tut es nur übers Senden
(unverändert); als Startkapital stehen 100 Gold als Richtwert. In
P-B5 entsteht nur die Uhr samt HUD-Anzeige; die Auszahlung selbst
baut die Ressourcen-Etappe.
Warum: Hängt das Einkommen am Wellenstart, belohnen lange Kampfrunden
den, der sie verursacht — niemand kann das Spiel künstlich in die
Länge ziehen oder strecken, wenn die Einkommens-Uhr einfach
weiterläuft. Isors Spielgefühl-Argument: Ein fester Puls macht mehr
Spaß und bestraft zähe Runden von selbst. Der alte „ein
Timer"-Beschluss stammt aus einer Zeit, in der Rundentakt und
Wirtschaft noch ein Gedanke waren; jetzt sind es zwei Systeme mit
zwei Besitzern.
Verworfen: Income beim Wellenstart (der alte Beschluss — koppelt die
Wirtschaft an die Rundenlänge und damit an das Verhalten der Gegner);
Income nur in der Kampfphase (künstlich, niemand versteht die Pause).

## 2026-11-08 — Brett-Zugang: Singleton-Zeiger statt statischer Klasse

Was: `MatchSetup` bekommt einen **Singleton-Zeiger**
(`MatchSetup.Instance`): gesetzt in `OnNetworkSpawn`, geleert in
`OnNetworkDespawn`, am Zugriff das Try-Muster. **Neuer Code** holt
sich das Brett über `Instance`; die bestehende
SerializeField-Verdrahtung bleibt stehen und wird nicht umgezogen.
Die Daten selbst bleiben, wo sie sind — am NetworkBehaviour-Brett mit
seinen NetworkLists.
Warum: Isors Anlass ist echt — jede neue Klasse per Inspector an
dasselbe Brett zu verdrahten ist Fleißarbeit ohne Aussage. Seine
vorgeschlagene statische Datenklasse scheitert aber am Netz: Statische
Felder synchronisiert NGO nicht, es entstünde eine zweite Wahrheit
neben den NetworkLists. Der Singleton-Zeiger (Hausbegriff:
Brett-Zeiger) nimmt den Verdrahtungsschmerz und lässt die eine
Wahrheit am Brett. Alt-Code bleibt unangetastet, weil ein Umzug ohne
Funktionsgewinn nur Risiko wäre.
Verworfen: statische Datenklasse als Game-Id-Sammelpunkt (Isors
erster Vorschlag, s. o.); SerializeField-Verdrahtung für alles Neue
weiterziehen (der Schmerz, der die Frage auslöste); Umzug des
Alt-Codes auf Instance (Risiko ohne Gewinn).

## 2026-11-08 — Ressourcen: vorerst nur Gold, Modell in eigene Runde

Was: Der Prototyp fährt bis auf Weiteres **einspurig mit Gold** —
Senden kostet Gold, Einkommen zahlt Gold, Startkapital 100 als
Richtwert. Das Drei-Ressourcen-Modell des GDD (Gold · Diamanten ·
Kacheln, je eine Quelle) steht damit **in Frage, aber nicht
verworfen**: Ob die zweite Währung kommt und was sie trägt,
entscheidet eine **eigene Design-Runde vor P-B6** (ROADMAP-Punkt).
Warum: Isor gefällt das aktuelle Modell nicht mehr, und P-B5 braucht
die Antwort nicht — Takt, Ring und Pool funktionieren mit jeder
Währung. Die Frage jetzt zu erzwingen hieße, unter Zeitdruck ein
Wirtschaftsmodell festzunageln, das die Abgabe-Playtests dann
widerlegen. Fürs GDD gilt: Das Kapitel „Wirtschaft und Senden" wird
beim G2-Nachzug auf den Stand der Ressourcen-Runde gebracht.
Verworfen: Diamanten in P-B6 einfach mitbauen (bisheriger Zuschnitt —
baute ein Modell, an das der Designer selbst nicht mehr glaubt).

## 2026-11-10 — Ressourcen-Modell: Gold kämpft, Diamanten bauen aus

Was: Zwei Währungen mit klaren Rollen (Design-Runde P-B5v). **Gold**
ist die Kampf-Währung: Monster senden, Türme bauen und aufrüsten; das
Einkommen zahlt Gold (eigene Uhr, Beschluss 2026-11-08). **Diamanten**
sind die Ausbau-Währung: Kacheln, Arbeiter, Upgrades. Die
Einkommens-Mechanik bleibt — fester Einkommens-Wert je Monstertyp,
addiert sich beim Senden dauerhaft —, nur jetzt in Gold. Kills zahlen
dem Verteidiger weiterhin Gold (Kopfgeld; Wert in der P-B7-Runde).
Richtwerte: Normal 25 Gold / +5 Einkommen, Preisleiter 50 / 75 / 100 /
150 / 200; höhere Typen bekommen **besseres** Einkommen je Gold. Die
Eskalation ist damit gewollt: Partien enden durch Durchbruch, nicht
durch Abflachen. Alle Zahlen sind erste Richtwerte, der Spieltest
stellt ein.
Warum: Eine Kauf-Währung für Angriff und Verteidigung heißt: Jede
Münze stellt dieselbe Frage „angreifen oder verteidigen" — leichter zu
balancen als drei getrennte Quellen (Isors Kern-Argument aus der
Reflexionsrunde vom 2026-11-08). Diamanten als Spezialwährung, weil an
Gold „schon zu viel dran hängt"; die Systeme bleiben getrennt und
koppeln bewusst nur über die Kacheln (der Weg-Bau hängt an Diamanten).
Das Durchbruch-Ziel entschärft nebenbei den Turtle-Befund vom
2026-10-20: Gegen ein Einkommen ohne Decke hält reines Verteidigen
nicht ewig durch.
Verworfen: das Drei-Quellen-Modell des GDD (Gold aus Kills, Diamanten
als Sende- und Einkommens-Währung — Isor glaubt nicht mehr an den
Schnitt); Währungen tauschbar machen (angedachte Alternative der
Reflexionsrunde — höbe die Trennung wieder auf); dauerhaft nur Gold
(der P-B5-Zwischenstand — verlöre die Ausbau-Ebene).

## 2026-11-10 — Sende-Pool je Monstertyp: 10 Plätze, Nachschub als Bremse

Was: Jeder Monstertyp hat im Sendegebäude einen eigenen Vorrat von
maximal 10 Stück; verbrauchte Plätze füllen sich mit etwa einem Stück
alle 5 Sekunden wieder auf (Richtwerte, Inspector-Werte).
Warum: Isors Doppel-Zweck — begrenzt Spam desselben Typs und deckelt
die Spawn-Rate (Performance). Die Tick-Rechnung der Runde zeigte den
dritten Effekt: Der Nachschub ist die Schneeball-Bremse der Frühphase.
Solange nur Normals gesendet werden, kippt das Einkommens-Wachstum bei
6 Sends je 30-Sekunden-Tick (150 Gold Einkommen) von Zinseszins auf
linear; im Voll-Eco-Beispiel (100 Startgold) Minute 10 bei 400 statt
685 Gold je Tick. Die Eskalation läuft danach gewollt über die
Preisleiter weiter — teurere Typen mit besserem Einkommen heben den
Deckel (siehe „Ressourcen-Modell"). Theoretisches Sende-Maximum mit
sechs Typen: ~72 Monster je Minute und Spieler — der
Performance-Merkposten für die Messrunden.
Verworfen: ein gemeinsamer Pool über alle Typen (Claudes Kandidat —
härtere Bremse und die Wahl „viele billige oder wenige teure", aber
Isor will die Begrenzung je Typ und das Gefühl „je Gebäude" aus
Wintermaul).

## 2026-11-10 — Mine als Wirtschafts-Panel, Arbeiter in Diamanten mit Maximum

Was: Arbeiter werden mit **Diamanten** gekauft und haben eine obere
Maximalgrenze; Start mit einem Arbeiter, der in der Mine Diamanten
abbaut (was genau und wie schnell: Spieltest). Das Minen-Panel ist der
Ort der Wirtschaft — Semester-Minimum: Arbeiter kaufen, Arbeiter
upgraden, Kacheln kaufen. Das Sendegebäude bleibt pur Senden.
Monster-Upgrades im Minen-Panel sind eine notierte Idee ohne Termin.
Warum: Arbeiter in Diamanten hält die Gold-Frage rein — Gold stellt
jede Runde nur „angreifen oder verteidigen". Die Diamanten-Schleife
(Arbeiter → mehr Diamanten → mehr Arbeiter) ist derselbe Zinseszins
wie beim Gold und bekommt mit dem Arbeiter-Maximum ihre Bremse. Die
Upgrades wandern in die Mine, damit das Sende-Panel nicht überläuft
(Isors UI-Argument).
Verworfen: Arbeiter für Gold (verwässerte die
Angriff-oder-Verteidigung-Frage; die Gold-Diamant-Kopplung vom
2026-10-20, die dafür sprach, braucht es durchs Durchbruch-Ziel nicht
mehr); Upgrades im Sendegebäude (Panel-Überflutung).

## 2026-11-10 — P-B8-Zweiteilung: Tropf in P-B6, Mine behält Streichrecht

Was: P-B6 baut alle drei Werte (Gold, Diamanten, Kacheln), die
Einkommens-Auszahlung auf der eigenen Uhr, die Preise — und als
vorläufige Diamanten-Quelle einen **Tropf**: ein fester Betrag alle
paar Sekunden (Richtwert 1 Diamant je 10 Sekunden), kalibriert auf
das, was die Mine mit einem Arbeiter liefern würde. P-B8 ersetzt den
Tropf durch das echte Minen-Gebäude (Arbeiter samt Maximum und
Upgrade, Kachel-Kauf-Panel) und behält sein Streichrecht. Die
Notlösung heißt damit nicht mehr „Kachel-Kauf-Knopf gegen Gold",
sondern: Tropf bleibt, Kacheln kauft ein schlichter Knopf gegen
Diamanten. Startwerte-Richtwerte der Runde: 100 Gold, 0 Diamanten,
5 Kacheln Vorrat (plus Standardweg), Kachel-Preis 5 Diamanten,
Einkommens-Grundwert 0.
Warum: Sicherheit — der Ressourcen-Kern hängt nicht mehr am letzten
Baustein vor dem Feature-Stopp (P-B8 liegt am 18.–20.11. direkt an
der Linie, hinter 8–10 Stunden P-B7). Der Tropf ist beim
Programmieren fast geschenkt („gibt Sicherheit und ist nicht schwer",
Isor); die Kalibrierung auf „Mine mit einem Arbeiter" macht den
späteren Tausch balance-neutral, alle Spieltest-Erkenntnisse aus der
Tropf-Zeit bleiben gültig. Fällt P-B8, verliert das Spiel nur die
Inszenierung, nicht die Wirtschaft.
Verworfen: P-B8 fest einplanen ohne Streichrecht (Terminrisiko,
s. o.); die alte Notlösung behalten (stammt aus der
Nur-Gold-Zwischenzeit und passt nicht mehr zum Modell); P-B8
ersatzlos streichen (ohne Diamanten-Quelle bricht der Weg-Bau).

## 2026-11-14 — Kachel-Kasse: Abbuchung beim Setzen, Erstattung beim Abriss

Was: Der Kachel-Vorrat aus P-B6 ist an den Weg-Bau angeschlossen.
Bezahlt wird beim **tatsächlichen Setzen** — die Host-Prüfung in
`PathGridNet.RequestPlaceTileRpc` bucht eine Kachel ab, und ein
leerer Vorrat heißt schlicht: Es wird nichts gesetzt. Abriss
erstattet 1:1 in den Vorrat. Dazu eine **Client-Vorprüfung**: Der
Bau-Geist rechnet Vorrat minus laufende Bestellungen
(`BuildOrderQueue.PendingOrders`), färbt sich bei erschöpftem Budget
ungültig und lässt die Bestellung gar nicht erst raus — der Host
bleibt als zweites Schloss trotzdem bestehen.
Warum: Eine Abbuchung schon beim Bestellen müsste bei platzenden
Aufträgen (Wegabbruch, manueller Move löscht die Queue)
rückerstatten; beim Setzen ist die Buchung atomar mit dem Bau. Die
Vorprüfung kam aus Isors Testbefund: Ohne sie verspricht der Geist
Baubares, die Figur läuft hin und baut nichts.
Verworfen: Abbuchung beim Bestellen (Rückerstattungs-Pflege für
jeden Abbruchfall); nur die Host-Prüfung ohne Client-Check (ehrlich,
aber die Figur läuft vergebens — der Geist soll die Wahrheit sagen).

## 2026-11-14 — Rollback V1: als P-B6b vorgezogen, ohne Türme, Tönung gemischt

Was: Gültigkeits-Färbung und Rollback aus „Monster-Lauf"
(2026-10-30, Punkte 3 und 4) sind als eigener Baustein **P-B6b**
direkt nach P-B6a gebaut — in einem V1-Zuschnitt: **ohne
Turm-Erstattung** (es gibt noch keine Türme), mit benannter
**Erste-Welle-Lücke** (vor dem ersten Wellenstart existiert kein
Rückfallpunkt; dort trägt die Gerade-Linie-Regel), und die
Warnfärbung ist eine **Mischung** in die Kachelfarbe (Regler
`Invalid Strength`, Standard 15 %) statt Vollrot. Die
Gerade-Linie-Regel wurde dabei erstmals implementiert: Der
WanderRouter bricht bei leerer Kandidatenliste ab und hängt den
Austritt als letzten Wegpunkt an.
Warum: P-B6a hat den kaputten Weg vom Ausnahme- zum Alltagsfall
gemacht (Isors Einwand nach dem Abriss-Werkzeug); vor P-B7 ist der
Rollback am billigsten, weil der komplizierteste Teil — Türme im Weg
erstatten — komplett entfällt. Der erste Test bewies die
Dringlichkeit: schlafender Crash im WanderRouter, sobald eine Route
auf einen zerrissenen Weg traf. Vollrot fraß den Abriss-Geist
(Isors UX-Befund), die Mischung hält ihn lesbar.
Verworfen: Rollback erst nach P-B7 (dann inklusive Turm-Erstattung,
teurer); Vollrot-Färbung (Geist unsichtbar); Rollback auch vor der
ersten Welle (bräuchte einen Initial-Schnappschuss zu einem sauber
definierten Zeitpunkt, den es beim Szenenstart nicht gibt — benannte
Lücke statt Sonderlogik, die Gerade-Linie-Regel fängt den Fall).

## 2026-11-15 — Wächter-Modell: Grundfigur, Spezialisierung am stehenden Turm

Was: Isors Hybrid aus der P-B7-Design-Runde. Gekauft wird eine
**Grundfigur** — ein schwacher Allrounder mit Bogen, der selbst
kämpft —, platziert über die Figur (Hinlauf, Erschaffen-Regel vom
2026-10-23). Am **stehenden** Turm wählt das Objekt-Panel die
**Richtung** (Fernbedienung, ohne Hinlauf); die vier Richtungen
tragen exakt die vier Funktionen aus „2026-10-16 — Turm-Set der
ersten Version" (schnelles Einzelziel · Fläche · Verlangsamen ·
hoher Einzelschaden auf Reichweite), darüber die bekannten drei
linearen Stufen. Geändert wird am 16.10.-Beschluss nur der
**Kaufweg** (eine Grundfigur statt vier Produkte); Funktions- und
Balance-Matrix gegen die Monstertypen bleiben unberührt. Eine
zweite Spezialisierungs-Ebene unter der Richtung (Elemente,
Axt-Krieger, Assassine) ist benannte Erweiterung nach dem Semester.
P-B7 baut nur die Grundfigur; Richtungswahl und Stufen kommen mit
Alpha/Beta (M4 nennt bereits alle vier Rollen).
Warum: Kein toter Sockel — jeder Kauf wirkt sofort. Späte
Festlegung ist ein Informationsvorteil: erst sehen, was der Gegner
sendet, dann die Rolle wählen — Gegenspiel im Sende-Duell. Eine
Figur, die sich entwickelt, erzählt den Wächter-Figuren-Beschluss
(2026-10-17) besser als vier Katalog-Türme. Das Zustands-Budget
bleibt: Grundfigur + 4 × 3 Stufen = 13 statt 12 Zustände.
Verworfen: Direktwahl aller vier beim Platzieren (Form A der Runde
— verschenkt die späte Festlegung); toter Sockel ohne eigenen Kampf
(Form B); die zweite Verzweigungs-Ebene schon jetzt (36+ Zustände —
der Asset- und Balancing-Grund vom 2026-10-16 trägt unverändert).

## 2026-11-15 — Wächter-Namen im Adventure-Register, Krieger als Nahkreis-Fläche

Was: Arbeitsnamen für Grundfigur und Richtungen — **Dorfschütze**
(Grundfigur), **Ranger** (Einzelziel, Bogen-Steigerung der
Grundfigur), **Krieger** (Fläche als Rundumschlag im Nahkreis,
kurze Reichweite), **Magier** (Verlangsamen, Frostzauber),
**Armbrustschütze** (hoher Einzelschaden, große Reichweite). Die
**Funktionen sind fest, die Namen weich** bis zur
Beta-Asset-Runde, wenn die echten Figuren (M4, Bug-Knight-Pack)
auf dem Tisch liegen. Der Krieger ändert die Flächen-Funktion von
„Geschoss auf Distanz" zu „Rundumschlag am Turm" — die kurze
Reichweite ist der eingebaute Preis und macht ihn
platzierungs-sensibler (Spieltest-Regler).
Warum: Das Thema verlangt das Adventure-Register — Bombardier und
Scharfschütze sind Isor zu neumodisch. Der Krieger bleibt, weil
Isor ihn will und der Nahkreis ihn glaubwürdig macht (ein Krieger
schießt nicht); Ranger als reine Bogen-Steigerung ist bewusst
gewählt: ihr Reiz ist „billig und zuverlässig", das neue Verhalten
liefern die anderen Richtungen.
Verworfen: Bombardier und Scharfschütze als Namen (zu neumodisch);
der Krieger als Distanz-Figur (unglaubwürdig); Alchemist als
Flächen-Richtung auf Distanz (zweite Wahl, falls der Nahkreis im
Spieltest nicht trägt).

## 2026-11-15 — Turmpreise als Leiter, Kopfgeld als 20-Prozent-Regel

Was: Richtwerte der P-B7-Runde, alles in Gold, der Spieltest
stellt ein. **Preisleiter:** Grundfigur 50 · Richtungswahl 75 ·
Stufe 2 100 · Stufe 3 150 — ein voller Spezialist kostet 375.
**Kopfgeld:** eine Regel statt vier Einzelwerte — rund 20 % des
Sende-Preises (Normal 5 · Schnell 10 · Tank 20 · Boss 40). P-B7
verdrahtet davon nur Grundfigur 50 und Kopfgeld Normal 5; der Rest
sind GDD-Richtwerte für Alpha/Beta.
Warum: Die Leiter benutzt dieselben Zahlenschritte wie die
Sende-Leiter (50–200) — vertraut, und Angriff wie Verteidigung
bleiben vergleichbar teuer. Jeder Schritt ist teurer als der
davor, also ist Breite gegen Tiefe eine echte Wahl (zwei frische
Spezialisten 250 gegen einen vollen 375). Kopfgeld bewusst klein:
Der Sender bekommt sein Einkommen dauerhaft, der Verteidiger das
Kopfgeld einmal — ein höheres Kopfgeld finanzierte das Verteidigen
selbst und belohnte das Turteln, gegen das Durchbruch-Ziel der
Ressourcen-Runde. Eröffnungs-Probe bei 100 Startgold: Voll-Eco
(4 Normals, +20 je Tick), Voll-Defense (2 Dorfschützen) und Mix
sind alle spielbar, keine offensichtlich richtig.
Verworfen: Kopfgeld je Typ frei gesetzt (vier Stellschrauben statt
einer); Kopfgeld in Einkommenshöhe oder darüber (Verteidigen
finanzierte sich selbst).

## 2026-11-15 — Turm in der Bau-Tabelle; Türme nur bei gültigem Weg, Rollback bleibt Kachel-System

Was: Der Wächter snappt aufs Raster und schreibt seine Zelle als
`CellContent.Tower` in die Bau-Tabelle — der erste Schreiber des
seit dem 2026-11-07 vorgemerkten Werts. Netz-Brief wie beim
Kachel-Bau (Rig plus Zellindex, Host prüft); die drei Verbote
(keine Kachel unter den Turm, kein Turm auf Kachel, kein Turm auf
Turm) kommen über das vorhandene `IsOccupied` gratis, das Routing
fragt `HasTile` und bleibt unberührt. Dazu Isors Bau-Regel:
**Türme werden nur platziert, solange der eigene Weg gültig ist**
(den Bool liefert die P-B6b-Färbung je Gebiet). Folge: Beim
Schnappschuss liegt auf jeder Weg-Zelle eine Kachel, Türme
entstehen nur bei gültigem Weg auf freien Zellen — eine Turm-Zelle
kann nie Schnappschuss-Zelle sein, der Konfliktfall ist
konstruktionsbedingt unmöglich. Die in P-B6b angekündigte
**Turm-Erstattung im Rollback entfällt ersatzlos**; der Rollback
bleibt ein reines Kachel-System. Spieltest-Merkposten (→ ROADMAP
P2): Fühlt sich der Turm-Stopp während des Weg-Umbaus zäh an?
Warum: Ein Besitzer der Belegt-Frage (die Tabelle), kein zweites
Prüfsystem per Collider. Isors Regel verhindert den Konflikt,
statt ihn aufzulösen — eine Bool-Prüfung statt Erstattungslogik
oder Zellen-Sperrliste, und als Botschaft sofort verständlich:
erst Weg fertig, dann Verteidigung.
Verworfen: Turm-Erstattung im Rollback (Option A der Runde —
Erstattungslogik plus mieses Gefühl am Wellenstart); Turm-Sperre
nur auf Schnappschuss-Zellen (Option B — permissiver, aber
Zellen-Liste statt ein Bool); freie Platzierung ohne Raster
(zweiter Besitzer der Belegt-Frage).

## 2026-11-15 — Fertig bauen vor Refactoring; Hilfe-Level bis zum Prototyp-Stand erhöht

Was: Der Prototyp wird erst fertig gebaut (P-B7, dann P-B8 mit
Streichrecht), das große Refactoring kommt danach als eigene Runde —
Klasse für Klasse gemeinsam durchgehen und entscheiden, was umgebaut
wird. Bis dahin nimmt Isor bewusst mehr Hilfe von Claude an, als die
Arbeitsteilung vom 2026-11-07 (Herleitung Claude, Isor tippt)
vorsieht; die Refactor-Runde ist die ausgemachte Rückerober-Runde,
in der das Verständnis Klasse für Klasse zurückgeholt wird. Ab
sofort führt die ROADMAP eine **Refactor-Merkliste**: Was beim Bauen
stört (Namen, Methoden-Dichte, Doppelungen), wird notiert statt
sofort umgebaut. Als Überblicks-Stütze kommt ein **Lageplan** dazu —
ein Diagramm aus dem echten Code: wer besitzt was, wer ruft wen, und
auf welcher Maschine läuft was.
Warum: Feature-Stopp 18.–20.11. — ein Refactoring jetzt fräße genau
das P-B7-Fenster, und Umbau an funktionierendem Netz-Code ohne neues
Feature ist das höchste Still-kaputt-Risiko. Isors eigenes Argument
trägt: Erst mit allen Bauteilen sieht man die echten Nähte. Der
Befund der Standort-Frage dazu: Der Überblicks-Verlust liegt primär
am Multiplayer-Denkmodell (wo läuft welcher Code) und daran, dass
der Code vom 14.11. nicht durch Isors Finger ging — nicht an der
Architektur; dafür ist Refactoring das falsche und zu teure
Werkzeug. Echte Namensschulden existieren (rigId/gameId/„rig" für
dieselbe Nummer, die Path*-Namensfamilie) und gehen auf die
Merkliste.
Verworfen: Refactoring jetzt, P-B7 danach (der Feature-Stopp
wackelt, und Teile würden nach P-B7/P-B8 erneut angefasst); nur die
Namen sofort umbenennen (Mittelweg — zahlt auch in die knappe Zeit,
und die Namen stören beim Bauen nicht genug, um das Fenster zu
riskieren).

## 2026-11-15 — P-B7-Skript-Zuschnitt: eigener Turm-Briefkasten, Dorfschütze ohne Basisklasse

Was: Das Brief-Paar fürs Turm-Setzen bekommt ein **eigenes
Netz-Skript** (Arbeitsname TowerNet) auf dem GameNetwork-Objekt,
neben PathGridNet nach dessen Vorbild — nicht als drittes Paar
hinein. Der Dorfschütze selbst wird **ein konkretes Skript ohne
Basisklasse**; seine Werte (Preis 50, Reichweite, Schaden,
Feuerrate) liegen in einem Steckbrief-Asset nach dem
MonsterDefinition-Hausmuster, nicht hart im Code. Die Form-Frage
der späteren Wächter-Familie (Basisklasse gegen austauschbare
Verhaltens-Objekte, Strategy Pattern) ist bewusst offen und als
Design-Frage der Wächter-Runde vor M4 vorgemerkt (ROADMAP → M4).
Warum: Besitzfrage (Isor): Der Turm ist ein eigenes System, das
nur auf dieselbe Bau-Tabelle zugreift — PathGridNets Zuständigkeit
ist die Netz-Schicht des Wegbaus, und die Path*-Namensschuld auf
der Refactor-Merkliste soll nicht weiter wachsen. Gegen die
Basisklasse jetzt spricht Isors eigener Beschluss „Spezialisierung
am stehenden Turm": Eine Instanz kann ihre Klasse nicht wechseln,
der Richtungs-Kauf bräuchte mit Vererbung Despawn plus Spawn statt
einer Wertänderung — eine Basisklasse heute wäre eine Wette auf
genau die Form, die das Design anzweifelt. Das Steckbrief-Asset
ist die benannte Naht: Die Werte liegen schon richtig, egal welche
Form die Wächter-Runde wählt.
Verworfen: Anbau an PathGridNet (kleinster Eingriff, Verdrahtung
liegt da — aber die Datei wüchse um ein Drittel und ihr Name löge
danach); Basisklasse sofort anlegen (Isors erster Impuls — eine
Hülle mit einem einzigen Kind, Nutzen erst ab dem zweiten Typ und
Formfrage ungeklärt).

## 2026-11-15 — Turm-Abriss: 70-Prozent-Erstattung, in P-B7 als Panel-Knopf

Was: Türme sind abreißbar; erstattet werden **70 % der
investierten Summe** (Richtwert, Spieltest stellt ein) — dieselbe
Regel später auch fürs Downgrade. In P-B7 heißt das: Remove-Paar
in TowerNet als Spiegel des Place-Paars, ausgelöst **nur über
einen Abreißen-Knopf im Wächter-Panel** (Vorbild
TileInfoPanelUI); bei Grundfigur 50 also 35 Gold zurück. Der Turm
entsteht und verschwindet im **Kachel-Muster** (Announce läuft
überall, jede Maschine stellt/entfernt ihre Kopie lokal — kein
NetworkObject, weil am stehenden Turm nichts laufend repliziert
wird; falls die Alpha replizierten Zustand braucht, wird das
Muster dort neu geprüft).
Warum: Anti-Turtle-Logik wie beim Kopfgeld — volle Erstattung
machte Verteidigung gratis umbaubar, keine machte jeden Fehlklick
zur Dauerstrafe; 30 % Verlust hält Festlegung spürbar. Eine
Prozent-Regel statt Einzelwerten skaliert von selbst auf die
Preisleiter (voller Spezialist 375 → 262). In P-B7 statt Alpha,
weil das Remove-Paar mit dem Place-Paar als Vorlage klein ist,
das beschlossene Panel damit seinen Inhalt bekommt und die
Playtests ab dem 20.11. sonst jeden verklickten Turm für immer
auf seiner Zelle festnagelten.
Verworfen: Abriss übers Abriss-Werkzeug des BuildModeController
(Isors Erst-Idee — fasste ein drittes System an, das P-B7 sonst
nicht berührt; das Werkzeug bleibt reine Kachel-Sache); Abriss
komplett in die Alpha schieben (Playtest-Argument); volle oder
keine Erstattung (siehe Warum).
Nachtrag (gleicher Tag, nach dem ersten Platzier-Test): Das
„Werkzeug bleibt reine Kachel-Sache" gilt nur für P-B7. Isors
Entscheid: Später soll das Abriss-Werkzeug **zusätzlich** Türme
einreißen (bei vielen Türmen ist das Panel pro Turm zu
umständlich); der Panel-Knopf bleibt daneben bestehen. Gehört in
die Alpha-Runde, nicht in P-B7 — der TowerNet-Brief dafür
existiert schon, es fehlt nur der Werkzeug-Anschluss.

## 2026-11-15 — Schützen-Entwurf: Host-Logik, Frag-im-Takt, First-Ziel, Kopfgeld im Steckbrief

Was: Die Schuss-Logik des Dorfschützen läuft **nur beim Host** —
dort läuft die echte Monster-Simulation, Schaden ist Buchhaltung
wie Gold; die Gäste sehen die Folgen über die Replikation
(sterbendes Monster despawnt überall). Ziele findet der Turm
**ohne Buchführung**: Im Schusstakt fragt er die Physik frisch
(`Physics.OverlapSphere`, Monster auf eigener Layer) statt eine
Trigger-Liste zu pflegen. Zielwahl **First-Regel**: fokussiert
wird das Monster, das auf seiner Route am weitesten ist (messbar
über den Wegpunkt-Index), und gehalten bis es stirbt oder die
Reichweite verlässt — erst dann wird neu gewählt. Kopfgeld ist
ein **festes Steckbrief-Feld** im MonsterDefinition (Normal: 5),
gebucht beim Tod an den Verteidiger.
Warum: Host-only, weil jede andere Maschine nur Positions-Kopien
sieht — doppelte Schadensrechnung wäre doppelte Buchung.
Frag-im-Takt statt Trigger-Liste, weil eine gepflegte Liste
veraltet (Monster stirbt am Nachbarturm, Leiche bleibt in der
Liste); die frische Abfrage kann nicht veralten und kostet bei
Takt-Feuern nichts. First + dranbleiben, weil der Turm sonst
seinen Schaden auf viele Angeschlagene verteilt und keinen tötet
(Isors Regel). Steckbrief-Wert statt 20-Prozent-Formel, weil der
Spieltest jeden Typ einzeln verstellen können soll, ohne dass
eine versteckte Formel mitzieht.
Verworfen: Trigger-Sphäre mit Enter/Exit-Liste (Rigidbody-Pflicht
plus Leichen-Problem); Kopfgeld als 20 % von GoldCost (heute
zufällig wahr, aber Formel-Kopplung); Flächenschaden und
wechselnde Suchregeln (hinterm Zaun — Strategy-Frage der
Wächter-Runde vor M4, Isors Naht-Skizze steht dort in der
ROADMAP).

## 2026-11-18 — Große Design-Runde: Zielbild steht, Refactor startet sofort

Was: Die am 17.11. verabredete große Design-Runde ist gelaufen —
13 Topics (Menü bis Endscreen), alle Ergebnisse als datierte
Entwurf-Einträge vom 2026-11-18 im GDD. Daraus der Ablauf-Entscheid
in drei Wellen: **(1) Prototyp-Refactor ab sofort** — Klasse für
Klasse gemeinsam durchgehen (die ausgemachte Rückerober-Runde),
den Bestand aufs Zielbild bringen, dabei die 16 Monster als
Kapsel-Platzhalter mit Grob-Balancing einziehen; der Build daraus
ist die Abgabe vom 27.11. **(2) Ab Alpha System-für-System-Ausbau**
auf Endversion-Stand (dort fallen auch Minimap, Escape-Menü,
Name-Tags und die Polish-Technik-Fragen an) — Alpha fließt in
Beta, Beta in Goldmaster. **(3) Gesamtpolish am Ende;** die
Menü-Optik ist der allerletzte Punkt, Perfektion erst nächstes
Semester. Zeitfenster der Welle 1: bis etwa Mo/Di 24./25.11., dann
übernimmt die Abgabe-Fabrik (Playtests übers Netz, Erkenntnis-PDF,
G2-Nachzug, Pitch-Slides — die Slides sind Teil der Abgabe am
27.11., nicht erst der Präsentation am 03.12.).
Warum: Der Refactor braucht das Zielbild (Beschluss „Fertig bauen
vor Refactoring", 2026-11-15) — das liegt jetzt vor; der
Klassen-Durchgang ist zugleich Isors Lern- und
Rückeroberungs-Strecke, und ein sauberes Grundgerüst vor Alpha
verhindert, dass der System-Ausbau auf kippendem Bestand baut.
Verworfen: Refactor erst im Alpha-Pass M3 (ursprünglicher Plan —
verschenkte die verbleibende Woche und baute die Abgabe auf dem
alten Stand); Abgabe-Fabrik vor dem Refactor (die Fabrik wird
schneller, wenn G2 aus dem frischen Zielbild schöpft).

## 2026-11-18 — P-B8 gestrichen: der Tropf trägt den Prototyp

Was: Das Streichrecht von P-B8 (Mine + Arbeiter) ist gezogen — der
Baustein entfällt für M1, der Tropf bleibt die Diamanten-Quelle
der Abgabe. Die echte Mine kommt im Alpha-System-Durchgang, dann
gleich im Pendel-Modell (eigener Eintrag unten).
Warum: Die Design-Runde hat den P-B8-Platz planmäßig verbraucht
(Isors Entscheid vom 17.11.), der Refactor ist wichtiger als ein
weiteres Feature vor dem Feature-Stopp — und das neue Pendel-Modell
macht die Mine ohnehin größer als den alten P-B8-Zuschnitt.
Verworfen: die Mine klein bis zum 20.11. bauen (hätte den
Refactor-Start gekostet und wäre in der Alpha wieder umgebaut
worden).

## 2026-11-18 — Wächter-Architektur: Basisklasse „Sucher" plus Austeil-Verhalten

Was: Die vertagte Wächter-Frage (ROADMAP → M4) ist entschieden —
Zielbild für den Refactor: eine gemeinsame **Basisklasse** trägt,
was bei allen Türmen gleich ist (Ziel finden per Frag-im-Takt,
Reichweite, Schusstakt, Stufen-Verwaltung, Panel-Anbindung), das
**Austeilen** steckt in einem austauschbaren Verhaltens-Objekt
(Strategy Pattern): Einzelschaden · Fläche · Mehrfachschuss ·
Verlangsamung. Die Skill-Profile: Krieger = AOE im Nahkreis,
Magier = Slow, Archer/Ranger = Multischuss, vierte Richtung =
hoher Einzelschaden (Name offen, Funktion fest). Werte je Stufe
aus den Steckbrief-Assets.
Warum: Isors Naht-Skizze vom 2026-11-15 (Sucher/Austeiler) hat
sich bestätigt — mit allen vier Typen samt Skills ist die Naht
sichtbar, das Warten auf den „zweiten gebauten Typ" bringt keine
neue Information mehr. Ein neuer Turm-Typ (auch die
Spezialklassen des nächsten Semesters) ist dann ein Asset plus
ggf. ein Verhalten, kein neuer Turm-Code.
Verworfen: je Turm eine eigene Klasse per Vererbung (kopiert die
Such-Logik vierfach); die Entscheidung weiter vertagen (die
Information liegt vollständig vor).

## 2026-11-18 — 16 Monster-Typen noch dieses Semester, vier davon Bosse

Was: Das Spiel bekommt **16 Monster-Typen schon im Semester** —
im Prototyp-Refactor zunächst als Kapsel-Platzhalter mit grobem
Balancing (Werte müssen noch nicht stimmen). Normale Typen
unterscheiden sich über Steckbrief-Attribute (Leben, Tempo …);
**vier der 16 sind Bosse** mit zusätzlich je einem Spezial-Skill
(Aura auf Nachbarn, Extrem-Werte — Auswahl offen), deutlich
teurer, mehr Einkommens-Wert, mehr Kopfgeld. Der Spezial-Skill
ist wie beim Turm ein optionales austauschbares Verhalten am
Steckbrief. Income-/Preisleiter als Formel-Kurve statt
Handtabelle, kalibriert in den Messrunden. Überschreibt den
M4-Inhalt „vier Gegnertypen"; M4 integriert stattdessen die
Assets für die 16.
Warum: Isors Vorsatz — eine TD lebt von Monster-Vielfalt, und die
Datenform trägt es (ein Typ = ein Steckbrief-Asset). Claudes
Empfehlung, im Semester bei vier zu bleiben, ist damit
überstimmt; die Kosten liegen im Balancing und im Sende-Panel
(16 Plätze), nicht im Code.
Verworfen: 16 erst im Endausbau nach dem Semester (Claudes
Vorschlag); Bosse als eigene Klassen statt Steckbrief + Verhalten.

## 2026-11-18 — Turm-Stufen: Anzahl offen, Formel-Skalierung als Kandidat

Was: Die „drei linearen Stufen" aus der P-B7-Runde sind
aufgehoben — die Stufenzahl je Turm ist offen, Kandidat ist
unbegrenztes Leveln mit einer Skalierungs-Formel (Basiswert ×
Wachstumsfaktor je Level, für Werte wie Upgrade-Preis), getragen
von den Steckbrief-Assets. Ab einer Stufe verbessert sich auch
der Skill selbst (AOE größer, Multi → Triple). Der Abgabetext
(„drei Stufen je Wächter") zieht beim G2-Nachzug nach.
Warum: Eine Formel skaliert auf jede Stufenzahl, ohne dass je
Stufe eine Tabellenzeile gepflegt wird — und die endgültige Tiefe
soll der Playtest bestimmen, nicht eine früh festgenagelte Drei.
Verworfen: feste drei Stufen (band das Balancing an eine Zahl,
die nie gemessen wurde).

## 2026-11-18 — Mine im Zielbild: Pendel-Lieferung statt Timer

Was: Die Diamanten-Gutschrift hängt im Zielbild an der **Ankunft
des Arbeiters am Sendegebäude** — die Arbeiter pendeln sichtbar
zwischen Mine und Sendegebäude, die Einkommensrate ergibt sich
aus Pendelstrecke × Arbeiterzahl. Das Minen-Panel ist das
Wirtschafts-Panel (Kacheln kaufen, Arbeiter kaufen/upgraden,
später mehr). Der Tropf bleibt bis dahin die Notlösung; die
Diamanten-Quelle bleibt im Code eine austauschbare Komponente.
Warum: Sichtbare Wirtschaft statt unsichtbarem Tick — der Spieler
sieht sein Einkommen laufen, und Upgrades haben natürliche Hebel
(mehr Arbeiter, schnellere Arbeiter). Gebaut wird das erst im
Alpha-Durchgang (P-B8 ist gestrichen).
Verworfen: Timer-Tick als Endzustand (der Tropf war immer als
Platzhalter kalibriert — „Mine mit einem Arbeiter").

## 2026-11-18 — Statistik-Endscreen im Semester, Zähler ab dem Refactor

Was: Der Endscreen wird schon im Semester die
**Statistik-Tabelle**: eine eigene Endscreen-Szene mit den Werten
aller Spieler (eigene Reihe hervorgehoben, je Wert der Beste
markiert, Platzierung); Werte-Kandidaten offen (Spieldauer,
höchstes Income, Diamanten-Income, Kacheln, Sends, Kills).
Ausgeschiedene können zuschauen oder jederzeit gehen (Escape →
Leave); wer geht, sieht den Schnappschuss zum Leave-Zeitpunkt —
Szenenwechsel heißt Partie verlassen, bewusst einfach. Endet die
Partie, wechseln alle automatisch in die Endscreen-Szene. Dafür
entsteht im Refactor eine **Statistik-Sammelstelle** je Spieler,
in die die Systeme ihre Ereignisse melden.
Warum: Zähler nachrüsten ist teuer, früh einplanen fast gratis —
und die Tabelle ist Isors gewünschtes Partie-Ende-Erlebnis. Die
simple M3-Fassung (Leben null → raus, letzter gewinnt) bleibt als
Win/Lose-Kern darunter bestehen.
Verworfen: Statistik erst nächstes Semester (nur Profile/Ränge
und Diagramme bleiben dort); Live-Zahlen für vorzeitig Gegangene
(bräuchte eine Netz-Verbindung aus der Endscreen-Szene heraus).

## 2026-11-19 — GameLog: statischer Datei-Logger als benannte Ausnahme

Was: Eigene statische Klasse `GameLog` (`Scripts/Diagnostic/`)
schreibt je Spielstart eine Logdatei in `Logs/` **neben dem Spiel**
(im Editor die Projektwurzel, gitignoriert; `Assets/` ist tabu, Unity
würde die Datei importieren), die Vorgänger-Generation bleibt als
`game-prev.log`; `persistentDataPath` nur als Rückfallebene für
schreibgeschützte Installationsorte. Unitys
`logMessageReceived`-Haken fängt app-weit Exceptions und Errors,
Start automatisch per `RuntimeInitializeOnLoadMethod` (deckt Menü
und Lobby ohne Szenen-Wiring ab). **Statisch als benannte Ausnahme**
von „keine Statics": reiner Querschnitts-Abfluss ohne Spielzustand —
Inspector-Verdrahtung durch jede Klasse wäre Boilerplate ohne Gewinn.
Warum: Playtest-Fehler sollen als schickbare Datei beim Tester
liegen; `Debug.Log` ist im Build verboten (Guidelines), Unitys
`Player.log` ist ungefiltert und im Editor leer.
Verworfen: Ablage nur in `persistentDataPath` („gut versteckt",
Isor) · MonoBehaviour-Logger mit Szenen-Wiring (Menü- und
Lobby-Fehler fielen durch). Entschieden von Isor.

## 2026-11-21 — Build-Marke V 0.0.005 übernimmt der Abgabe-Build

Was: Kein Zwischenbuild vor oder während des Refactors; die am
17.11. verabredete Marke V 0.0.005 trägt der Abgabe-Build nach der
Runde. Merkposten dazu: Das Versions-Feld in den Player Settings
steht noch auf 0.0.003 und muss beim Bauen auf 0.0.005 — die
GameLog-Kopfzeile meldet sonst den falschen Build.
Warum: Ein Build mitten im Umbau prüft einen Stand, den es danach
nicht mehr gibt, und das Refactor-Fenster bis ~24./25.11. ist knapp.
Verworfen: Vorab-Build am Refactor-Start — damit ist der offene
Punkt aus `PLAN.md` („Für die nächste Session", 18.11.) geklärt.
Entschieden von Isor.

## 2026-11-22 — Netz-Dienste über Instance-Zeiger, als Abmachung

Was: Die Einmal-Dienste der Gameszene (BuildGridNetMessenger,
TowerNetMessenger, MonsterSpawner) bieten sich wie MatchSetup über
einen Instance-Zeiger an — gesetzt in OnNetworkSpawn, geräumt in
OnNetworkDespawn, privater Setter. Die Szenensuchen samt ihrer
Error+Disable-Pfade sind raus; null heißt überall „zu früh, weiter
fragen". Namensrichtung lang: TowerNet → TowerNetMessenger (Rolle im
Namen), nicht Kürzung des BuildGridNetMessenger. Bewusst **keine**
Singleton-Erzwingung — der Zeiger ist eine Abmachung; die
handgebaute Szene macht den Doppel-Fehler praktisch unmöglich,
Erzwingung ist nachrüstbar, falls Szenen mal generiert werden.
Warum: Eine Auflöse-Logik überall gleich, und null bekommt eine
klare Bedeutung. Grenze benannt: Mehrfach-Dinge (vier Spielfiguren)
werden weiter gesucht — „welche ist meine" kann kein Zeiger
beantworten. Dazu die Auflöser-Regel: Das Feld, auf das der
Update-Wächter schlüsselt, wird **zuletzt** gesetzt, sonst winkt der
Wächter bei halb aufgelöstem Zustand für immer durch.
Verworfen: FindAnyObjectByType behalten (Ungleichheit zu MatchSetup
bliebe); Kurzname BuildGridNet (die Messenger-Metapher wäre aus den
Klassennamen verschwunden). Entschieden von Isor (Viererpaket).

## 2026-11-22 — Monster-Platzhalter: Einheitstempo, Werte per Formel

Was: Die 16 Typen sind angelegt (SO_Monster_01–12, SO_Boss_01–04 in
`Assets/SO_Settings/Monster/`), Werte nach Formel statt Handtabelle:
Preis × 1,35 je Stufe ab Grunt (25), Income 20 % und Kopfgeld 80 %
vom Preis, Leben folgt dem Preis; Bosse an den Ankerstufen 3/6/9/12
mit Preis × 4, Leben × 6, Income 25 %, Kopfgeld 100 %, Lebensabzug 5
(Endboss 10). **Tempo überall 2,0** (Isors Überlapp-Sorge) — damit
sterben die geplanten Rollen flink/zäh: Bei Einheitstempo wäre mehr
Leben zum gleichen Preis strikt besser, eine Rolle braucht eine
zweite Achse. Das ist ein **Platzhalter-Entscheid, keine
Design-Entscheidung** — die Rollen-Frage entscheidet die Alpha
(Ideen-Posten in ROADMAP → P-R). Sichtbarkeit zweifarbig: Grau
normal, Gold Boss, über ein neues BodyColor-Feld; die
Verhaltens-Schnittstelle nur als Naht (abstrakte MonsterSkill-
Basisklasse, leeres Feld = kein Skill).
Warum: Der Beschluss vom 18.11. verlangt Kapsel-Platzhalter mit
Grob-Balancing per Formel-Kurve — kalibriert wird in den Messrunden,
nicht heute. Entschieden von Isor (Design-Gespräch, 5 Punkte).

## 2026-11-26 — Zeitplan: Stunden-Modell mit Reserve, geeicht an der Messung

Was: Je Meilenstein geplante Stunden plus unverplante Reserve
(104/0 · 14/24 · 82/60 · 112/24 · 46/24, Summe 358 + 132 = 490 h),
gerechnet auf 24 h/Woche und ~30 h in den Ferienwochen; Fertig-Linie
eine Woche vor jeder Abgabe. Geeicht an den gemessenen ~88 h für M1,
Schätzungen rund 10 % höher als das Bauchgefühl. M1 hat 0 h Reserve
(die letzte Woche ist das Abgabepaket); engster Abschnitt ist der
Dezember (M2 und M3 parallel), benanntes Ventil: Feinschliff-Arbeit
rutscht zuerst in die Reservewochen, denn sie hat keinen festen
Umfang und gefährdet keine Abgabe-Kriterien.
Warum: „Ich plane lieber zu viel ein als zu wenig" (Isor); die
Bewertung verlangt realistische Zeitabläufe mit Pufferzeiten, und
nur gemessene Zahlen machen die Schätzung verteidigbar.
Verworfen: die knapperen Erst-Schätzungen ohne Aufschlag — von der
Grindstone-Messung widerlegt. Entschieden von Isor.

## 2026-11-26 — GDD-Schlussentscheide der Abgabefassung

Was: Die KI-Werkzeug-Deklaration gehört ins TDD, nicht ins GDD. Der
Asset-Bedarf nennt keine Store- oder Paketnamen, nur „freie
CC0-Packs" plus Eigenbau (Oberfläche selbst erstellt); das
Quellenverzeichnis ist gefüllt statt Platzhalter, die
Prototyp-Texturen ehrlich als Platzhalter markiert. Die
Boss-Ankündigung ist die einzige Ausnahme der Überraschungsregel:
eigener Klang und Effekt beim Wellenstart, ohne zu verraten, was
noch dabei ist. Die Farbfehlsichtigkeit steht als Entwickler-Satz
im GDD (statt des falschen „Testkandidat im Team" — es ist ein
Ein-Personen-Projekt).
Warum: Quellenverzeichnis und offene Punkte sind
Bewertungskriterien; konkrete Pack-Namen vor dem Einbau wären
Behauptungen. Entschieden von Isor.

## 2026-11-27 — Pitch: dunkles Visual-Deck mit genau einer Stil-Referenz

Was: Die Präsentation ist ein Folien-Artifact mit 15 Folien,
durchgehend dunkel und Visual-first: eigene Vektor-Grafiken
(Karten-Schema, Kreislauf, Wirtschafts-Fluss, Monster-Raster,
Klassen-Baum, Positionierungs-Matrix statt Referenz-Tabelle), dazu
Prototyp-Screenshots. Genau ein fremdes Bild: ein Screenshot aus
Idle Hero TD als Stil-Referenz für den Early Access, auf der Folie
gekennzeichnet. Die Quellen-Folie ist gestrichen (das
Quellenverzeichnis trägt das GDD), dafür zwei Schluss-Folien
(Prototyp → Alpha, Early Access → fertige Version); Seitenzahlen
als „n / 15".
Warum: First-Grade-Anspruch — „auf die Spielidee angepasstes
Design" ist Bewertungskriterium, und die Matrix macht die
Marktlücke sichtbar und löst zugleich das Rechteproblem fremder
Spiel-Screenshots. Verworfen: die helle Erstfassung (las sich als
Dokument, nicht als Pitch); mehrere fremde Referenzbilder.
Entschieden von Isor.

## 2026-11-27 — Weiterarbeit: Escape-Treppe zuerst, Neu-Abgabe optional

Was: Erster Code-Schritt nach der Abgabe ist ein minimales
Ingame-Menü (nur Resume und Exit) samt Escape-Treppe: Escape
schließt erst offene Panels, bricht dann die laufende Aktion ab und
öffnet sonst das Menü. Das volle Ingame-Menü folgt erst zum Ende.
Davor eine Design-Runde für den Überblick. Steht das bis Sonntag,
folgen Build V0.0.006 und eine Neu-Abgabe des Prototyps; sonst
bleibt die eingereichte Fassung.
Warum: Der abgegebene Build hat keine Beenden-Option (nur Alt+F4) —
aufgefallen erst beim Abgabetest, und Escape-schließt-Panels fehlte
ohnehin. Entschieden von Isor.

## 2026-12-03 — Pitch gehalten: Deck bleibt, Feedback nur ins G2

Was: Die Pitch-Präsentation ist am 03.12. gehalten; das
Folien-Artifact bleibt unverändert die abgegebene M1-Fassung. Die
zwei Punkte aus dem Durchgang (Welle läuft gegen den eigenen oder
gegnerischen Weg samt Türmen — Solo wie Multiplayer, man schickt
sich selbst oder den anderen; Third-Person deutlicher nennen) gehen
als Rohmaterial in den G2-GDD-Nachzug (`GDD.md` → „Entwurf",
Eintrag vom 2026-12-03).
Warum: Das Deck ist Teil der eingereichten Abgabe vom 27.11. — eine
nachträgliche Änderung wiche von der bewerteten Fassung ab.
Verworfen: die zwei Stellen im Deck nachziehen; eine neue
Präsentationsfassung. Entschieden von Isor.

## 2026-12-04 — P4-Design-Runde: Ingame-Menü, Quit über die Endszene

Was: Die Escape-Treppe vom 27.11. bleibt wie beschlossen. Das
Mini-Menü ist zentriert, trägt den Titel „Menü" und ist modal
(Vollbild-Raycast-Blocker, dazu Sperre für Laufklick, Kamera und
Hotkeys); Inhalt: Resume, Options (ausgegraut, Platzhalter bis zur
Settings-Runde) und Quit Game. Quit zieht lokal einen Schnappschuss
der Brett-Werte in einen statischen Container, trennt dann das Netz
und lädt die Endszene; von dort geht es ins Hauptmenü. Die Endszene
(Zielbild Topic 13) wird in P4 mitgebaut und zeigt vorerst nur, was
heute gemessen wird (je Spieler Leben, Gold, Diamanten, Kacheln);
die Statistik-Spalten wachsen mit der Sammelstelle aus Block 7 nach.
Warum: Richtung Alpha bauen, statt Menü und Quit-Weg mehrfach
anzufassen (Isors Maßstab); der Schnappschuss vor der Trennung
braucht kein Netz und trägt auch den Fall, dass der Host geht.
Verworfen: das End-Panel in der GameWorld (Isors Fund: geht der
Host, despawnt die Netz-Welt auf den Clients — das Panel wäre genau
im Endfall kaputt); die Endszene erst mit der Alpha zu bauen (eine
leere Szene war der einzige Gewinn des Aufschubs, seit die
Brett-Werte sie füllen). Bekannte Kante, in V1 akzeptiert: Quit des
Hosts beendet die Partie für alle, NGO hat keine Host-Migration —
die Clients erleben einen Verbindungsverlust. Entschieden von Isor.

## 2026-12-05 — Endszenen-Tafel V1: ein Textfeld, Naht fürs Zeilen-Prefab

Was: Die Tafel der Endszene ist in V1 **ein** TMP-Textfeld, das der
EndSceneController zeilenweise aus dem MatchSnapshot füllt — je
aktiver Sitz „Player N" plus die vier Brett-Werte, der eigene Sitz
mit „(you)" markiert; Spielernamen gibt es auf den Brettern noch
nicht. Benannte Naht: Kommen Namen, Icons oder Hervorhebungen
(Statistik-Endscreen, Beschluss vom 2026-11-18), wird die Tafel auf
ein Zeilen-Prefab umgestellt — zu tauschen ist nur das Innere des
EndSceneController; Schnappschuss und Szene bleiben.
Warum: Der Schnappschuss trägt heute vier Zahlen je Sitz, ein
Textfeld zeigt sie vollständig — ein Prefab-System wäre Ausbau ohne
heutigen Nutzen, und die Statistik-Spalten wachsen ohnehin erst mit
der Sammelstelle nach.
Verworfen: das Zeilen-Prefab schon jetzt bauen. Entschieden von Isor.

## 2026-12-07 — Block 6 im Solo-Modus: Isor baut, Claude plant visuell

Was: Der Refactor-Block 6 (Türme) läuft als Solo-Experiment — Isor
schreibt allen Code selbst von der leeren Datei; Claude liefert vorab
einen visuellen Bauplan (Klassen, Zuständigkeiten, Aufruf-Wege),
danach Hilfe nur auf Zuruf in Stufen (Systemfakt → Hinweis →
Pseudocode → Gerüst als letzte Stufe, auf Ansage), Review erst, wenn
Isor eine Station fertig meldet; Kommentare und Header trägt Claude
beim Review nach. Das Lern-Log trennt Eigen- und Stütz-Anteil — der
Block ist zugleich Solo-Messstrecke. Zwei Regler sind als Empfehlung
vorbelegt und werden beim Blockstart bestätigt: Bauplan nur als
Kästen + Aufgaben (ohne Methodennamen), Review je Klasse.
Warum: Isors eigener Befund — TODO-Gerüste üben das Ausfüllen, nicht
das Anfangen vor der leeren Datei; er will die Messlatte heben.
Block 6 eignet sich dafür: Das Design ist entschieden
(„2026-11-18 — Wächter-Architektur"), der heutige VillageArcher ist
die Vorlage zum Dagegenlesen, die drei weiteren Austeil-Strategien
sind Wiederholungen desselben Musters, und der Sichttest urteilt
sofort.
Verworfen: weiter mit TODO-Gerüsten in der Datei (der bekannte Weg;
auf Isors Zuruf jederzeit zurückholbar). Entschieden von Isor.

## 2026-12-10 — Ferien-Pensum: 5–6 Stunden geplant, Crunch bleibt Bonus

Was: Für das Urlaubsfenster (23.12.–10.01.) werden 5–6 konzentrierte
Projekt-Stunden am Tag geplant; 8–10-Stunden-Tage bleiben Bonus an
guten Tagen, ein freier Tag pro Woche, die Weihnachtstage bleiben
unverplant; abends Stream wie geplant. Dazu die Testwelle: Anfang
Januar geht ein Build an alle Tester, mit Fragebogen — die Fragen
speisen sich aus den P2-Prüf-Merkposten (ROADMAP → P2); die
Antworten steuern die Feel-Justierung im Januar/Februar (M4/M5).
Warum: Isors erster Ansatz war „mindestens 8, optimal 10 Stunden
plus Stream" — das wäre Crunch als Planungsgrundlage und widerspricht
der Hausregel, dass Mehrarbeit Reserve ist und nie verplant wird.
5–6 Stunden über rund 19 freie Tage sind ~100 Stunden, fast das
Doppelte des gesamten Prototyps (P-B1–P-B7 grob 50–60 h getrackt) —
der Meilenstein-Plan trägt also ohne Minimum-Crunch, und der
erhoffte Skill-Sprung kommt aus dem Solo-Modus, nicht aus der
Stundenzahl.
Verworfen: 8 Stunden als tägliches Minimum festzuschreiben.
Entschieden von Isor.

## 2026-12-12 — Block 6 nachjustiert: Muster gemeinsam, Wiederholungen solo

Was: Der Solo-Modus für Block 6 wird nachjustiert. TowerBase, der
Strategie-Obertyp und die erste Austeil-Strategie (Einzelschaden)
entstehen gemeinsam nach dem bekannten Modell (Entwurf vor Gerüst,
TODO-Gerüste in der Arbeitsdatei, Isor tippt, Claude kommentiert).
Die Strategien zwei bis vier und die Messenger-Posten (GameLog-Zeilen,
Turm-Abriss im Demolish-Frame) baut Isor solo — sie sind laut
Solo-Beschluss Wiederholungen desselben Musters und bleiben die
Messstrecke. Checkpoint: Hängt eine Wiederholung länger als einen
Abend, wird der Regler erneut geprüft.
Warum: Der reine Solo-Einstieg lief auf eine Unity-Wissenslücke
(Klassen- gegen Asset-Ebene der ScriptableObjects, Lern-Log
2026-12-12) und auf Isors Zeit-Sorge Richtung Goldmaster; das
Architektur-Modell selbst hatte er eigenständig richtig hergeleitet.
Das Muster einmal geführt legen und die Wiederholungen messen hält
beides: Tempo und Messlatte.
Verworfen: ganz zurück zu TODO-Gerüsten für den ganzen Block (gäbe
die Messstrecke ohne Not auf); solo durchbeißen mit schnelleren
Hilfe-Stufen (Zeit-Risiko und Frust ohne Mehrwert gegenüber der
Wiederholungs-Messung). Entschieden von Isor.

## 2026-12-12 — Chain statt MultiShot: der dritte Turm-Effekt springt

Was: Der dritte Austeil-Effekt heißt Chain (`ChainAttackStrategy`):
Der Treffer springt vom Fokus-Ziel zum jeweils nächstgelegenen noch
nicht getroffenen Monster — höchstens 3 Sprünge (`_chaincount`), kein
Zurückspringen (die Kette merkt sich ihre Opfer), Sprungreichweite
`_shootJumpRange` gemessen vom zuletzt Getroffenen. Je Sprung eine
einstellbare Verzögerung (`_jumpDelay`) und 20 % Schadensabfall
(`_jumpDamageFalloff`), beides Asset-Regler. Die Sprungsuche läuft
per OverlapSphere plus Distanzvergleich; die Schadens-Sequenz als
Coroutine auf der TowerBase (ein ScriptableObject kann kein yield —
Rezept in der Strategie, Herd im MonoBehaviour).
Warum: Isors beschriebenes Verhalten („springt auf den nächsten
Gegner") ist fachlich ein Chain/Bounce, kein MultiShot — der träfe
mehrere Ziele gleichzeitig. Chain und Area spielen sich messbar
verschieden (gedeckelte Sprünge gegen Klumpen-Skalierung), also zwei
echte Rollen statt Duplikat. Verzögerung und Abfall, damit die Kette
im Spiel nicht wie Area-Schaden liest. Die Raycast-Suche fiel am
Sichtbefund: NavMesh-Monster laufen nebeneinander, eine dünne Linie
nach hinten verfehlt sie.
Verworfen: paralleler MultiShot (geparkt als möglicher späterer
Extra-Turm oder ein Upgrade); SphereCast als dickerer Strahl (rettet
den 90°-Nachbarn nicht). Entschieden von Isor; der Fertigbau der
Klasse ist deklarierter Claude-Bau (Energie-Ende, `REFACTOR_LOG.md`
→ Block 6).

## 2026-12-12 — Debug-Gizmos als Hook am Strategie-Vertrag

Was: `TowerAttackStrategy` trägt ein virtuelles
`DrawGizmo(TowerBase tower)` mit leerem Rumpf (hook method).
`TowerBase.OnDrawGizmos` ruft es mit sich selbst auf — davor ein
Null-Wächter, weil der Callback auch im Edit-Mode läuft, wo nie
initialisiert wurde; dafür neu der Lese-Getter `FocusedTarget`.
Jeder Erbe zeichnet nur, was ihm gehört: SingleTarget die Ziellinie,
Area die Trefferbox (Halbkanten mal zwei), Chain Linie plus
Sprungkugel.
Warum: Sichtbares Messgerät vor der Fehlersuche (zeigen statt
vorstellen); die Besitzfrage hält TowerBase frei von Erben-Wissen —
kein `is`-Kaskaden-Code im Turm.
Verworfen: Gizmo-Code je Effekt in der TowerBase (fremder Besitz,
wächst je Typ). Bedarf erkannt von Isor, Zuschnitt empfohlen von
Claude, entschieden von Isor.

## 2026-12-13 — Status-Effekt-System: Erb-Säulen auf Asset- und Laufzeit-Ebene

Was: Monster-Debuffs/-Buffs laufen als eigenes Status-Effekt-System
mit je einer Erb-Säule pro Ebene. Laufzeit: abstrakte reine
C#-Basisklasse `MonsterStatusEffect` (Restdauer, Tick mit gereichter
Delta-Zeit, Abgelaufen-Frage, virtuelle Tempo-Antwort Standard 1) mit
Erben wie `SlowEffect`; eine Instanz je Treffer, besessen und getickt
vom Monster. Asset: abstrakte Steckbrief-Basis
`StatusEffectDefinition` (ScriptableObject: Dauer, Stapelbar-Flag,
abstrakte Fabrik-Methode `BuildEffect`) mit Erben wie
`SlowEffectDefinition` (Multiplikator-Regler, `CreateAssetMenu`).
Die Werte fließen als Kopien durch den Konstruktor; die Instanz kennt
den Steckbrief nicht (Merkregel: Referenz nur, wenn man sich
wiedersehen muss — das Monster behält seine Definition, der
Kurzzeit-Effekt nicht). Türme verteilen Effekte über den Basistyp.
Ablage: `Scripts/Monsters/StatusEffect/`, Assets unter
`SO_Settings/Effects/`.
Warum: Zielbild Final Release mit mehreren Effekten; Isors
Vermischungs-Einwand — Effekt-Werte gehören nicht ins
Angriffsverhalten, die Strategie ist nur Verteiler; die Basis ist der
Steckdosen-Typ für den künftigen Inspector-Slot (dasselbe Muster wie
das Strategie-Feld der TowerDefinition).
Verworfen: Slow-Logik inline in der Monster-Klasse (Fattening beim
zweiten Effekt); Effekt-Werte als Regler in der Angriffs-Strategie
(Vermischung); Konstruktor nimmt die Definition entgegen (koppelte
die reine C#-Ebene an UnityEngine). Entschieden von Isor.

## 2026-12-13 — Abgeleiteter Wert: Tempo wird gerechnet, nie gesetzt

Was: Das Monster-Tempo wird nie verstellt und zurückgestellt. Das
Grundtempo aus dem Steckbrief bleibt unangetastet; das effektive
Tempo entsteht jeden Frame neu aus Grundwert × Antwort der aktiven
Effekte (`GetSpeedMultiplier`, Standard 1). Ein abgelaufener Effekt
fliegt aus der Liste — es gibt kein Zurücksetzen und damit keinen
Zurücksetz-Bug bei mehreren Quellen. Wortwahl `speedMultiplier`
(Isors Herleitung): 1 normal, unter 1 langsamer, über 1 schneller —
die Naht trägt später auch Buffs (Haste als weiterer Erbe).
Warum: Das Setz-und-Rücksetz-Modell kippt, sobald zwei Türme dasselbe
Monster treffen (wer stellt wann zurück?); der abgeleitete Wert löst
Stapeln und Aufräumen strukturell.
Verworfen: Methodenpaar „Tempo runter / Tempo rauf" am Monster.
Entschieden von Isor.

## 2026-12-13 — Stack-Regel: Flag am Steckbrief, Slow nicht stapelbar

Was: Ob ein Effekt stapelbar ist, erklärt sein Steckbrief
(`Stackable`); durchgesetzt wird es vom Monster an der Annahme-Stelle.
Nicht stapelbar heißt: nie zwei Einträge gleichen Typs in der Liste —
ein neuer Treffer frischt den Timer auf, statt zu doppeln oder zu
addieren. Der Slow ist nicht stapelbar; Testwerte Multiplikator 0,5
und Dauer 2 s als Asset-Regler.
Warum: Stapelbarkeit ist Definition, kein Laufzeit-Zustand — Effekt
erklärt, Monster vollstreckt (zwei Besitzer, zwei Aufgaben);
Auffrischen statt Ignorieren, damit Dauerbeschuss nicht schwächer
wirkt als ein Einzelschuss.
Verworfen: Stapelbar-Flag an der Instanz (totes Flag je Kopie);
Faktoren addieren. Entschieden von Isor.

## 2026-12-13 — On-Hit-Naht am Turm-Steckbrief benannt

Was: Benannte Erweiterung, nicht gebaut: Später trägt die
TowerDefinition ein Feld „On-Hit-Effekt" vom Basistyp
`StatusEffectDefinition` (Muster wie `SpecialSkill` am
Monster-Steckbrief) — dann kann jeder Turmtyp jeden Effekt verteilen,
ohne dass Strategien angefasst werden. Bis dahin referenziert die
jeweilige Strategie ihren Effekt-Steckbrief direkt.
Warum: Isors Upgrade-Gedanke aus der Design-Runde; die Naht kostet
heute nichts und hält die Strategien als reine Verteiler.
Verworfen: das Feld schon jetzt einbauen (kein zweiter Nutzer, kein
Sichttest dafür). Entschieden von Isor.

## 2026-12-13 — Lern-Griffe im Vollpensum statt Extra-Schiene

Was: Das Coding-Training findet innerhalb der laufenden
Projektstunden statt, über vier feste Griffe: Isor entscheidet zuerst
(Entwurf vor Gerüst, Design-Einwände) · Vorhersage-Satz vor jedem
Handgriff · Drei-Minuten-Abruf des letzten Stands am Session-Start,
vor jedem Lesen · Fragerunde am Blockende. Bei Überlast schaltet das
Format auf geführte Einzel-Handgriffe (eine Aufgabe pro Nachricht,
Isor tippt), ohne die Griffe aufzugeben.
Warum: Das Pensum ist voll, der Stream der einzige Ausgleich —
zusätzliche Übungsposten sind nicht unterbringbar; der Auftrag an die
AI lautet „trägt das Pensum, trainiert dabei", und die Lernwirkung
steckt im Abrufen und Entscheiden, nicht im Zuhören. Anlass war der
Überlast- und Selbstzweifel-Moment in der Slow-Session (Lern-Log
2026-12-13).
Verworfen: eine AI-freie Übungs-Schiene neben dem Projekt (keine
Zeit; von Isor klar abgelehnt — AI bleibt Stützrad und Träger
zugleich). Entschieden von Isor.

## 2026-12-14 — GDD-Abbildungen: ein heller Hausstil aus eigenen Vektor-Grafiken

Was: Die Abbildungen des GDD entstehen als eigene SVG-Grafiken in
einem einheitlichen Stil, der auf den Spiel-Look zeigt (cozy,
stilisiert): heller Creme-Grund, runde Formen, warme Palette mit
Blau/Orange als Bedeutungspaar und Mint für Monster/Senden,
Beschriftung als zweiter Träger neben der Form, Phasen-Schildchen
dunkelbraun mit heller Schrift (Trennung über Helligkeit statt
Farbton — Farbfehlsichtigkeit), zarter Rahmen um die Bildfläche.
Fürs GDD bleiben die Bilder hell, weil die Druckseite weiß ist; für
Folien entstehen später dunkle Varianten per Farbtausch am SVG
(Muster GDD_Gantt_Zeitplan). Ablage im Datenbaum: PNGs in den
Bildordner des Abgabe-Baus (`01_Uni\Semester_3\Arbeitsdateien`),
SVG-Quellen daneben in `Bildquellen` — der Generator reist mit.
Warum: Alisas Peer-Feedback verlangt Beispiel- und Referenzbilder
quer durchs GDD; ein GDD-Bild soll die Vorstellung des Lesers in
Richtung Endprodukt lenken (Isor), und ein Stil für alle Bilder
trägt zugleich die Präsentationen des restlichen Semesters.
Verworfen: stil-neutrale Wireframes (Claudes Erstvorschlag).
Entschieden von Isor.

## 2026-12-14 — Kern-Schleife-Abbildung zeigt die Spieler-Schleife

Was: Die Abbildung zum Kapitel „Die Schleife" zeigt die
Spieler-Schleife Bauen → Senden → Kämpfen als Kreis mit drei
Knoten; die Phasen hängen als Schildchen daran („Bauphase",
„jederzeit", „Wellenphase"), der Timer-Takt steht als Fußzeile.
Die Belohnung steckt im Knotentext (Senden: Einkommen steigt
dauerhaft; Kämpfen: Abschüsse bringen Gold). Endabnahme am
überarbeiteten Bild und Einbau ins Manuskript folgen in der
nächsten Session.
Warum: Die Kern-Schleife ist definiert als das, was der Spieler
immer wieder tut (`Kern/GDD_RULES.md`) — Isors Einwand gegen den
ersten Entwurf traf genau diese Definition; der Phasen-Takt bleibt
als Schildchen und Fußzeile im Bild und ausführlich im Text.
Verworfen: Variante A mit der Phasen-Uhr Bauphase/Wellenphase als
Hauptmotiv. Entschieden von Isor.

## 2026-12-15 — Klassen-Verteilung: Druide ersetzt Paladin, Verhalten neu gemischt

Was: Die vier Spezialisierungen tragen die vier gebauten
Austeil-Verhalten neu verteilt: Krieger = harter Einzelschlag
(Single), Magier = Flächenschaden (Area), Druide = Verlangsamung
(Slow), Archer = Kettenpfeil (Chain). Der Druide ist neu im Set und
ersetzt den Paladin des Abgabetexts; Mönch und Paladin stehen bei
den Nach-Release-Kandidaten (Paladin bleibt zudem als
Krieger-Zweitebene reserviert). Das GDD ist umgestellt: Kapitel
„Türme und Upgrades" samt Klassenbaum-Abbildung, Thema-Kapitel,
Asset-Tabelle, Nach-Release-Listen.
Warum: Die Klassen sollen verteilter wirken als in der Zuordnung
vom 2026-11-18 (Krieger=Area, Magier=Slow, Ranger=Chain): Ein
Magier liest sich als Flächen-Zauberer, der Treffer-Slow passt zum
Druiden-Bild, und die Zuordnung ist reine Steckbrief-Sache — die
Strategy-Bausteine aus Block 6 bleiben unverändert.
Verworfen: „Scharfschütze" als vierte Klasse (klingt nach Soldat,
nicht nach Adventure); Mönch für Slow (schwächstes Bild); Paladin
für Slow (Namenskollision mit der Krieger-Zweitebene, Aura- statt
Treffer-Bild).
Entschieden von Isor.

## 2026-12-15 — Abriss-Erstattung: 70 Prozent nur bei Türmen

Was: Kacheln kennen keinen Abriss-Rabatt — Abreißen legt die Kachel
voll in den Vorrat zurück. Die 70-Prozent-Erstattung gilt
ausschließlich für Türme (Sell am Klassen-Panel). Die Formulierung
„Kachel-Panel mit sichtbarer 70-%-Erstattung" aus dem HUD-Zielbild
vom 2026-11-18 ist damit hinfällig.
Warum: Kacheln sind Material und pendeln zwischen Vorrat und Feld;
Türme werden wirklich abgerissen und zu Geld (Isor). Der
GDD-Kapiteltext sagte es bereits richtig, nur das Zielbild wich ab.
Verworfen: 70-Prozent-Erstattung auch für Kacheln.
Entschieden von Isor.

## 2026-12-15 — Panel-Bildsprache: ein Muster für alle Gebäude- und Turm-Panels

Was: Die Panel-Abbildungen des GDD folgen einem Muster aus Isors
Skizzen: Titelzeile · Bild plus Text und Werte (Name, kleine
Hintergrundgeschichte, darunter die Werte) · Aktionsfläche — ein
Kauf-Raster mit Preis direkt am Feld (Mine, Sendegebäude,
Spezialisierungs-Wahl) oder Buttons (Upgrade, Sell). Skills stecken
in Rechteck-Slots, je Klasse zunächst einer, leere Slots zeigen den
Platz für spätere. Symbolsprache: Die Münze heißt ausschließlich
„kostet", Erstattungen stehen als Plus-Betrag, Sell trägt eine
Abrissbirne. Richtungsvorgabe für die UI-Design-Runde vor M4, dort
fällt die finale Icon-Sprache.
Warum: Ein Muster für alle Panels trägt Wiedererkennung im Spiel
wie im Dokument; die Münze doppelt zu besetzen (kaufen und
verkaufen) war mehrdeutig.
Verworfen: Münze, Hammer und Preisschild als Sell-Symbol (Münze =
kaufen, Hammer = bauen, Schild zu unklar); lose Skill-Icons ohne
Slot-Rahmen (später mehrere Skills je Klasse).
Entschieden von Isor.

## 2026-12-16 — GDD-Neugliederung: Treppen-Aufbau, Umbau vorgezogen in G2

Was: Das GDD wird nach dem neuen Blockmodell der GDD_RULES
(`Kern/DECISIONS.md`, Eintrag vom 2026-12-16) neu gegliedert —
vorgezogen in den G2-Nachzug statt wie am 2026-12-15 geplant erst zum
Goldmaster. Die Kapitelfolge: Pitch (plus Anker-Satz zur
Referenz-Tradition) → Spielwelt (Karte und Gebiete · Bauzone ·
Wirtschaftsraum · Thema und Stil samt Story-Absatz) → Kern-Schleife
(Rundentakt · Bauphase · Wellenphase · Leben und Sieg) → Wirtschaft
(Zwei Währungen · Gold und Einkommen · Diamanten und Mine — bewusst
simpel, die Panel-Tiefe wohnt im UI-Kapitel) → Spieler → Kacheln und
Wegbau → Türme (Towerbau · Klassensystem · je Klasse ein
Unterkapitel) → Senden → Monster (Normale · Bosse · Laufregeln;
einzelne Typen bekommen ihr Unterkapitel erst, wenn sie designt
sind) → Benutzeroberfläche → Persistenz → Audio → Referenzen → USP →
Zielpublikum → Ziel und Umfang → Zeitplan → Technik-Kapitel →
Quellenverzeichnis. Dazu: ins Referenzen-Kapitel ein bis zwei Sätze
zur Warcraft-3-Custom-Map-Kultur (Lernziel K4) · Screenshots fremder
Spiele kommen in die Präsentation, nicht ins GDD · keine
„Coming soon"-Überschriften — Zukünftiges bleibt in „Ziel und Umfang
→ Nach dem Release".
Warum: Setzt das Dozentinnen-Feedback vom 04.12. um (Überblick vor
Tiefe, Zusammengehöriges bündeln — und Feedback einarbeiten ist der
G2-Auftrag, die Struktur-Note fällt bei dieser Abgabe) und Isors
Pflege-Ziel: definierte Kapitel mit Unterkapiteln, damit neue Inhalte
einen festen Platz haben und die Kapitel später als Folien-Plan der
Präsentationen taugen. Wirtschaft steht vor den System-Kapiteln, weil
Kacheln, Türme und Senden sonst vier Kapitel lang unerklärte
Währungen benutzen; Referenzen stehen spät, weil ihr Text die
Unterschiede in System-Begriffen erklärt und der USP direkt auf ihnen
aufbaut.
Verworfen: Umbau erst zum Goldmaster (jede weitere Fassung hätte die
alte Gliederung weitergeschleppt) · Wirtschaft hinter den Monstern
(Isors erster Wurf — vier Kapitel unerklärte Währungen) · Referenzen
früh nach dem Pitch oder zwischen Spielwelt und Kern-Schleife
(unterbricht die Rampe; das Frühe leistet der Anker-Satz im Pitch) ·
eine dritte Überschriften-Ebene (Formatvorlage ungeprüft,
Inhaltsverzeichnis lärmig — die Klassen sind Unterkapitel auf
`##`-Ebene) · fremde Screenshots im GDD (Quellen- und Lizenzaufwand
am Abgabetag; der Satz „alle Abbildungen selbst erstellt" fiele).
Entschieden von Isor.

## 2026-12-16 — Spielfeld-Abbildung: Draufsicht mit Portal rechts und Kristall links
Was: Die neue Abbildung „Spielwelt von oben mit vier Gebieten und
Fluss-Kreuz" (GDD → Spielwelt → Karte und Gebiete) zeigt Portal
rechts, Kristall links und dazwischen den geraden gestrichelten
Standardweg mit Laufrichtung nach links — so, wie das Spielfeld
wirklich gebaut ist. Wirtschafts-Icons (Mine, Sendegebäude) in allen
vier Gebieten, beschriftet nur in Gebiet 1; Gebiets-Zahlen als
Schildchen im Uhrzeigersinn (1 oben links); quadratische Karte
mittig, links die Maß-Notiz, rechts die Legende, damit die
16:9-Fläche keine leeren Flanken hat.
Warum: Der erste Entwurf zeigte Portal und Kristall seitenverkehrt
und den Wirtschaftsraum nur in einem Gebiet — die Abbildung muss dem
echten Feld-Aufbau entsprechen (Monster spawnen rechts und laufen
nach links), und funktional Gleiches muss überall gleich aussehen.
Verworfen: querformatige Gebiete (das Original ist quadratisch) ·
kleine mittige Karte mit leeren Flanken · geknickter Beispielweg
statt des geraden Standardwegs.
Entschieden von Isor (drei Iterationen am 2026-12-16).

## 2026-12-16 — Startwerte: ein Arbeiter von Partiebeginn an
Was: Das Wirtschafts-Kapitel schließt mit dem Unterkapitel „Startwerte",
und dort gilt jetzt: In der Mine pendelt von Partiebeginn an ein
einzelner Arbeiter, weitere werden gegen Diamanten gekauft. Vorher
stand der Start-Arbeiter nur als „wahrscheinlich" in der
GDD-Entwurfsnotiz vom 2026-11-08.
Warum: Diamanten starten bei null — ohne den Gratis-Arbeiter käme
die Wirtschaft nie in Gang, und das sichtbare Pendel-Prinzip wäre
beim Partiestart unsichtbar.
Entschieden von Isor.

## 2026-12-16 — Laufbefehl-Slot: fünfter Quick-Slot statt offener Frage

Was: Die Quick-Slot-Leiste trägt fünf Slots — Laufbefehl · Kacheln ·
Türme · Senden · Abreißen. Die offene Design-Frage „bekommt der
Laufbefehl einen eigenen Slot" ist geschlossen und aus GDD-Kapitel
und Sammelliste gestrichen; Text und HUD-Abbildung tragen die fünf
Slots.
Warum: Das HUD-Zielbild vom 2026-11-18 nannte die fünf Slots
bereits, und die fünf Werkzeug-Modi stecken seit dem Refactor als
Werkzeug-Zustand im Spiel — die Frage war faktisch entschieden. Dazu
das Dozentinnen-Feedback vom 04.12., Offenes mit Überzeugung zu
formulieren.
Entschieden von Isor.

## 2026-12-16 — Monster-Besonderheiten: Fähigkeiten auch für Normale möglich

Was: Normale Monstertypen unterscheiden sich über Attribute und
dürfen zusätzlich eine besondere Fähigkeit tragen, müssen aber
nicht; die vier Bosse tragen fest je einen Spezial-Skill. So steht
es im neuen Monster-Kapitel des GDD.
Warum: Mehr Freiheit beim Entwerfen der 16 Typen, und die
Architektur trägt es ohnehin — der Skill ist ein optionales
Verhalten am Steckbrief.
Verworfen: die härtere Zielbild-Formulierung vom 2026-11-18
(„Normal-Monster haben keins, Bosse eins").
Entschieden von Isor.

## 2026-12-16 — Teuerster Boss: schwerster Gegner statt unsichtbares Ende

Was: Der teuerste Boss ist schlicht der schwerste Gegner des Spiels.
Die offene Design-Frage, ob er als unsichtbares Ende dient (so knapp
besiegbar, dass der erste Absender sich einen spürbaren Vorsprung
verschafft), ist gestrichen — aus dem Monster-Kapitel und der
Sammelliste.
Warum: Der Abgabetext soll Offenes mit Überzeugung formulieren
(Dozentinnen-Feedback vom 04.12.); wie schwer der Boss am Ende
wiegt, stellen die Balancing-Messrunden ein, eine Design-Zusage
braucht das GDD dafür nicht.
Entschieden von Isor.

## 2026-12-16 — Zahnrad-Knopf im HUD öffnet das Ingame-Menü

Was: Neben dem Spielerprofil oben links sitzt ein Zahnrad-Knopf, der
das Ingame-Menü öffnet — als Maus-Weg zusätzlich zu Escape. Steht im
UI-Kapitel und in der HUD-Abbildung.
Warum: Das Menü war bisher nur über Escape erreichbar; ein
sichtbarer Knopf macht es mit der Maus auffindbar.
Entschieden von Isor.

## 2026-12-16 — Pitch-Neufassung zur GDD-Abgabe, mit Referenzbildern

Was: Zur Abgabe am 18.12. gibt es eine neue Präsentation (19 Folien)
im Farbstil der Fassung vom 27.11., gebaut auf einer Kopie der alten
pptx. Folgt der Kapitelreihenfolge des GDD, je Folie ein Titel und
ein großes GDD-Bild, kaum Text; die Redepunkte stehen in den
Sprechernotizen. Neu sind zwei Referenz-Folien mit je einem Bild pro
Vergleichsspiel samt Quellenzeile: Wintermaul Wars (Standbild aus
einem YouTube-Video, Overlay weggeschnitten), Legion TD (Bild aus
Legion TD 2, als Nachfolger gekennzeichnet), Isle of Arrows, Rogue
Tower und Thronefall (Steam-Shopseiten). Bilder in
`Arbeitsdateien\Referenzbilder\`. Löst „genau ein fremdes Bild" aus
dem Eintrag vom 2026-11-27 und „keine neue Präsentationsfassung" aus
dem Eintrag vom 2026-12-03 ab; die Fassungen vom 27.11. und 30.11.
liegen archiviert in `Arbeitsdateien\Sicherung\`.
Warum: Das Dozentinnen-Feedback vom 04.12. verlangt Referenzen mit
Bildmaterial, und Struktur und Ablauf sollen zum neu gegliederten
GDD passen. Wenig Text, weil die Bilder des GDD die Systeme schon
tragen.
Verworfen: je Spiel eine eigene Folie (Referenz-Block wird der
längste) · alle fünf auf einer Folie (Bilder zu klein) · ein
Folien-Artifact statt pptx (Isor will in PowerPoint nachschieben
können).
Entschieden von Isor.

## 2026-12-17 — Quellenverzeichnis nach Harvard, vor dem Upload

Was: Das GDD bekommt vor dem Canvas-Upload ein Quellenverzeichnis
nach dem SAE-Harvard-Leitfaden: alle im Text genannten Spiele,
Warcraft-3-Karten, Engine, Netzwerk-Bibliothek, Werkzeuge und
Texturen, alphabetisch, mit Kurzbelegen im Text. Muster wie im TDD
aus Semester 2. Wintermaul Wars ohne gesicherten Urheber als
„o. A., o. J.". Die Pitch-Präsentation bekommt keine Quellenfolie;
die Bildzeilen unter den Referenzbildern bleiben, wie sie sind.
Warum: Die Aufgabe fragt ausdrücklich nach allen Quellen und einem
Quellenverzeichnis, und die SAE schreibt Harvard vor. Das alte
Verzeichnis nannte nur Texturen und Werkzeuge, keines der
Vergleichsspiele.
Verworfen: deutsche Fassung unverändert lassen und nur die englische
korrigieren · Neubau der docx (hätte Isors Word-Finish gekostet) ·
die letzten Feinheiten (spitze Klammern, „o. O.") noch vor dem Upload
(Isor hatte bereits hochgeladen; bei Feedback neu ansehen).
Entschieden von Isor.

## 2026-12-19 — Alpha-Plan als Richtung: Reihenfolge steht, Tage nicht

Was: Für die Alpha (Abgabe Fr 08.01.) gilt eine Reihenfolge statt eines
festen Tagesplans: Türme und Monster fertig → Sieg und Niederlage →
Mine mit pendelnden Arbeitern → UI → Assets und Audio nach und nach.
Die Tage dazu (`PLAN.md` → „Alpha Pathmakers TD") sind Orientierung.
Die interne Fertig-Linie wandert vom 26.12. auf etwa Mi 06.01.
Warum: Wie viel an den Ferientagen wirklich passiert, zeigt sich erst
dabei; Ziel ist, schneller zu sein als der Plan (Isor). Der 26.12. war
nicht mehr zu halten: Sieg und Niederlage, Mine, UI, Spielsounds und das
erste Asset sind noch offen. Das Turm-System kommt zuerst, weil es
angefangen daliegt.
Verworfen: die Fertig-Linie 26.12. halten; ein fester Tagesplan.
Entschieden von Isor (Reihenfolge und Richtung), Fertig-Linie auf
Claudes Vorschlag.

## 2026-12-27 — Code immer auf Goldmaster-Niveau, Mechaniken bis 04.01.

Was: Der Code wird von Anfang an vollständig gebaut, so wie er zum
Goldmaster stehen soll. Alpha, Beta und Goldmaster unterscheiden sich
nur in Optik und Audio. Bis zum 04.01. stehen alle Mechaniken und
Features im Code; danach kommen nur noch Feinschliff, Spielgefühl,
Optik, Effekte, Audio und Assets. Anfang Januar spielen Tester.
Reihenfolge bis dahin in zehn Schritten: `ROADMAP.md` → Stand
2026-12-27.
Warum: Ein spielbarer, runder Stand für den Playtest Anfang Januar;
kein zweiter Code-Durchgang zwischen den Abgaben.
Verworfen: je Abgabe ein eigener, kleinerer Code-Stand.
Entschieden von Isor.

## 2026-12-27 — On-Hit-Effekte als Liste am Turm-Steckbrief

Was: Welche Status-Effekte ein Treffer auslöst, steht als Liste in der
`TowerDefinition` (`OnHitEffects`). `TowerBase.DealHit` wendet erst die
Effekte an, dann den Schaden. Die Angriffs-Strategien rufen nur noch
`DealHit` und entscheiden allein, wer getroffen wird. Eine
`SlowAttackStrategy` gibt es nicht. Das ändert die On-Hit-Naht vom
2026-12-13.
Warum: Ein Effekt gehört nicht zur Verteilung der Treffer (Isor). Mit
der Liste kann jede Strategie mit jedem Effekt kombiniert werden, und
ein Turm kann später mehrere Effekte tragen.
Verworfen: `SlowAttackStrategy` als vierte Strategie · ein einzelnes
Effekt-Feld statt einer Liste.
Entschieden von Isor.

## 2026-12-27 — Stapelgrenze: Haken plus Zahl im Effekt-Steckbrief

Was: Die `StatusEffectDefinition` behält den Haken „stapelbar" und
bekommt dazu eine Höchstzahl (`_maxStacks`). Nach außen gibt es eine
Zahl `MaxStacks`: ohne Haken 1. Ist die Grenze erreicht, weicht der
älteste Effekt derselben Art dem neuen. Schärft die Stack-Regel vom
2026-12-13.
Warum: Stapelbar ohne Grenze verlangsamt ein Monster immer weiter bis
zum Stillstand.
Verworfen: nur die Zahl ohne Haken · stapeln ohne Grenze.
Entschieden von Isor.

## 2026-12-27 — Monster-Zustand als Enum

Was: Das Monster führt `MonsterState` (`Alive`, `Gone`) statt eines
bool. Alles, was das Monster verändert, prüft zuerst auf `Alive`;
`Die` und `ReachGoal` setzen `Gone` als erste Zeile. Benannte Naht:
`Dying` für die Sterbe-Animation. Animationen führt Unitys Animator,
die Anzeige von Effekten wird aus Zustand und Effekt-Liste abgeleitet
und bekommt keinen eigenen Zustand.
Warum: Befund B1 des Gutachtens (Treffer und Effekte auf ein Monster,
das im selben Frame schon weg ist). Ein Enum wächst mit, ein zweiter
bool nicht.
Verworfen: bool-Flag · eine volle Zustandsmaschine mit eigenen Klassen
(für ein Monster ohne eigene Entscheidungen zu groß).
Entschieden von Isor.

## 2026-12-27 — Rollback: Turm weicht mit Erstattung, früher Rückfallpunkt

Was: Steht beim Rollback ein Turm auf einer Zelle des gemerkten Wegs,
wird er abgerissen und zu 70 % erstattet, dann kommt die Kachel
zurück. Abriss durch den Spieler und Rollback teilen sich einen Weg
(`TowerNetMessenger.RemoveTowerWithRefund`). Der erste Rückfallpunkt
wird vor der ersten Kachel-Änderung eines Gebiets gemerkt, nicht erst
beim ersten Wellenstart. Schließt die benannte Lücke aus P-B6b.
Warum: Befund B2 des Gutachtens, und Isors Fund im Spiel: Vor der
ersten Welle zerstörte Start-Kacheln kamen nicht zurück.
Verworfen: 100 % Erstattung (Isor erwog es, dann 70 % wie beim
eigenen Abriss) · Turm stehen lassen und Weg drumherum.
Offen für den Tester-Fragebogen: Wirkt der Rollback fair?
Entschieden von Isor.

## 2026-12-27 — Turm-Abriss per Einzelklick, Markierung am Turm, Vorschau im Steckbrief

Was: Das Abriss-Werkzeug entfernt Türme mit einem Klick je Turm, ohne
Fegen. Der Turm unter der Maus färbt sich selbst
(`TowerBase.SetDemolishMark`, MaterialPropertyBlock). Beim Platzieren
zeigt das Werkzeug ein Vorschau-Prefab, das als Feld in der
`TowerDefinition` steht. `TileGhost` heißt `BuildGhost` und dient
Kacheln wie Türmen.
Warum: Fegen über Türme ist zu riskant, sie kosten Gold (Isor). Ein
Feld im Steckbrief braucht keinen switch je Turmtyp. Der stehende
Turm ist seine eigene Abriss-Vorschau.
Verworfen: Laufzeit-Kopie des Turms mit getauschtem Material · Prefab
je Turm über switch-case · Geisterbild über dem stehenden Turm.
Für die Optik-Phase: Hervorheben statt Einfärben, Auflöse-Effekt
(`ROADMAP.md` → P-O3).
Entschieden von Isor.

## 2026-12-27 — KI-Spielwiese: zweites Repo, Isor als Direktor

Was: Pathmakers TD bekommt eine Kopie als eigenes Repo
(`Kern/PFADE.md` → `PROJEKT_PATHMAKERS_KI`), abgezweigt vom Stand
Update V 0.0021, Unity-Projekt `PathmakersTD-KI`. Dort schreibt die KI
den ganzen Code, Isor gibt nur die Richtung vor. Das echte Repo bleibt
Isors eigene Arbeit und ist die Abgabe. Die Kopie ist die Spielwiese:
Ideen schnell ansehen, dann entscheiden, was im echten Projekt gebaut
wird. Sie bekommt ein eigenes privates GitHub-Repo, ist im Namen und
in der README als KI-Arbeit gekennzeichnet und zählt ihre Commits
selbst („Update KI V …").
Warum: Isor will sehen, wie weit Entwicklung mit KI trägt, und
schnelle Ergebnisse als Entscheidungshilfe für die echte Version
haben.
Verworfen: ein einzelnes Feature in zwei Branches vergleichen
(Vorschlag aus dem Gespräch; Isor will das ganze Spiel als zweites
Projekt).
Offen: Darf Code aus der Kopie ins echte Repo wandern, und wenn ja,
wie wird er dort deklariert? Vorschlag aus dem Gespräch, noch nicht
entschieden: nur als Vorlage, nie direkt kopieren; die Alpha im
echten Projekt hat Vorrang.
Entschieden von Isor.

## 2026-12-27 — KI-Spielwiese: Unity 6.7 LTS und MCP for Unity

Was: Die Kopie läuft auf Unity 6.7 LTS (6000.7.1f1), das Original
bleibt auf 6000.3.26f1. Als Schnittstelle zwischen KI und Editor dient
„MCP for Unity" von Coplay, fest auf Version 10.4.0, eingetragen nur
in der Paketliste der Kopie.
Warum: Isor will in der Spielwiese die neueste Unity-Version, die es
gibt. MCP for Unity ist frei (MIT-Lizenz) und kostet nichts; Unitys
eigener MCP ist noch Beta und verlangt ein Trial oder Abo der
Unity-AI-Tools mit unklaren Folgekosten.
Verworfen: Unitys eigener MCP im AI-Assistant-Paket · 6000.5.2f1
(schon installiert, aber kein LTS) · 6000.3.26f1 wie das Original.
Folge: Der Versionswechsel hat die Pakete der Kopie mitgezogen, unter
anderem Netcode for GameObjects von 2.13 auf 3.2 und das Input System.
Szenen und Prefabs aus der Kopie lassen sich nicht mehr 1:1 ins
Original tragen, Skripte nur, soweit sie keine neuen Schnittstellen
nutzen.
Entschieden von Isor.

## 2026-12-27 — KI-Spielwiese: UI-Zielbild Gilden-Brett

Was: Das HUD soll aussehen, als stamme es aus der Abenteurergilde der
Spielwelt. Zielbild ist Isors Referenz „Tavern Bounty Board" (im
Datenbaum unter
`01_Uni\Semester_3\Arbeitsdateien\Pathmakers_UI_Stilvorlagen\`,
Datei `Referenz_14_ZIELBILD_…`): dunkles Holz mit Eisenecken,
eingerissenes Pergament mit Nägeln, Zahlen in dunklen Feldern,
goldener Plus-Knopf, grüner Knopf mit Goldrand, Serifenschrift.
Daraus die Hausregel der Probe: **Holz für alles, was dauerhaft da
ist** (Leisten oben, Spielerprofil im Holzrahmen, große Uhr, Brett
unten), **Papier für alles, was man anklickt oder liest**
(Werkzeug-Zettel auf dem Brett, Phasen-Zettel unter der Uhr, der nur
die Schrift wechselt, Info-Aushang). Der gewählte Zettel ragt aus dem
Brett, hängt gerade und leuchtet. Das Gold-Symbol ist die Rosie Coin
aus dem Twitch-Overlay. Das Holz kommt aus der vorhandenen
Planken-Textur der Asset-Bibliothek, braun eingefärbt.
Die Welt selbst bleibt beim hellen stilisierten Anime-Look des GDD;
„Genshin" meinte die Welt, nie deren Oberfläche.
Warum: Isor hat den Look nicht beschreiben können und erst an eigenen
Referenzbildern festgemacht. Was vorher flach und sauber aussah, hat
er durchgehend abgelehnt; Stofflichkeit und Tiefe waren jedes Mal das
Bessere.
Verworfen: flache Cartoon-Tafeln · Low-Poly-Facetten als Oberfläche ·
feine Goldlinien auf Glas · Symbole als kleine Szenen · schwere
Holzrahmen mit Goldnieten aus ChatGPT · blasses flaches Pergament ·
glattes gelboranges Holz („Käse", „Tom und Jerry") · gelbliches Papier
· rotes Wachssiegel als Auswahl-Zeichen · Holzknopf · Papierfetzen für
Spielername und Runde · schwarze Nagelköpfe.
Offen: Isors Urteil zur letzten Probe (`HUD_look_gilde_probe5.png`
unter `Docs\Reference\` der Kopie) · Einbau in Unity · die Turm-Panels
· eine freie Serifenschrift (die Proben nutzen eine Windows-Schrift,
die nicht ins Spiel darf) · ob die Symbole mit dunkler Linie bleiben ·
Grün oder Blau für den Knopf (Rot-Grün-Schwäche).
Entschieden von Isor.

## 2026-12-28 — Sieg und Niederlage: MatchReferee, Feld-Abbau, Platzierung

Was: Die Spielregel (wer ist draußen, wer hat gewonnen, läuft die
Partie noch) bekommt einen eigenen Besitzer auf dem Host, Arbeitsname
`MatchReferee`. Die `LivesBoard` meldet ihm die Null, den Platz-Zustand
schreibt weiter nur `MatchSetup`.
**Ausscheiden:** Null Leben setzt den Platz auf `Eliminated`. Ein
aktiver Spieler, der die Partie verlässt, soll genauso behandelt
werden; einen eigenen Wert für „gegangen" gibt es nicht. **Noch nicht
entschieden ist der Verbindungsverlust:** Isors Ja dazu fiel, ohne
dass der Beschluss „2026-10-29 — Verbindungsverlust: Gebiet friert
ein" auf dem Tisch lag (Claude hatte ihn nicht gelesen). Dort bleibt
der Platz `Active` und das Gebiet stehen, als Vorsorge für den Rejoin.
Welcher Beschluss gilt, entscheidet Isor vor der Station „Verlassen
und Verbindungsverlust".
**Folgen des Ausscheidens:** Das Feld wird abgebaut (Kacheln, Türme,
Figur). Monster auf seinem Feld despawnen ohne Kopfgeld und ohne
Statistik. Die laufende Kolonne auf sein Feld stoppt, ihr noch nicht
gespawnter Rest wird bei der `GameClock` abgemeldet. Seine Sends für
die nächste Welle verfallen; neue Bau- und Sende-Anfragen lehnt der
Host ab. Monster, die er in der laufenden Welle schon losgeschickt
hat, laufen beim Nachbarn normal weiter. Der Ausgeschiedene sieht
weiter alles und behält das Ingame-Menü.
**Platzierung:** Platz = Zahl der Aktiven nach dem Ausscheiden plus
eins. Der Host hält Platz und Runde des Ausscheidens fest.
**Partie-Ende:** Nach jedem Ausscheiden werden die aktiven Plätze
gezählt. Im Mehrspieler endet die Partie bei einem Aktiven, er
gewinnt; im Solo bei null. Es ist dieselbe Regel, nur die Schwelle
hängt an der Startgröße. Läuft die Partie weiter, bekommt der
Verlierer ein Popup (Keep watching oder Exit). Endet sie, wechseln
alle ohne Popup direkt in die Endszene.
**Endszene:** Sie zeigt „Gewonnen" und die Plätze. Wer früh per Exit
geht, sieht die Werte der anderen zum Zeitpunkt seines Gehens und
statt eines Platzes „noch im Spiel".
**Rundenzähler:** Die `GameClock` bekommt einen Rundenzähler als
Brett-Wert; er steigt bei jedem Wellenstart, auch bei leerer Welle.
Die Solo-Endszene zeigt die erreichte Runde, im Mehrspieler stehen die
Endrunde und je Ausgeschiedenem seine Runde.
**Technik des Endes:** Das Partie-Ende ist ein Brett-Zustand am
`MatchReferee`. Jeder Rechner reagiert in fester Folge: Schnappschuss,
Netz trennen, Endszene laden. Der Host trennt zuletzt.
Warum: Die Regel hat eine eigene Aufgabe und soll einen Ort haben
(Isor); Bretter und Uhr bleiben, wie sie sind. Der Abbau macht sofort
sichtbar, wer draußen ist. Die `GameClock` zählt die ganze Welle schon
beim Wellenstart: Bei 10 gemeldeten und 4 gespawnten Monstern bliebe
der Zähler ohne Abmeldung auf 6 stehen, und die Kampfphase endete für
niemanden. Ein Platz, der nach einem Abgang auf `Active` bliebe,
würde das Partie-Ende blockieren. Der Schnappschuss liest die Bretter,
und die verschwinden bei den Gästen, sobald der Host trennt.
Verworfen: die Regel in der `LivesBoard` oder in der `GameClock` · ein
großer GameManager für alles · nur die laufenden Monster entfernen ·
ein Sieg-Moment in der Spielwelt vor dem Szenenwechsel (seine Stelle
läge zwischen Partie-Ende und Szenenwechsel, ohne Umbau nachrüstbar).
Merkposten von Isor: die Endwerte der anderen für Früh-Gegangene
nachtragen. Dafür müsste der Spieler bis zum Partie-Ende verbunden
bleiben, das wäre ein Umbau am Exit-Weg.
Offen: wie die `LivesBoard` dem `MatchReferee` Bescheid gibt · wie die
Monster eines Feldes gefunden werden (heute führt niemand eine Liste
je Feld) · die Runde im HUD (Schritt 7). Der Abgang des Hosts bleibt
die bekannte Kante vom 2026-12-04 (Gutachten, Befund B7).
Entschieden von Isor. Die Abmeldung der Kolonne, das Verlassen als
Ausscheiden und die Technik des Endes sind Claudes Vorschläge, von
Isor bestätigt.

## 2026-12-28 — MatchReferee: Ereignis statt Nachsehen, gezählt wird vom Brett

Was: Die `LivesBoard` bekommt das Ereignis `LivesChanged`, das die
Feld-Nummer trägt, gebaut nach dem Muster von `RowChanged` im
`ResourceBoard`. Der `MatchReferee` hört zu, liest die Leben selbst
und lässt bei null den Platz über `MatchSetup.TryEliminateSeat`
ausscheiden. Wie viele Plätze aktiv sind und wie viele gestartet,
zählt er jedes Mal über `MatchSetup.CountSeats` vom Brett (gestartet =
Active plus Eliminated). Selbst merkt er nur, was sonst niemand weiß:
Platz je Feld, Runde des Ausscheidens je Feld und den Zustand der
Partie, alle als Brett-Werte. Die Platz-Zählung beginnt bei der
Konstante `FIRST_PLACE`.
Warum: Mit dem Ereignis muss das Leben-Brett die Spielregel nicht
kennen, und das Leben-HUD braucht dasselbe Ereignis (Isor). Ein
eigener Zähler im Referee wäre eine zweite Wahrheit neben dem Brett
(Beschluss vom 2026-11-08).
Verworfen: in `Update` durchgehend auslesen (Isors erster Gedanke, von
ihm selbst verworfen) · direkter Aufruf des Referee aus der
`LivesBoard` · eigener Zähler der Aktiven im Referee (Isors
Vorschlag).
Offen, von Isor vertagt: ein Rig-Objekt je Spielfeld vor dem
Feld-Abbau (Gutachten, Befund B3).
Entschieden von Isor.

## 2026-12-28 — Ergebnis-Brett im MatchReferee: Struct-Zeile, Schwelle, Sieger-Zeile

Was: Platz und Runde je Feld liegen als eigenes Brett im
`MatchReferee`: eine `NetworkList` mit der Struct-Zeile `SeatResult`
(Platz, Runde), eine Zeile je Spieler, Index = `rigId - 1`. Solange ein
Feld spielt, steht der Platz auf `NOT_PLACED` (0) und die Runde auf 0.
Die Runde kommt beim Ausscheiden aus `GameClock.GetRoundNumber`. Der
Zustand der Partie ist das Enum `MatchState` (Running, Finished) als
synchronisierter Wert am Referee. Die Schwelle rechnet `GetEndSeats`
aus der Zahl der gestarteten Plätze: Im Solo endet die Partie bei 0
Aktiven, im Mehrspieler bei 1. Beim Partie-Ende bekommt der letzte
Aktive eine eigene Zeile mit Platz 1 und der Endrunde. Das Schreiben
einer Zeile und die Schwelle sind eigene Hilfsmethoden
(`WriteSeatResult`, `GetEndSeats`).
Warum: Platz und Runde gehören zur Spielregel, also zum Referee
(Beschluss vom selben Tag). Die Struct-Zeile folgt dem Muster des
`ResourceBoard`: Zwei Werte, die zusammengehören, reisen als eine
Zeile mit einer Meldung. Mit der Sieger-Zeile liest die Endszene alle
Plätze aus einer Quelle. Die Hilfsmethoden kamen auf Isors
Beobachtung, dass `HandleLivesChanged` und `CheckMatchEnd` zu viel auf
einmal taten; der Schreib-Block wäre mit der Sieger-Zeile zweimal
entstanden.
Verworfen: zwei Felder in der `ResourceRow` des `ResourceBoard` (Isors
erster Vorschlag: Wirtschaft und Ergebnis lägen in einer Zeile, und der
Tropf meldet in einer 3-Minuten-Runde mit vier Spielern 72
Zeilen-Änderungen, bei denen sich am Ergebnis nichts ändert) · zwei
einfache Zahlenlisten im Referee (zwei Schreibvorgänge und zwei
Meldungen je Ausscheiden) · direkt in den `MatchSnapshot` schreiben
(liegt auf jedem Rechner einzeln, und `Capture` leert die Liste) · eine
Datenbank oder ein Sammelobjekt je Spieler (Isors Frage: Die Sicht je
Spieler entsteht am Ende im Schnappschuss, während der Partie hat jeder
Wert einen Besitzer).
Offen: Der Mehrspieler-Test kommt auf Isors Ansage ganz am Schluss,
wenn alle Stationen stehen (Liste in der ROADMAP). Isors Merkposten:
Hat der Referee zu viele Aufgaben?
Entschieden von Isor: der Ort des Bretts, die Hilfsmethoden, der Test
am Schluss. Startwert, Quelle der Runde und Sieger-Zeile sind Claudes
Vorschläge, von Isor nicht beanstandet und mitgebaut.

## 2026-12-28 — Partie-Ende auf jedem Rechner: MatchExit, Ereignis, der Host geht zuletzt

Was: Die Verlassen-Routine (Bühne räumen, Schnappschuss, Netz trennen,
Endszene laden) gehört der neuen Klasse `MatchExit` am
GameNetwork-Objekt. Der Quit-Knopf des Ingame-Menüs ruft sie nur noch
auf; weil das Menü im Prefab `P_HUD` liegt, sucht es `MatchExit` beim
Klick in der Szene. Der `MatchReferee` meldet das Ereignis
`MatchFinished`, sobald der Partie-Zustand auf Finished wechselt, auf
jedem Rechner. `MatchExit` hört zu, merkt das Verlassen nur vor und
führt es im nächsten `Update` aus. Gäste gehen sofort. Der Host wartet,
bis kein Gast mehr verbunden ist, höchstens aber 3 Sekunden; die Zeit
ist ein Inspector-Wert (`_hostWaitSeconds`).
Der Schnappschuss nimmt jetzt jeden gespielten Platz auf (nur leere
Plätze fallen weg) samt Platz und Runde vom Brett des Referees. Die
Endszene zeigt je Zeile Platz und Runde, bei einem Platz ohne Ergebnis
„still playing".
Berührt: „2026-12-04 — P4-Design-Runde: Ingame-Menü, Quit über die
Endszene" (die Folge Schnappschuss, Netz trennen, Endszene bleibt, ihr
Ort wechselt vom Menü zu `MatchExit`) und „2026-12-05 —
Endszenen-Tafel V1" (weiter ein Textfeld, die Zeile ist länger).
Warum: Quit und Partie-Ende brauchen dieselben Schritte, die Routine
soll einen Besitzer haben (Isor fragte, warum der Schnappschuss im
Menü-Panel saß). Trennt der Host sofort, verschwinden bei den Gästen
die Bretter vor ihrem Schnappschuss. Das Ereignis kommt mitten aus der
Netz-Verarbeitung, dort wird nicht getrennt; ein Update später sind
außerdem alle Brett-Werte desselben Moments angekommen.
Verworfen: Der Referee ruft die Quit-Methode des Menü-Panels (die
Regel müsste ein UI-Panel kennen) · die Zeilen an eine zweite Stelle
kopieren · eine feste Wartezeit des Hosts ohne Blick auf die Gäste ·
5 Sekunden Obergrenze (Claudes Zahl, Isor setzte 3).
Offen: `MatchExit` hängt erst in der GameWorld, in der Testarea fehlt
es noch (dort schreibt der Quit-Knopf bis dahin einen Fehler). Von der
Endszene fehlen die Überschrift „Gewonnen", die Sortierung nach Platz
und die Endrunde als eigene Zeile.
Entschieden von Isor: die Warte-Regel des Hosts samt den 3 Sekunden
und dem Inspector-Wert. Eigene Klasse, Ereignis, Vormerken im Update,
Ort am GameNetwork-Objekt und die Suche aus dem Menü sind Claudes
Vorschläge, von Isor je Block mit Go bestätigt.

## 2026-12-29 — Verbindungsverlust zählt als Ausscheiden, Rejoin wird ein späteres Feature

Was: Verliert ein Spieler mitten in der Partie die Verbindung, scheidet
er aus: Platz auf `Eliminated`, Feld-Abbau wie bei null Leben, kein
Wiedereinstieg. Der Rejoin ist ein späteres, eigenes Feature. Gebaut
wird so, dass es sich anknüpfen lässt („modular", Isor).
Löst ab: „2026-10-29 — Verbindungsverlust: Gebiet friert ein, Rejoin
als vorbereitete Erweiterung". Schließt die offene Stelle aus
„2026-12-28 — Sieg und Niederlage".
Warum: Bleibt der Platz nach einem Abgang aktiv, zählt der
`MatchReferee` ihn weiter mit. Beispiel mit drei Spielern: Spieler 2
fliegt mit 14 Leben raus, niemand sendet mehr auf ihn, Spieler 3
scheidet aus, es bleiben zwei Aktive und die Partie endet nie. Auf dem
Host hört heute in der GameWorld niemand auf einen Abgang. Die
Rejoin-Vorsorge vom 29.10. trägt außerdem weniger als damals
angenommen: Kacheln und Türme leben nur als Ereignisse, ein Rückkehrer
hätte Bretter, aber leere Felder (Gutachten, Befund B8).
Verworfen: Einfrieren behalten (bräuchte einen dritten Platz-Zustand,
den der Beschluss vom 28.12. nicht wollte) · Einfrieren mit Frist
(nur mit gebautem Rejoin sinnvoll).
Rohmaterial für die spätere Rejoin-Runde (Isor, im Gespräch): eine
Abstimmung der Verbliebenen „warten oder kicken" mit Wartezeit, danach
Ausscheiden · oder der Abwesende fällt aus dem Sende-Ring, sein Income
läuft weiter, bei der Rückkehr wird der Ring neu gezogen. Offene Sorge
dabei: Er käme mit sehr viel Income zurück.
Entschieden von Isor. Claudes Vorschlag zur Umsetzung, von Isor nicht
ausdrücklich bestätigt: Der Host meldet nur „Platz X hat keinen
Spieler mehr", und genau eine Methode im `MatchReferee` entscheidet,
was dann passiert. Dort hängt später die Abstimmung oder der Rejoin.

## 2026-12-29 — Rig-Objekt: schmal zuerst, vor dem Feld-Abbau

Was: Vor dem Feld-Abbau entsteht eine Komponente `Rig` an der Wurzel
jedes Feldes. Sie hält die Szenen-Verweise (Grid, View, Wegprüfung,
Routenplaner, Spawnpunkt), `MatchSetup` hält die Rig-Liste. Die drei
Dinge, die der Abbau neu braucht (Monster auf dem Feld, laufende
Kolonne, Figur), wohnen von Anfang an am Rig. Türme, Send-Pool und der
letzte gute Weg bleiben vorerst in ihren Klassen; ihr Umzug ist die
benannte spätere Stufe (der breite Weg). Im selben Zug wird `gameId`
in `LivesBoard` und `ResourceBoard` zu `rigId`.
Warum: Gezählt am Code: 7 Inspector-Listen in 5 Klassen, die
Wegprüfung dreimal eingetragen. Ohne Rig kämen mit dem Abbau drei
weitere Listen je Feld dazu. Isors Zielbild, dass sich das Feld später
in Partikel auflöst, braucht auf jedem Rechner die Antwort auf „was
gehört zu Feld 3". Performance ist kein Grund, bei vier Feldern macht
es keinen Unterschied.
Verworfen: Abbau auf dem heutigen Stand · der breite Weg sofort (fasst
den Netzcode von Türmen und Sends an).
Gutachten: Befund B3.
Entschieden von Isor, auf Claudes Vorschlag.

## 2026-12-29 — StatsBoard: eine Klasse führt Buch, der Schnappschuss bündelt

Was: Neue Klasse `StatsBoard` am GameNetwork-Objekt. Sie zählt je Feld
sechs Dinge: Monster getötet, gesendet, durchgelassen, Gold verdient,
Türme gebaut, Kacheln gelegt. Nur der Server schreibt; die Zeilen
liegen in einer Netz-Liste (`StatsRow`), damit jeder Gast vor dem
Trennen seinen eigenen Schnappschuss machen kann. Der `MatchSnapshot`
holt am Partie-Ende die Momentwerte von den Brettern und die Zähler
vom `StatsBoard` und ist das eine Paket für die Endszene. Speichern
und Laden bekommt später ein eigenes Datenpaket, das am Rig ansetzt.
Die Systeme erreichen das Board über ein Inspector-Feld, das Monster
bekommt es über `InitializeMonster` gereicht.
Endszene: Überschrift „Game Results", darunter eine Tabelle, Platz 1
oben, eine Zeile je Spieler. Bewusst simpel; das Aussehen kommt in die
UI-Design-Runde. Die Testarea ruht: Gearbeitet wird nur in MainMenu,
GameWorld und Endszene, das Gym wird bei Bedarf später mit KI
nachgezogen.
Warum: Der Schnappschuss hielt nur Momentwerte, nichts zählte über die
Partie. Isor wollte nichts doppelt bauen: eine Quelle, ein Paket.
Gezählt wird an den Quellen: Gold nicht in `AddGold` (die Methode
zahlt auch die Abriss-Erstattung aus), Kacheln nicht in der Durchsage
(der Rollback legt darüber zurück).
Verworfen: die Zähler in `ResourceBoard` oder `LivesBoard` · eine
dritte Klasse zwischen Statistik und Schnappschuss · der Schnappschuss
als Grundlage des Speichersystems (ein Spielstand braucht den ganzen
Zustand, nicht die Zusammenfassung) · ein statischer Zeiger
`StatsBoard.Instance` (Gutachten, Befund B10).
Entschieden von Isor: die Klasse, die sechs Zähler, der Bau in
Schritt 3, „Game Results" als Tabelle, die Testarea. Name, Netz-Liste,
die Zählstellen und das Inspector-Feld sind Claudes Vorschläge; den
Weg über das Inspector-Feld hat Isor bestätigt, die Details von
Endrunde, „playing"-Zeilen und Spielername noch nicht.

## 2026-12-29 — Endszene: Endrunde als ein Wert, sortiert wird im Schnappschuss

Was: Der `MatchSnapshot` hält die Endrunde als einen Wert für die
ganze Partie (`FinalRound`), geholt aus der `GameClock`. Die sechs
Zähler liegen flach im `PlayerResult`. `Capture` sortiert am Ende
selbst nach Platz, Platz 1 oben. Wer beim Schnappschuss noch keinen
Platz hat, steht unten und zeigt „still playing". Die Zeile der
Endszene: Platz, Name, dann die Werte. Die Überschrift kommt aus der
Szene, der Text darunter beginnt mit „Round N".
Warum: Die Runde je Feld steht schon im Ergebnis-Brett, eine zweite
Stelle wäre doppelt. Sortiert wird dort, wo die Liste entsteht, dann
muss keine Anzeige es wiederholen.
Verworfen: die Runde im `StatsBoard` mitführen (Isors erster Gedanke,
von ihm selbst verworfen) · Sortieren in der Endszene.
Offen: der Profilname des Spielers im Schnappschuss (er liegt als
`LobbyPlayer.PlayerName` vor) · die echte Tabelle mit einem Feld je
Wert.
Entschieden von Isor: Endrunde als ein Wert, die Zähler im
`PlayerResult`, die Reihenfolge der Zeile, „still playing". Der Ort
der Sortierung ist Claudes Wahl auf Isors „sag du, wie wir es
machen".

## 2026-12-29 — Popup für den Verlierer: eigene Klasse, und nur noch eine HUD

Was: Neue Klasse `DefeatPanelUI`. `MatchSetup` meldet Sitz-Änderungen
über das Ereignis `SeatStateChanged`; das Panel zeigt sich einen Frame
später, wenn der eigene Sitz ausgeschieden ist und die Partie
weiterläuft. Texte: „Defeated", „Keep Watching", „Quit Game". Das
Panel nimmt die Bühne, sperrt aber nichts: Der Ausgeschiedene behält
die Kamera. Es liegt in der Szene unter `HUD`.
Dazu Isors Ansage zur Oberfläche: Es gibt nur noch eine HUD. Die
Anzeigen für Gold, Diamanten, Kacheln, Income, Phase und Runde werden
neu gebaut; die alten sind im Prefab abgeschaltet, nicht gelöscht.
Folge: Bis die neuen Anzeigen stehen, fehlt auch der Knopf zum
Kachel-Kauf.
Warum: Das Ingame-Menü hat eine andere Aufgabe und einen anderen
Auslöser. Das Ereignis am `MatchSetup` folgt dem Muster der
`LivesBoard`.
Verworfen: das Ingame-Menü um einen Niederlage-Zustand erweitern.
Entschieden von Isor: Panel an der Stelle des Ingame-Menüs mit zwei
Knöpfen, die eine HUD. Klasse, Ereignis und die zwei Knopf-Texte sind
Claudes Vorschläge.

## 2026-12-29 — Rig gebaut: Komponente am Feld-Prefab, Umzug per Werkzeug

Was: Die Komponente `Rig` sitzt am Wurzelobjekt jeder der vier
Prefab-Instanzen `PathBuildingRig_1` bis `_4` und hält Raster,
Kachel-Ansicht, Weg-Prüfung, Routenplaner und Spawnpunkt. `MatchSetup`
führt die eine Liste und gibt mit `GetRig(rigId)` heraus. Sieben
Einzellisten in fünf Klassen sind weg. Auf dem Host führt das Rig
zusätzlich seine Monster und seine Spielfigur. Die Umrechnung von
Rig-Nummer auf Listenplatz steht nur noch in `GetRig`.
Der Umzug lief über ein Einmal-Werkzeug, das die alten Listen las und
die Rigs füllte. Die Komponente ist ein Zusatz an den Instanzen in der
Szene, nicht im Prefab.
Bekannte Kanten: Die Testarea hat keine Rigs und läuft so nicht mehr;
sie ruht. `SendBuilding` trägt weiter das Inspector-Feld `_gameId`,
die Umbenennung dort ist ein eigener Punkt, weil sonst die Werte im
Inspector verloren gehen.
Warum: Beschluss „Rig-Objekt: schmal zuerst" vom selben Tag.
Entschieden von Isor (Go), Bauweise und Werkzeug von Claude.

## 2026-12-29 — Feld-Abbau und Abgang: sechs Stationen, ein Weg zum Ausscheiden

Was: Scheidet ein Sitz aus, läuft im `MatchReferee` eine Methode
`EliminateSeat`: Sitz-Zustand, Platz und Runde, Abbau, Prüfung auf
Partie-Ende. Zwei Auslöser rufen sie: null Leben und ein Client, der
die Verbindung trennt. Der Abbau (`TearDownRig`) in fester Folge:
Einzahlungen für die nächste Welle verfallen · Monster auf dem Feld
verschwinden ohne Kopfgeld, Lebensabzug und Statistik · Türme weg ·
Kacheln weg · Figur weg. Danach steht im Code die benannte Stelle für
den späteren Auflöse-Effekt. Der Abbau läuft immer, auch wenn das
Ausscheiden die Partie beendet. Ein Türsteher in den drei
Anfrage-Methoden (Kachel, Turm, Senden) lehnt Anfragen eines
ausgeschiedenen Sitzes ab.
Einzelheiten: Kein Rückgeld für Türme und Kacheln. Gesperrte Zellen
bleiben stehen. Der Rollback beim Wellenstart überspringt
ausgeschiedene Felder, sonst kämen die Kacheln zurück. Nach dem
Partie-Ende zählt ein Abgang nicht mehr, sonst verlöre der Sieger
seinen Platz, wenn die Gäste gehen. Geht der Host, wird nichts
gewertet.
**Abweichung vom Beschluss vom selben Tag:** Dort sollte die laufende
Kolonne am Rig wohnen. Gebaut ist: Die Kolonne prüft vor jedem Spawn
selbst, ob ihr Zielfeld noch aktiv ist, und meldet ihren Rest bei der
`GameClock` ab. Sie merkt das Ausscheiden so nach höchstens einem
Takt.
Warum: Die Uhr muss von jedem Monster erfahren, das nicht mehr kommt,
sonst endet die Kampfphase nie. Rückgeld würde das Konto in der
Endszene nachträglich erhöhen. Die selbst prüfende Kolonne braucht
keine Liste laufender Kolonnen und niemanden, der sie anhält.
Verworfen: die Kolonne am Rig führen · Rückgeld beim Abbau · Abbau
nur, wenn die Partie weiterläuft.
Offen: Beim Abbau verschwindet auch die gerade Startreihe, gesperrt
sind nur ihre Enden. Ob sie stehen bleiben soll, hat Isor noch nicht
entschieden. Der Host-Abgang mitten in der Partie bleibt die bekannte
Kante.
Entschieden von Isor: je Station ein Go, bei der Kolonne „mach das,
was besser ist". Rückgeld, Reihenfolge, die Sicherungen und die
Rollback-Ausnahme sind Claudes Vorschläge.

## 2026-12-30 — HUD-Gerüst: Zonen, Panels, Overlays mit eigenem Unter-Canvas

Was: Die HUD im `P_HUD`-Prefab bekommt ein festes Gerüst unter
`NeueHUD`: vier Zonen (`Zone_TopLeft`, `Zone_TopCenter`,
`Zone_TopRight`, `Zone_Bottom`) nach der GDD-Skizze, dazu `Panels`
und `Overlays`. Jede Zone und jedes Panel trägt einen eigenen
Unter-Canvas samt `GraphicRaycaster` und hängt an seiner
Bildschirmkante. Hausregeln dazu: ein HUD-Teil ist ein Skript auf
seinem eigenen Objekt, und ein Skript kennt nur die Elemente, die es
befüllt (Texte, Bilder, Knöpfe), nicht die Anordnung. Gebaut hat das
Gerüst ein Einmal-Werkzeug von Claude; es bleibt nicht im Projekt.
Warum: Isor will viele HUD-Teile nachrüsten und später frei gestalten
können, ohne Code anzufassen. Der Unter-Canvas begrenzt den Neuaufbau
auf den Teil, der sich ändert (Sub-Canvas).
Verworfen: erst das Sende-Panel fertig bauen und die HUD später
ordnen · alles auf einem Canvas lassen.
Offen: `TileInfoPanelUI`, `SendBuildingPanelUI` und `GameClockUI`
sitzen noch auf der Wurzel von `P_HUD`. Zonen und Panels als eigene
Prefabs sind benannt, nicht gebaut.
Entschieden von Isor: Gerüst vor dem Sende-Panel, Aufteilung nach der
Skizze, Platzhalter statt Icons, Bau durch Claude. Unter-Canvas und
die zwei Hausregeln sind Claudes Vorschläge.

## 2026-12-30 — Sende-Panel: Karten aus dem Katalog, Hover zeigt, Klick sendet

Was: Das Sende-Panel wird vollständig gebaut. Die 16 Karten entstehen
zur Laufzeit aus dem Katalog des `MonsterSpawner`: ein Karten-Prefab
(`SendMonsterCard` mit `SendMonsterCardUI`), das Panel erzeugt je
Katalog-Eintrag eine Kopie und gibt ihr in `Setup` die Typ-Nummer und
das Datenblatt. Die Karte merkt sich das Datenblatt und liest den
Preis dort ab, eine eigene Gold-Zahl hat sie nicht. Verhalten: Maus
über einer Karte zeigt Bild, Name, Text und Werte dieses Monsters in
der Infobox · ohne Hover stehen dort Standardtext und Bild des
Sendegebäudes · Klick auf die Karte sendet eines · Klick neben das
Panel oder auf X schließt, sonst öffnet sich nichts · fehlt das Gold,
ist die Karte ausgegraut (nur Anzeige, der Host prüft ohnehin) ·
Vorrat je Typ mit Nachfüllen gehört dazu. Dasselbe Monsterbild steht
groß in der Infobox und klein auf der Karte. Alle Karten sehen gleich
aus; Bosse werden über das Datenblatt markiert. Das Panel sitzt
vorerst rechts, Maße beim Bau 850 × 750; die genaue Lage ist offen.
Sechs Etappen: Katalog · Karten mit Preis · Klick sendet ·
Hover-Infobox · Ausgrauen · Vorrat.
Warum: Ein Prefab und eine Schleife statt 16 von Hand verdrahteter
Knöpfe; ein neuer Typ im Katalog erscheint ohne weiteren Handgriff.
Der Preis hat eine Quelle.
Verworfen: 16 Karten von Hand im Editor · Preis als eigenes Feld der
Karte · Münz-Bild als Feld im Skript (es liegt im Prefab) · nur das
Senden bauen und den Rest später.
Offen: Das Datenblatt braucht Name, Beschreibung, Bild und
Boss-Kennzeichen. Bildfläche später vielleicht als Live-Kamera.
Aussehen in einer späteren UI-Session.
Entschieden von Isor: komplett bauen, das Verhalten, Ausgrauen,
gleiche Karten, rechts, die Maße. Karten zur Laufzeit hat er nach
einem Bild im Chat gewählt („lass uns mal automatisch machen"). Der
Zuschnitt der Karte und die Etappen sind Claudes Vorschläge.

## 2026-12-30 — Die Typ-Nummer heißt `monsterTypeId`

Was: Die Nummer eines Monster-Typs im Katalog trägt überall einen
Namen: `monsterTypeId`, als Feld `_monsterTypeId`. Umbenannt in
`MonsterSpawner`, `Monster` und `SendMonsterCardUI`.
Warum: Drei Namen für dieselbe Zahl (`monsterTypeIndex`, `_typeIndex`,
`_catalogId`) waren Isor zu viel: „wir müssen uns für eins
entscheiden".
Verworfen: `monsterId` (klingt nach dem einzelnen Monster, gemeint ist
die Sorte) · `monsterTypeIndex` behalten (Claudes Empfehlung).
Entschieden von Isor.

## 2026-12-30 — Sende-Panel: die Karte meldet den Klick ans Panel

Was: Beim Klick ruft die Karte (`SendMonsterCardUI.SendOnClick`) das
Panel, das sie erzeugt hat (`SendBuildingPanelUI.RequestSendMonster`
mit ihrer `monsterTypeId`); nur das Panel ruft den `MonsterSpawner`.
Das Panel gibt sich der Karte in `Setup` selbst mit (`this`). Die
Aufteilung folgt einem Bild aus der KI-Spielwiese: Leiste mit Titel
und X, darunter Bild links und Infobox rechts, darunter 16 flache
Karten in 4 × 4 (Bildplatz links, Vorrat oben rechts, Preis und Münze
unten rechts). Kronen und die Fußzeile aus dem Bild entfallen.
Warum: Nur eine Stelle kennt den Spawner, die Karten bleiben frei von
Netz-Referenzen (Isor: „nicht so verkettet"). Beim Hover meldet die
Karte später auf demselben Weg.
Verworfen: der Karte den Spawner in `Setup` mitgeben · ein Ereignis
an der Karte, das das Panel abonniert (Observer, C#-`event`): loser
gekoppelt, aber mehr Neues auf einmal · 8 × 2 hochkante Karten
(Claudes erste Empfehlung, von Isor abgelehnt) · der Hinweistext
„Sends to …" im Panel (später vielleicht Tutorial-Tipp im Solospiel).
Offen: Die Aufteilung ist eine Startfassung. Isor ist unsicher, ob sie
bleibt; der Look ist nicht gefunden.
Entschieden von Isor: Meldung übers Panel, die Aufteilung nach dem
Bild, keine Fußzeile, keine Kronen. `this` statt Ereignis ist Claudes
Empfehlung, von Isor übernommen.

## 2026-12-30 — Klick daneben leert nur die Bühne: ein Panel-Blocker für alle

Was: Ist ein Info-Panel offen, schließt ein Klick daneben nur dieses
Panel. Erst der nächste Klick entscheidet, was neu geöffnet wird. Das
gilt für jedes Panel, das von `InfoPanelUI` erbt (Sende-, Tile-,
Turm-Panel). Gebaut als eine unsichtbare, bildschirmfüllende Fläche
`PanelBlocker` (erstes Kind von `Panels`, modaler Blocker): Ihr Knopf
ruft `PanelBlockerUI.OnBlockerClicked`, das die Bühne räumt
(`ActiveUiMode.CloseCurrent`). `InfoPanelUI` schaltet die Fläche in
`ShowPanel` an und in `ExitMode` aus. Die Welt sieht den Klick nicht,
weil `ClickCommandInput` Klicks über UI ignoriert.
Warum: Isor: „Ich will erst, dass die Bühne leer wird", ein Klick
neben das Panel darf nicht gleich das nächste öffnen. Ein Blocker
statt einem je Panel, weil das Verhalten für alle gleich sein soll.
Verworfen: ein Blocker im Sende-Panel allein · ein Container um
Blocker und Panel je Panel · Prüfung in den Klick-Skripten · die
Bühne selbst schaltet den Blocker (er läge dann auch im Bau-Modus
über der Welt, `BuildModeController` steht auf derselben Bühne).
Folge: Bei offenem Panel schließt auch ein Klick auf die Bauleiste
oder eine andere Kachel zuerst nur.
Entschieden von Isor: gilt für alle Panels, Verknüpfung mit der
Bühne. Der Zuschnitt (Fläche unter `Panels`, Schalten in der
Basisklasse) ist Claudes Vorschlag.

## 2026-12-30 — Infobox des Sende-Panels: Icons statt Wörter, ein Skill je Monster

Was: Die Infobox zeigt Bild, Name, Beschreibung und die drei Werte
Health, Cost und Income, jeden als Icon mit Zahl (Herz, Rosie Coin,
Income-Icon), ohne ausgeschriebene Wörter. Die Icons liegen im Prefab,
das Skript füllt nur die Texte. Unten bleibt Platz für eine
Effekt-Zeile: Icon und ein Satz, nur bei Monstern mit Fähigkeit. Icon
und Satz gehören der Fähigkeit (`MonsterSkill`), nicht dem Monster.
Vorerst trägt ein Monster höchstens einen Skill. Die Karte empfängt
den Hover über `IPointerEnterHandler` und `IPointerExitHandler` und
meldet ans Panel, wie beim Klick. Das Boss-Kennzeichen im Datenblatt
entfällt, solange nichts es anzeigt.
Warum: Der Platz ist knapp, Icons lesen sich schneller (Isor). Von der
KI-Spielwiese kommt nur die Aufteilung, Icons und Effekt-Zeile sind
Isors eigener Weg.
Verworfen: Wörter vor den Zahlen · den Effekt in die Beschreibung des
Monsters schreiben (derselbe Text je Monster neu) · Event Trigger im
Inspector statt der Interfaces · der Vorrat in der Infobox (kommt mit
Etappe 6).
Offen: mehrere Skills je Monster (dann Liste und mehrere Icons) · das
Income-Icon, Kandidat Rosie Coin mit Pfeil nach oben, Bedeutung über
die Form, nicht über Grün.
Entschieden von Isor: Icons, Effekt-Zeile, ein Skill, kein
Boss-Kennzeichen. Interfaces und Besitz bei der Fähigkeit sind Claudes
Vorschläge.

## 2026-12-30 — Ausgrauen im Sende-Panel: das Panel hört einmal zu

Was: Die Karte schaltet ihren Button über `interactable` ab, solange
das Gold den Preis nicht deckt. Das Panel merkt sich seine Karten in
einer Liste, hört auf `RowChanged` des `ResourceBoard`, filtert auf
die eigene Rig-Nummer und sagt jeder Karte das Gold. Einmal beim
Start wird ohne Ereignis geprüft.
Warum: Eine Anmeldung statt 16, und die Karte braucht weder das Brett
noch die Rig-Nummer. Der Button meldet sich nur beim Klick, die Karte
muss aber schon vorher grau sein.
Verworfen: jede Karte hört selbst zu · Prüfung erst beim Klick über
das Ereignis des Buttons (Isors erster Entwurf).
Entschieden von Isor: der Schalter am Button als Mittel, das Panel
als Zuhörer (Claudes Empfehlung übernommen).

## 2026-12-30 — Sende-Vorrat: eigenes Brett, flache Liste, gemeinsamer Takt

Was: Der Vorrat je Spieler und Monstertyp lebt im Vorrats-Brett, der
neuen Klasse `SendStockBoard` am `GameNetwork`-Objekt. Eine flache `NetworkList`
hält je Spieler einen Block mit einem Platz je Typ; der Platz ist
(Rig − 1) × Anzahl Typen + Typ, gerechnet an genau einer Stelle
(`GetStockIndex`). Die Typen-Zahl kommt aus dem Katalog des
`MonsterSpawner`. Startwert und Maximum 10 (Inspector). Ein
gemeinsamer Takt gibt jedem Platz unter dem Maximum ein Stück dazu;
Richtwert 5 Sekunden, in der Szene zum Testen 3. Reihenfolge beim
Senden am Host: Vorrat lesen, Gold zahlen, Vorrat abziehen. Die Karte
zeigt die Zahl und graut bei leerem Vorrat nicht aus.
Warum: Ein neuer Typ im Katalog bekommt seinen Vorrat ohne
Code-Änderung. Die Reihenfolge verhindert, dass ein Stück verloren
geht, wenn das Gold fehlt. Kein Ausgrauen bei 0, weil die Karte im
Nachfüll-Takt sonst grau und hell wechselt; die Zahl sagt dasselbe.
Verworfen: eine Zeile je Spieler mit festen Feldern wie im
`ResourceBoard` · eine Liste je Spieler am Spieler-Objekt · eine Uhr
je Platz (genauer, aber bis zu 64 Uhren) · der Vorrat in der Karte
selbst (Isors erster Entwurf; die Karte ist nur Anzeige) ·
Typen-Zahl aus den Karten statt aus dem Katalog.
Offen: ob Bosse langsamer nachfüllen · Ausgrauen bei leerem Vorrat
im Spieltest noch einmal ansehen.
Entschieden von Isor: gemeinsamer Takt, kein Ausgrauen bei leerem
Vorrat, die Namen `GetStockIndex` und `TryTakeFromStock` auf seinen
Einwand. Flache Liste und Reihenfolge sind Claudes Vorschläge, von
Isor übernommen („lass uns einfach machen").

## 2026-12-30 — Alpha-Zuschnitt: Spielwelt komplett, Rest darf Platzhalter sein

Was: Die Alpha trägt die komplette Spielwelt. Vom Code her
funktioniert alles: Modi, Senden, die Mine mit pendelnden
Minenarbeitern, die Kamera. Alle HUD-Teile und Panels stehen auf dem
Stand des Sende-Panels (Aufteilung klar, Funktion da, Look später).
Platzhalter-Assets für alle Monster, alle Türme und die Spielfigur,
dazu Gras und Umgebung. Menü und Endszene müssen nicht fertig sein.
Audio: nur der Code-Anschluss (eine zentrale Audio-Stelle, Aufrufe an
Bau, Klick, Senden, Treffer), echte Dateien Richtung Beta. Die
Tab-Statistik ist Streichkandidat für die Uni, Entscheid am
Beta-Stand. Gearbeitet wird auch am 31.12. und 01.01.
Warum: Nach der Alpha soll nur noch an Gefühl, Optik und Ton
gearbeitet werden („vom Code her ein fertiges Spiel"). Damit liegen
Beta-Inhalte des GDD schon in der Alpha: die Oberfläche, alle
Klassen mit Stufen, Modelle als Platzhalter.
Offen: Das GDD verlangt für die Alpha „erstes Audio-Feedback". Ein
Platzhalter-Ton am Audio-Anschluss würde den Satz erfüllen; Isor hält
das für unwichtig und im Notfall schnell nachgezogen.
Entschieden von Isor.

## 2026-12-30 — Mine: Pendel aus der Host-Uhr, Arbeiter als lokale Figur

Was: Der Host rechnet je Arbeiter mit einer Uhr. Gutgeschrieben wird
beim Ereignis „abgeliefert", also bei Ankunft am Sendegebäude. Die
Figur ist lokale Darstellung, ihre Position kommt aus derselben Uhr
(zeitbasierte Interpolation): kein NetworkObject je Arbeiter, kein
Collider-Trigger. Der Zustand ist ein Enum, aus der Uhr berechnet:
im Bau · läuft zum Sendegebäude · liefert ab · läuft zurück · baut
ab. Der Arbeiter kommt beladen aus der Mine, liefert ab, dreht sofort
um, geht zurück und baut 1 Sekunde ab. In der Mine ist er unsichtbar
(das Sichtbare als Kind-Objekt aus und an, das Skript am
Eltern-Objekt), dazu ein Ton-Aufruf. Tempo fest und für alle gleich.
Die Traglast ist ein Wert für alle Arbeiter, per Upgrade steigerbar.
Start mit 1 Arbeiter, höchstens 6, Kauf in Diamanten; Arbeiter im
Bau zählen zum Maximum. Gekauft wird in eine Warteschlange mit
Ladebalken, einer nach dem anderen. Die Strecke Mine–Sendegebäude
wird einmal passend eingestellt (Beispiel 11 m bei 2 m/s, Umlauf
12 Sekunden: 5,5 s hin, 5,5 s zurück, 1 s abbauen).
Warum: Der Spieler soll die Lieferung sehen und spüren („live"), der
Host bleibt Buchhalter. Die Uhr statt einer Netz-Figur folgt der
Regel „Geschosse sind lokales Theater". Das Maximum und die
Warteschlange verhindern, dass Arbeiter übereinander laufen.
Verworfen: Gutschrift per Timer ohne Bezug zur Figur (Isors erste
Vermutung) · eine Abbau-Animation · Arbeiter mit eigenem Tempo.
Offen: sechs feste Startplätze im Umlauf, Start am nächsten freien
Platz (Claudes Vorschlag, bei 12 s Umlauf alle 2 s; nicht
widersprochen) · `StatsBoard` zählt beim Ereignis „abgeliefert" mit
(Claudes Vorschlag; Isor: Einkommen gehört später in die Statistik).
Entschieden von Isor: Ereignis bei Ankunft, Traglast als gemeinsamer
Wert, Maximum 6, Warteschlange, 1 Sekunde Abbau, unsichtbar in der
Mine, beladen aus der Mine. Die Uhr am Host und der Zustand als Enum
sind Claudes Vorschläge, von Isor übernommen.

## 2026-12-30 — Minen-Panel: Raster 2 × 4, Kacheln nur hier

Was: Aufbau wie das Sende-Panel. Felder: Arbeiter kaufen · Traglast
upgraden · Kachel kaufen · 1 Feld „Coming soon" · 4 neutrale Felder
(abgedunkelter Rahmen ohne Text). Ladebalken und die Zahl „im Bau"
liegen auf dem Feld „Arbeiter kaufen", bei 6 steht „Max". Wertezeile:
Arbeiter „1 / 6", Traglast, Kacheln im Vorrat, mit ▲ beim
Drüberfahren. Preise immer mit Diamant-Symbol. Keine Fußzeile. Kein
„Diamanten je Minute". Kacheln kauft man nur im Minen-Panel.
Warum: „Coming soon" verpflichtet, deshalb nur ein solches Feld. Das
Einkommen je Zeit soll der Spieler selbst merken; als Zahl gehört es
später in die Statistik, sonst wird das Panel zu voll.
Verworfen: „Diamanten je Minute" im Panel (Claudes Einfügung) · ein
Plus-Knopf für Kacheln im HUD (Isors Lösung ist der Mine-Slot in der
Leiste).
Entschieden von Isor.

## 2026-12-30 — Turm-Panel: ein Panel, Ansichten Villager und Klasse

Was: Ein Panel mit den Ansichten Villager und Klasse, der Wechsel
nach dem Ausbilden geschieht ohne Schließen. Die Auskunft steht immer
oben neben dem Bild und wechselt mit dem, worauf die Maus liegt
(Klassen-Karte, Upgrade, Skill-Slot). Werte als Bauteil: Symbol, Zahl
und Platz für den Zuwachs (in der Alpha ein Wort statt des Symbols),
Grundwerte Schaden, Reichweite, Angriffstempo, dazu eine Skill-Zeile
aus dem Skill-Steckbrief. Änderungen zeigt ▲ in Grün für besser und
▼ in kräftigem Rot für schlechter; je Wert steht im Steckbrief,
welche Richtung gut ist. Villager: die Klassen-Karten Warrior 50,
Mage 75, Druid 100, Archer 150 in voller Breite; der Klick wählt nur
aus, der Train-Knopf unten links bildet aus (Schloss und „Need X more
gold" wie beim Upgrade). Klasse: Skill-Slots (einer belegt, die
anderen gestrichelt), unten links Upgrade, 5 Stufen, in der Alpha
echt, Anzeige „Level N" im Titel; beim Drüberfahren über Upgrade
zeigt die Wertezeile den neuen Wert. Sell liegt in beiden Ansichten
gleich groß unten rechts, große Bombe, 70 % vom gesamten Turmwert.
Hover für alle Karten in allen Panels: Rand in Orange und leichtes
Anheben, gesperrte Karten reagieren nicht. Kauf-Regel: wiederholbare
Käufe mit einem Klick (Monster, Arbeiter, Kachel, Upgrade), die
einmalige Klassenwahl mit Auswählen und Bestätigen. Das
Villager-Panel darf größer sein als das Klassen-Panel, bei gleicher
Breite.
Warum: Der Skill-Slot hat keinen eigenen Hover-Platz, also wechselt
die Auskunft oben. Auswählen und Bestätigen schützt vor einem
Fehlklick bei einer Wahl, die sich nicht zurücknehmen lässt, und
füllt die Fläche ohne leeren Bereich. Rot und Grün bleiben, weil Rot
Signalfarbe ist; die Dreiecke tragen die Bedeutung als Form.
Verworfen: flache Fußzeile mit kleiner Bombe · schmalere Karten ·
Sell als fünfte Karte · große leere Fläche „Pick a class" ·
schwebende Infobox am Skill-Slot · Blau und Orange statt Grün und
Rot.
Offen: Stufenwerte als Tabelle oder Formel (am Steckbrief beim
Bauen) · Spezialklassen nach der Uni kämen als Kartenreihe in die
Mitte des Klassen-Panels.
Entschieden von Isor („Ja, so gefällt's mir viel besser"). Auswählen
plus Train-Knopf ist Isors Vorschlag.

## 2026-12-30 — HUD: Belegung der Zonen

Was: Oben links das Spieler-Bild mit Name (später Steam-Bild und
Steam-Name, jetzt der Name vom Beitreten) und den Leben, daneben ein
Zahnrad, das dasselbe öffnet wie Escape. Oben Mitte Symbol, Timer und
„Round N", darunter als eigenes Feld der Wellen-Balken: der
Lebens-Pool der ganzen Welle des eigenen Felds mit Zahl, in der
Bauphase „Build phase"; das Symbol am Timer wechselt mit der Phase
(Hammer, Schwert). Der Host summiert dafür je Spieler aktuell und
Startwert übers Netz. Oben rechts reine Anzeige, je Wert eine eigene
Kapsel: Kacheln · Gold · Einkommen (Betrag mit eigenem Symbol) ·
Diamanten · Arbeiter „1 / 6". Einkommen und Diamanten tragen einen
Ladebalken als volle Füllung über die ganze Kapsel (30-Sekunden-Uhr
und Zeit bis zur nächsten Lieferung), ohne Zucken. Unten die Leiste
mit den Modi 1 Laufen, 2 Kacheln legen, 3 Turm bauen, 4 Abreißen,
einem Trennstrich und den Gebäuden 5 Senden und 6 Mine; die
Gebäude-Slots öffnen das Panel ohne Kamerafahrt. Jede Anzeige meldet
ihre Wertänderung, Ton und Effekt hängen sich später an.
Warum: Oben nur lesen, gekauft wird in den Panels; der Mine-Slot
ersetzt den Kachel-Kauf im HUD. Die volle Füllung wirkt ruhiger als
ein schmaler Strich (Isors Urteil am Entwurf).
Verworfen: Einkommens-Timer als Zahl · schmaler Strich unter der
Kapsel (Claudes Empfehlung) · Zucken der Kapsel bei Auszahlung ·
Leben in der Mitte.
Offen: Bei 6 Arbeitern startet die Diamanten-Füllung alle 2 Sekunden
neu (Prüfpunkt und Fragebogen) · Form und Größen werden in Unity am
echten Bildschirm beurteilt · Reihenfolge der Slots ist Claudes
Vorschlag, nicht widersprochen · Effekte für die Optik-Phase
(ROADMAP, P-O4).
Entschieden von Isor.

## 2026-12-30 — Kamera: Zoom-Fahrt auf die Spielfigur

Was: Isors Entwurf, in der KI-Spielwiese probehalber gebaut und für
gut befunden. Die Kamera schaut schräg von oben auf die Spielfigur
und bleibt hinter ihr, mit Mindestabstand. Ein Zoom-Wert von 0 bis 1
fährt bis etwa 70 bis 80 % gerade hinein bei gleichem steilem Winkel,
erst der Rest ist die Kurve in die Sicht hinter der Figur mit
Horizont; die Fahrt ist umkehrbar. Zwei `AnimationCurve` (Höhe,
Abstand), die Neigung ergibt sich aus dem Hinschauen, am Ende etwas
über den Kopf. Weiches Nachziehen zwischen Ziel-Zoom und aktuellem
Zoom, dazu Zoom-Grenzen. Kommt in die Alpha, nach dem HUD.
Warum: Der Spieler soll vom Überblick bis in die Welt hineinfahren
können. Zwei Kurven lassen sich im Inspector nach Gefühl einstellen.
Offen: Wo die Kurve beginnt, entscheidet das Gefühl im Spiel ·
Kamera-Kollision gegen Clipping, Rand der Welt und Himmel,
Zeichenlast (später).
Entschieden von Isor. Herleitung und Formeln liefert Claude, den
Code tippt Isor.

## 2026-12-30 — Panels und HUD aus Basis-Prefabs

Was: Die Panels entstehen aus Basis-Prefabs, die je Panel nur
angepasst werden (Prefab Variant). Bausteine: Panel-Basis
(Titelleiste, Auskunfts-Zone, Inhaltsfläche, untere Reihe) · Karte ·
Wert · HUD-Kapsel · Leisten-Slot. Zuerst wird die Basis aus dem
fertigen Sende-Panel gewonnen, das Sende-Panel wird die erste
Variante. Was alle Panels im Skript gleich machen, kommt an eine
gemeinsame Stelle.
Warum: Die Logik ist größtenteils gleich; mit einer Basis lassen sich
weitere Panels schneller aufbauen und anpassen, und eine Änderung an
der Basis zieht überall mit. Der Merkposten „entschieden wird am
zweiten Panel" ist damit beantwortet.
Offen: Wie viel sich deckt und wie die gemeinsame Skript-Stelle
aussieht, entscheidet sich am offenen Prefab und am Code von
`SendBuildingPanelUI`. Die Liste der Bausteine ist Claudes Vorschlag.
Entschieden von Isor.

## 2026-12-30 — Startwerte, Platzhalter-Assets, Steam-Anmeldung

Was: Die Balancing-Werte werden einmal aus der KI-Spielwiese
übernommen, im Original gefühlt und nach den Alpha-Tests angepasst.
Sonst kommt aus der Spielwiese nur ins Original, was Isor nennt; was
er von dort zeigt, sind seine eigenen Entwürfe, probehalber gebaut.
Platzhalter für die Alpha sind freie Assets mit geprüfter Lizenz;
der einheitliche Look folgt in der Politur, Monster und Figuren für
das fertige Spiel voraussichtlich selbst modelliert oder vom
Grafiker. Vor dem Einbau wird die Spielwiese gefragt, welche Assets
sie geladen hat (Name, Quelle, Lizenz, Ablageort), und die kommen in
die Bibliothek. Steam: Die Anmeldung bekommt eine eigene Session,
voraussichtlich am 01.01.; der Umbau des Beitritts auf Steam ist ein
eigener Baustein, der Zeitpunkt wird entschieden, sobald die
App-Nummer da ist. Die Uni-Abgaben laufen weiter über Relay.
Warum: Die Wartezeit bei Steam soll laufen, während gebaut wird. Die
Abgabe muss ohne Steam-Konto starten.
Offen: Fristen und Formulare bei Steam sind nicht nachgeprüft, das
geschieht in der Extra-Session · Aufwand des Umbaus grob 4 bis 7
Arbeitstage (Claudes Schätzung; Beleg nur eine Zählung der Stellen
an der Naht `ISessionService`).
Entschieden von Isor.

## 2026-12-31 — Namen: Endung nach Job, Rolle vor Art

Was: Im HUD verrät die Endung einer Klasse ihren Job. `…Panel` ist ein
Fenster mit Logik, das Skript sitzt oben auf `P_HUD`. `…View` zeigt nur
an, was man ihm gibt, und sitzt am Teil selbst (wie `TileView`).
Umbenannt: `InfoPanelUI` → `PanelBase`, `SendBuildingPanelUI` →
`SendPanel`, `TileInfoPanelUI` → `TilePanel`, `TowerInfoPanelUI` →
`TowerPanel`. In der Hierarchie gilt: erst die Rolle, dann die Art
(`CloseButton`, `NameText`, `TopLeftZone`), kein Unterstrich, und ein
Objekt mit passendem Skript heißt wie das Skript. `NeueHUD` ist
aufgelöst, die sechs Kinder hängen direkt unter `P_HUD`.
Warum: Im HUD-Ordner endete alles auf `UI`, im Menü-Ordner nichts;
„UI" sagt nichts, was „Panel" nicht schon sagt (Befund N10 des
Prüfberichts). Isor will Namen, die im Code flüssig lesbar sind.
Verworfen: `PanelDetailsUI` (liest sich neben dem Panel-Namen holprig) ·
`Button_X` (beschreibt das Aussehen, nicht die Aufgabe) ·
`HealthValue` für ein Textfeld.
Offen: `SendMonsterCardUI` (zeigt an und meldet Klicks), `BuildBarUI`
und die übrigen `…UI`-Klassen werden umbenannt, wenn sie drankommen.
Entschieden von Isor; die Regel ist Claudes Vorschlag.

## 2026-12-31 — Panel-Basis: `P_PanelBase` samt `DetailsView`

Was: `P_PanelBase` trägt Titelleiste mit X und den Bereich `Details`
(Bild, Name, Beschreibung, leere `ValueRow`). Auf `Details` sitzt
`DetailsView` mit einer Methode `Show(Bild, Name, Beschreibung)`; das
Panel-Skript ruft sie auf. Die Panel-Skripte bleiben oben auf `P_HUD`.
Ein Panel ist eine Instanz der Basis innerhalb von `P_HUD` und ergänzt
dort seine eigenen Teile; eine eigene Variant-Datei je Panel gibt es
nicht. Das präzisiert „2026-12-30 — Panels und HUD aus Basis-Prefabs".
Die `ValueRow` ist aus, solange keine Karte unter der Maus liegt.
Warum: Das HUD soll ein Prefab sein, das fertig für die Szene ist
(Isor). Bild, Name und Beschreibung füllte das Sende-Panel an zwei
Stellen selbst; Mine und Turm hätten es wiederholt.
Verworfen: Panel-Skript im Panel-Prefab mit immer aktiver Hülle (weil
`PanelBase` abstrakt ist, erbt eine Variante die Verweise ohnehin
nicht) · leere Platzhalter für Inhalt und untere Reihe (nur der Turm
braucht eine untere Reihe) · Umfärben der Icons statt Abschalten.
Vorgemerkt fürs Turm-Panel: ein `TowerPanel` schaltet zwischen
`VillagerView` und `TowerClassView` um, Sell gehört zum Panel
(Claudes Vorschlag, von Isor nicht ausdrücklich bestätigt).
Entschieden von Isor; `DetailsView` ist Claudes Vorschlag.

## 2026-12-31 — Rollenregel für Klassen, `MatchSetup` wird `PlayerSeatBoard`

Was: Die Art der Klasse sagt, wofür sie da ist. *Board* hält Zahlen ·
*NetMessenger* nimmt Anfragen an den Host an, prüft und bucht ·
*Panel* und *View* zeigen an und fragen · *Clock* und *Referee* halten
Ablauf und Regeln · *Rig* hält, was auf einem Feld steht. Umgebaut wird
vor der Mine in drei Schritten, je mit Test und Commit:
1. `MatchSetup` heißt `PlayerSeatBoard` (wer sitzt auf welchem Platz,
   spielt er noch), die Felder dazu `_playerSeatBoard`.
2. Es beantwortet drei Fragen an einer Stelle: Wer ist der Absender
   und spielt er noch · welche rigId habe ich · ist das meine.
3. Die Anfragen an den Host und die Klassen mit eigener Auflösung der
   rigId stellen darauf um. Damit bekommen Kachel-Kauf, Kachel-Abriss
   und Turm-Abriss die fehlende Prüfung auf Ausgeschiedene.
Mit der Mine folgen: `MineNetMessenger` übernimmt den Kachel-Kauf aus
dem `ResourceBoard`, dort entfallen der Diamanten-Tropf und die
wiederholte Index-Prüfung (`TryGetRow` wie im `StatsBoard`). In jeder
geöffneten Klasse werden Namen und Aufbau mitgeprüft.
Warum: Isor weiß beim Programmieren oft nicht, wohin er greifen muss,
und rechnet ständig zwischen Client-ID und rigId um. Belegt am Code:
15 Aufrufe von `GetRigId`, drei von sechs Host-Anfragen ohne
Sitz-Prüfung. Mine, Turm-Panel und HUD würden das Muster kopieren.
Verworfen: eine Player-Klasse, die an die Boards weiterreicht (Isors
Idee, von Claude als `MatchPlayer` vorgeschlagen; ein neutrales
Gutachten vom selben Tag hielt dagegen: eine Station mehr, rund 22
Durchreicher, keiner der langen Wege wird kürzer) · ein Netz-Objekt je
Spieler mit eigenen Werten (Boards, HUD und Snapshot neu) · `SeatBoard`
als Name (sagt Isor nichts).
Offen: Die Player-Klasse kommt wieder auf den Tisch, wenn nach dem HUD
fünf oder mehr Klassen „eigenes Rig, abonnieren, filtern" wiederholen ·
das Senden steckt im `MonsterSpawner` und bricht die Rollenregel ·
Verlosung und Sende-Ziel im `PlayerSeatBoard` sind eher Regeln.
Entschieden von Isor auf Empfehlung („wir bauen jetzt einfach um, wie
du es empfiehlst"); `Player Seat` ist sein Namensteil, `Board` Claudes.

## 2026-12-31 — Mine: vier Klassen, `Miner` statt Worker

Was: Die Mine folgt der Rollenregel vom selben Tag. `MineBoard` hält
die Zahlen (je Miner eine Zeile mit rigId und Startzeit, je Spieler
eine Traglast) · `MineClock` schaut auf dem Host auf die Uhr und ruft
`AddDiamonds` · `MinerSpawner` stellt auf jedem Rechner je Miner eine
lokale Figur hin · `MinerView` rechnet deren Ort aus der Server-Uhr.
Der Kauf folgt als `MineNetMessenger`. Start- und Abgabepunkt gehören
dem `Rig`. Die Mine steht links vom Sendegebäude, 11 m Weg.
Die Zeit ist die Spielregel (5,5 s je Weg), der Abstand nur Optik:
Wirkt das Tempo falsch, wird die Mine verschoben, nicht die Zeit.
Das Feintuning kommt mit der Animation; Animation und Audio kommen in
eigenen Schritten nach der Logik, als eigene Komponenten am Prefab.
Im Code heißt der Arbeiter `Miner`, weil auch die Spielfigur arbeitet.
Methoden im `Rig` heißen nach dem, was sie herausgeben
(`GetBuildGrid`). An Rig-Dinge führt nur ein Weg: `GetRig(rigId)`,
dann das Rig fragen.
Warum: Eine Clock hält den Ablauf, das Board bleibt bei Zahlen, wie
bei der `GameClock`. Der eine Weg zum Rig erspart die Frage, welchen
man nimmt.
Verworfen: Gutschrift im `MineBoard` (dann hätte es zwei Aufgaben) ·
`MineView` als Name des Spawners (ein Buchstabe neben `MinerView`).
Offen: Der Name `rigId` (Vorschlag `seatId`).
Entschieden von Isor: Miner, Mine links, Benennung nach dem
Herausgegebenen, eigene Schritte für Audio und Animation. Die
`MineClock` und die Klassennamen sind Vorschläge von Claude, von Isor
übernommen.

## 2026-12-31 — Feste Werte der Mine in einer `MineDefinition`

Was: Preis, Maximum, Bauzeit, Traglast am Anfang, Laufzeit und
Abbauzeit stehen in einem Asset (`SO_Mine`), wie bei
`MonsterDefinition` und `TowerDefinition`. Die Definition hält, was
fest eingestellt ist; das Board hält, was sich im Match ändert.
Je Spieler merkt sich das `MineBoard`, wie viele Miner im Bau sind und
wann der nächste fertig ist. Gebaut wird einer nach dem anderen; ist
die Schlange leer, zählt die Bauzeit ab dem Kauf, sonst ab dem
vorigen Miner. Beim Kauf wird zuletzt bezahlt, nach Sitz und Platz.
Warum: Isor fand es falsch, dass der Preis im `MineNetMessenger`
stand, wo Monster ihre eigene Klasse haben. Balancen geht jetzt an
einer Stelle.
Verworfen: Werte verteilt auf Board, Clock und Messenger (Claudes
erster Zuschnitt).
Offen: Die Werte sind Platzhalter, die Balancing-Werte kommen aus der
Spielwiese (Eintrag vom 2026-12-30) · der Kachel-Preis zieht mit dem
Kachel-Kauf um.
Entschieden von Isor; die zwei Werte je Spieler hat er selbst
hergeleitet.

## 2026-12-31 — Mine in großen Zahlen, Traglast steigt je Upgrade um eins

Was: Ein Miner trägt am Anfang 10 Diamanten und kostet 50. Jedes
Upgrade hebt die Traglast aller Miner eines Spielers um 1. Vorläufig
endet das bei 20, das erste Upgrade kostet 30, jedes weitere 10 mehr;
mit Steigerung 0 wäre der Preis gleich. Alles steht in `SO_Mine`.
Warum: Isor wollte 50 je Miner. Bei Traglast 1 hätte man darauf 10
Minuten gespart, bei 10 ist es eine Minute. Mit großen Zahlen sind
Upgrades fein abstufbar (10 auf 11 statt 1 auf 2).
Verworfen: kleine Zahlen (trägt 1, kostet 5), gleich schnell, aber
jedes Upgrade verdoppelt.
Offen: Maximum und Upgrade-Preise sind Claudes Platzhalter, Isor
schaut später darauf · der Kachel-Preis steht noch auf 5 und soll beim
Umzug des Kachel-Kaufs auf 50, damit das Verhältnis stimmt.
Große Zahlen und Schrittweite entschieden von Isor („für den Anfang").

## 2026-12-31 — Sende-Vorrat: eigene Nachfüll-Zeit je Platz

Was: Jeder Platz im `SendStockBoard` hat seine eigene Zeit für das
nächste Stück. Sie startet, wenn ein voller Platz ein Stück verliert,
und läuft weiter, bis er wieder voll ist. Die Zeiten kennt nur der
Host. Das ersetzt den gemeinsamen Takt aus „2026-12-30 — Sende-Vorrat:
eigenes Brett, flache Liste, gemeinsamer Takt"; der Rest dort gilt.
Warum: Der gemeinsame Takt lief auch bei vollem Vorrat durch. Das
erste Stück kam deshalb mal sofort, mal erst nach der vollen Zeit
(Isor im Spieltest). Der Grund gegen einzelne Uhren (bis zu 64) trägt
nicht: Es sind nur gespeicherte Zeitpunkte, das Muster der
Miner-Warteschlange.
Verworfen: gemeinsamer Takt.
Entschieden von Isor.

## 2026-12-31 — Minen-Panel: dieselbe Karte wie beim Senden

Was: Das Minen-Panel nutzt die Karte des Sende-Panels in gleicher
Größe: links das Bild, rechts unten der Preis, kein Name und keine
Bestandszahl. Alles, was erklärt oder zählt, steht oben in der
Infobox (Miner 1 / 6, Traglast, Kacheln), mit Symbolen statt Wörtern.
Ohne Maus auf einer Karte stehen dort alle drei Werte, auf einer
Karte nur der, den sie verändert.
Das Panel hat zwei Reihen und ist kürzer als das Sende-Panel. Der
Ladebalken sitzt auf der Miner-Karte unter dem Bild, die Zahl „+2"
(Miner im Bau) in der rechten oberen Ecke des Bildes. In die Leiste
unten kommt der Slot „Mine".
Warum: Alles soll gleich aussehen (Isor). Namen auf den Karten sind
überflüssig, weil die Infobox sie beim Drüberfahren zeigt.
Verworfen: hohe Karten mit Namen und Bild in der Mitte (Claudes erster
Bau) · 16 Felder, davon 13 leer · Balken und Zahl rechts oben auf der
Karte (Claudes Empfehlung; steht irgendwo mittendrin und verwirrt,
Isor) · Zahl mittig auf dem Bild.
Offen: Balken als Abdunkeln über dem Bild, sobald es Bilder gibt ·
Symbole sind farbige Platzhalter.
Entschieden von Isor. Präzisiert „2026-12-30 — Minen-Panel: Raster
2 × 4, Kacheln nur hier".

## 2026-12-31 — Infobox wechselt erst, wenn die Maus alle Karten verlässt

Was: Eine Karte meldet nur noch, dass die Maus auf ihr liegt. Das
Verlassen meldet die Fläche hinter den Karten (`CardGrid`, für Sende-
und Minen-Panel dieselbe Klasse). In den Lücken bleibt die letzte
Karte in der Infobox stehen, erst außerhalb der Fläche kommt die
Standard-Info. Beim Öffnen steht immer die Standard-Info.
Warum: Vorher kam in jeder Lücke kurz die Standard-Info, die Infobox
flackerte (Befund Isor).
Verworfen: nichts, keine Alternative besprochen.
Befund von Isor, Lösung von Claude; Isors Bestätigung im Spiel steht
aus.

## 2026-12-31 — Die Leiste schaltet Panels direkt um

Was: Ist ein Panel offen, wirkt ein Klick auf die Leiste unten sofort:
Send offen und Klick auf „Mine" schließt Send und öffnet Mine. Ein
Klick auf dasselbe Symbol schließt das Panel wieder
(`ToggleForMine`, `ToggleForBuilding`), „Move" schließt jedes offene
Panel. Ein Klick irgendwo sonst schließt weiterhin nur. Gebaut, indem
der `PanelBlocker` unter die Leiste gerückt ist (direkt vor
`BottomZone` statt in `Panels`).
Warum: Der Blocker lag auch über der Leiste und verschluckte den
Klick; man musste zweimal klicken (Befund Isor).
Verworfen: eigene Öffnen-Methoden für Knopf und Taste (Isors
Vermutung) — `ActiveUiMode.Claim` schließt das alte Panel schon.
Direktes Umschalten von Isor entschieden; Schließen über dasselbe
Symbol und über „Move" ist Claudes Vorschlag, von Isor gebaut. Ersetzt
in „2026-12-30 — Klick daneben leert nur die Bühne" den Satz unter
„Folge", soweit er die Bauleiste betrifft; für Kacheln gilt er weiter.

## 2027-01-01 — Klick auf Gebäude: eine Klasse, Gebäude gehören zum Spielfeld

Was: `BuildingSelector` (vorher `SendBuildingSelector`) prüft den Klick
einmal und fragt dann, ob es das Sende-Gebäude oder die Mine ist
(`SendBuilding`, `MineBuilding`). Beide Gebäude stehen im
Spielfeld-Prefab und suchen sich ihr `Rig` beim Start selbst
(`GetComponentInParent`). Die von Hand eingetragene `rigId` am
Sende-Gebäude entfällt. Das Objekt der Mine heißt `MineBuilding`, wie
`SendBuilding`.
Warum: Der Klick steht so nur an einer Stelle; eine falsch
eingetippte Nummer kann es nicht mehr geben. Isor wollte nicht, dass
zwei gleiche Gebäude verschieden gelöst sind.
Verworfen: eine zweite Klasse nur für die Mine (Klickprüfung doppelt) ·
das Sende-Gebäude erst nach dem Mehrspieler-Test umstellen (Vorschlag
des Sprach-Assistenten) · das `Rig` im Prefab verknüpfen (die
Komponente sitzt an den Spielfeldern in der Szene, nicht im Prefab).
Folge: In der Testarea haben die Spielfelder kein `Rig`, die Gebäude
melden dort beim Start einen Fehler.
Eine Klasse, Umstellung des Sende-Gebäudes und Name: von Isor
entschieden. Die Suche nach oben ist Claudes Lösung.

## 2027-01-01 — HUD vor den Türmen, Tester-Build am Sonntagabend

Was: Die Reihenfolge im Alpha-Bau dreht sich: erst das HUD (Top
Right, Bottom, Top Left, Top Center), dann Turm-Katalog, Klassen und
Turm-Panel. Freitag, 01.01.: HUD komplett, bei Luft schon Türme.
Samstag, 02.01.: Türme fertig. Sonntag, 03.01.: Kleinigkeiten und
Verbesserungen, abends der Tester-Build. Montag, 04.01.: verschicken.
Der Test zu zweit liegt spontan davor.
Warum: Mit fertigem HUD lässt sich an den Türmen mehr sehen (Isor),
und die Werte der Mine sind für Top Right frisch. Die Türme sind der
letzte große Brocken.
Verworfen: Türme zuerst (Reihenfolge vom 2026-12-30, von Claude so
vorgeschlagen).
Offen: Ab Montag Platzhalter einsetzen, Refactor-Runde oder gemischt.
Entschieden von Isor. Ersetzt in ROADMAP → P-A1 die Reihenfolge der
Schritte 2 und 3.

## 2027-01-01 — HUD oben: Leben neben dem Banner, fünf Werte rechts

Was: Oben links steht das Spieler-Banner (Bild, Name, Zahnrad) und
daneben ein eigenes Feld für die Leben. Oben rechts stehen fünf Werte
in einer Reihe: Tiles, Gold, Income, Diamanten, Miner. Nur das Income
bekommt eine Füllung als Timer, die Diamanten nicht. Jeder Wert ist ein
eigenes kleines Feld mit Hintergrund, Symbol und Zahl (`HudValueView`,
Prefab `P_HudValue`), die Reihe hat einen Rahmen dahinter. „Kapsel"
heißt ab jetzt Werte-Feld; Form und Look sind offen.
Warum: Im Banner gefielen die Leben Isor nicht, rechts wirkte die
Reihe mit sechs Feldern zu voll. Der Hintergrund je Feld und der
Rahmen sind für den späteren Holz-Look da. Ohne Diamanten-Füllung
entfällt die Rechnung bis zur nächsten Lieferung; die Tester sollen
sagen, ob sie fehlt.
Verworfen: Leben im Banner · Leben rechts in der Reihe · Werte als
Liste untereinander (ungewohnt am PC) · Leben unter dem Banner ·
Income-Timer als Zahl (bleibt bei der Entscheidung vom 2026-12-30).
Offen: ob die Miner besser links bei den Leben stehen (Isors Idee:
rechts Ressourcen, links Zustände), zu beurteilen im Spiel.
Entschieden von Isor. Ersetzt im Eintrag „2026-12-30 — HUD: Belegung
der Zonen" den Platz der Leben und die Diamanten-Füllung.

## 2027-01-01 — Income bekommt eine eigene Uhr, `IncomeClock`

Was: Der Income-Takt ist aus der `GameClock` heraus und liegt in einer
eigenen Klasse auf `GameNetwork`. Sie zahlt am Host und gibt jedem
Rechner Restzeit und Fortschritt von 0 bis 1; das HUD kennt den Takt
von 30 Sekunden nicht.
Warum: Das Income hängt nicht an den Runden, in der `GameClock` hatte
es nichts zu suchen (Isor). Die `GameClock` brauchte das
`ResourceBoard` nur dafür.
Verworfen: in der `GameClock` lassen und erst nach der Alpha umbauen
(Vorschlag des Sprach-Assistenten).
Entschieden von Isor.

## 2027-01-01 — Miner: Anzeige zählt fertige, Rechtsklick bricht ab

Was: HUD und Minen-Panel zeigen nur die fertigen Miner
(`GetReadyMinerCount`). Das Kauf-Limit zählt weiter die im Bau mit. Ein
Rechtsklick auf die Miner-Karte nimmt den letzten aus dem Bau und gibt
den vollen Preis zurück.
Warum: Ein Miner im Bau soll nicht aussehen, als würde er schon
arbeiten. Abbrechen ist keine Strafe, nur ein Zurücknehmen (Isor).
Verworfen: den Rechtsklick auf nach der Alpha schieben (Vorschlag des
Sprach-Assistenten).
Entschieden von Isor.

## 2027-01-01 — „Row" heißt auf jedem Board: die Werte eines Spielers

Was: `MinerRow` heißt jetzt `PlacedMiner`, die Liste `_placedMiners`.
`MineRow`, `ResourceRow` und `StatsRow` bleiben: Eine Row ist immer
eine Zeile je Spieler.
Warum: `MinerRow` und `MineRow` unterschied nur ein Buchstabe, und die
eine war ein einzelner Miner, die andere ein Spieler. Isor will, dass
ähnliche Systeme gleich heißen.
Verworfen: auch `MineRow` umbenennen (`PlayerMineState`).
Entschieden von Isor; der Name ist ein Vorschlag des
Sprach-Assistenten.

## 2027-01-01 — Testfenster für Spieltests, von der KI geschrieben

Was: `Tool_TestWindow` (Menü „Pathmakers/Test Window") ändert im
laufenden Match am Host Ressourcen, Leben, Mine und Monster und zeigt
den Stand aller Sitze. Gebaut von einem Agenten, als KI-Werkzeug im
Datei-Kopf deklariert. Es ruft nur öffentliche Methoden des Spiels.
Warum: Isor will Zustände schnell erreichen, ohne sie zu erspielen,
und dafür keine eigene Zeit aufwenden.
Verworfen: Zeitraffer (die Uhren laufen auf der Server-Zeit weiter, die
Balance wäre verfälscht).
Offen: zwei Methoden in der `GameClock`, „Bauphase überspringen" und
„Runde setzen"; Claude rät nur zum Überspringen.
Idee und Auftrag von Isor.

## 2027-01-01 — Leiste unten: fünf Slots ohne Move, Tasten in der Leiste

Was: Die Leiste ist ein Hintergrund mit fünf Buttons aus Symbol, Text
und Tastenzahl: 1 Tiles, 2 Tower, 3 Destroy, 4 Mine, 5 Send. Move ist
raus. Alle fünf Tasten liegen in der `BuildBarUI` und rufen dasselbe auf
wie der Klick; der `BuildModeController` baut nur noch. Ein Slot
leuchtet, solange sein Werkzeug in der Hand oder sein Panel offen ist.
Warum: Laufen geht immer per Rechtsklick, als Button sähe Move wie ein
Pflicht-Modus aus. Send wird öfter gebraucht als die Mine und gehört
auf den auffälligsten Platz ganz rechts (Isor). Mine und Send sind
keine Bau-Werkzeuge, der `BuildModeController` soll ihre Panels nicht
kennen.
Verworfen: Mine ganz rechts (Claudes Vorschlag) · Tasten im
`BuildModeController`.
Offen: Trennstrich zwischen Werkzeugen und Gebäuden, erst beim Look ·
Send zusätzlich auf E, falls die 5 stört · ob Tester „kein Slot leuchtet"
verstehen.
Entschieden von Isor. Ersetzt „2026-12-16 — Laufbefehl-Slot: fünfter
Quick-Slot statt offener Frage" und im Eintrag „2026-12-30 — HUD:
Belegung der Zonen" die Slots der Leiste.

## 2027-01-01 — Alle HUD-Zonen tragen den Look der Panels

Was: Rahmen wie der Panel-Hintergrund, Felder und Buttons wie die
Karten in Mine und Send. `Tool_ApplyPanelLook` kopiert Sprite und Farbe
aus `P_PanelBase` und der Monster-Karte in alle vier Zonen und läuft
nach jeder Änderung am Panel-Look erneut.
Warum: Das HUD soll einheitlich aussehen (Isor).
Verworfen: eigene dunkle Felder (erste Fassung).
Entschieden von Isor.

## 2027-01-01 — Oben links: Zahnrad ist ein eigenes Feld

Was: Reihenfolge Banner mit Bild und Name, Zahnrad, Leben; drei
getrennte Felder. Das Zahnrad macht dasselbe wie Escape: schließen, was
offen ist, sonst das Menü öffnen. Der Name kommt vom eigenen
`LobbyPlayer`.
Warum: Das Zahnrad gehört nicht zum Spieler (Isor).
Verworfen: Zahnrad im Banner.
Entschieden von Isor.

## 2027-01-01 — Wellen-Balken: `WaveBoard`, eigenes Feld leer zeigt Bauphase

Was: Ein neues Board hält je Spieler das Leben der Welle am Anfang und
was davon übrig ist. Abgezogen wird der wirkliche Schaden eines
Treffers und das restliche Leben eines Monsters, das durchkommt oder
entfernt wird. Ist das eigene Feld leer, während andere noch kämpfen,
zeigt die Mitte wieder die Bauphase (Hammer, „Build phase"), aber keinen
Timer. Der kommt erst, wenn alle fertig sind.
Warum: Der Balken soll zeigen, was noch auf dem eigenen Feld ist. Ein
Timer wäre beim Warten falsch, weil die Uhr erst startet, wenn alle
Felder leer sind (Isor).
Verworfen: „Wave cleared" im Balken beim Warten (Claudes Vorschlag).
Entschieden von Isor.

## 2027-01-01 — Kachel-Sperre gebaut: Vorschau ungültig, Slot grau

Was: Die Regel vom 2026-10-17 (Kacheln nur bei leerem eigenen Feld) ist
jetzt im Code. Der Host lehnt Legen und Abreißen ab, solange das
`WaveBoard` für den Absender noch Leben führt. Beim Spieler wird die
Vorschau ungültig und der Slot „Tiles" grau; das Werkzeug bleibt in der
Hand. Türme bauen und abreißen geht weiter, „Destroy" wird deshalb nicht
grau.
Warum: Der graue Slot zeigt die Sperre schon vor dem Klick, und nach der
Welle baut man ohne neue Auswahl weiter.
Verworfen: nur die Vorschau (sagt nicht, warum) · das Werkzeug aus der
Hand nehmen (reißt mitten aus dem Bauen).
Offen: Isor findet die Anzeige noch nicht schön und ersetzt sie, wenn
eine bessere Idee kommt.
Entschieden von Isor.

## 2027-01-02 — Türme: Katalog, Messenger, Spawner und Rig

Was: Das Turm-System wird auf vier Rollen verteilt. `TowerCatalog` (neu,
ScriptableObject) kennt die Turm-Typen in fester Reihenfolge; übers Netz
geht nur die Nummer. `TowerNetMessenger` nimmt Anfragen an, prüft, bucht
Gold und sagt es allen an. `TowerSpawner` (neu) stellt Türme auf jedem
Rechner hin, tauscht sie beim Ausbilden und nimmt sie weg. Das `Rig`
merkt sich, welcher Turm auf welcher Zelle steht, und trägt ein leeres
Objekt `Towers`, unter dem die Türme hängen.
Scheidet ein Spieler aus, schickt der Host eine einzige Nachricht zum
Räumen statt einer je Turm; geräumt wird über das Dictionary im `Rig`,
damit auch die Zellen im Grid frei werden. Zahlen (Gold, Leben,
Statistik) bleiben in den Boards.
Die Monster bekommen in ihrer Runde einen `MonsterCatalog` nach
demselben Muster, heute liegt die Liste im `MonsterSpawner`.
Warum: Der `TowerNetMessenger` trug bis heute alle vier Aufgaben, und
das Archer-Datenblatt war an zwei Stellen eingetragen. Vorschau, Panel,
Messenger und Spawner brauchen dieselbe Liste. Was auf dem Feld eines
Spielers steht, gehört auf sein Rig (Isor; Rollenregel vom 2026-12-31).
Isor will die Systeme jetzt so bauen, dass er sie bis zum Goldmaster
nicht noch einmal anfassen muss.
Verworfen: die Typen-Liste im `TowerSpawner` wie bei den Monstern (Panel
und Vorschau müssten den Spawner nach Preisen fragen) · beim Räumen nur
das Objekt `Towers` leeren (das Grid hielte die Zellen für belegt).
Entschieden von Isor. Der `TowerSpawner`, Türme aufs Rig zu stellen und
der `MonsterCatalog` sind seine Vorschläge; das Katalog-Asset, das
Dictionary im `Rig` und das Räumen mit einer Nachricht kommen von Claude.

## 2027-01-02 — Turm-Stufen als Tabelle, Nachschlagen mit TryGet

Was: Jeder Turm-Steckbrief trägt eine Tabelle, eine Zeile je Stufe:
Preis, Schaden, Reichweite, Takt, Angriff, Effekte. Zeile 1 ist Bauen
oder Ausbilden, ab Zeile 2 Hochstufen; der Villager hat nur eine Zeile.
Fläche, Kette und Verlangsamung wachsen über eigene Assets, die in der
Zeile stehen. Im Code heißt die Nummer `Level` und die Werte heißen
`LevelData`. Übers Netz geht nur die Stufennummer.
Dazu eine Regel fürs Nachschlagen: Kann etwas fehlen, heißt die Methode
`TryGet…` und steht beim Aufrufer in einem If. `GetRig` gibt es nicht
mehr, es heißt überall `TryGetRig`.
Warum: Einzelne Werte lassen sich in einer Tabelle feinjustieren, eine
Formel ist schwer zu balancen (Isor). Ein `Get…`, das `null` liefern
kann, sieht man dem Aufruf nicht an; drei Aufrufer hatten die Prüfung
vergessen (Claude, beim Nachlesen).
Verworfen: Formel mit Faktor je Stufe, seit dem 2026-11-18 der Kandidat
(„Turm-Stufen: Anzahl offen, Formel-Skalierung als Kandidat") · `Get…` mit Null-Prüfung beim
Aufrufer.
Entschieden von Isor; das TryGet-Muster ist sein Vorschlag.

## 2027-01-02 — Türme: vorderstes Ziel vor jedem Schuss, Slow nur einmal

Was: Jeder Turm wählt vor jedem Schuss neu, und zwar das Monster, das
auf seiner Route am weitesten ist. Gehalten wird nichts mehr. Das gilt
für alle Klassen, auch für den Druiden. Löst das Dranbleiben aus
„2026-11-15 — Schützen-Entwurf" ab.
Der Slow ist nicht mehr stapelbar: Haken aus in allen drei Assets.
Haken und Höchstzahl im Effekt-Steckbrief bleiben für andere Effekte.
Ist die Grenze erreicht, weicht jetzt der schwächste Effekt derselben
Art statt des ältesten; ist der neue schwächer als alle laufenden,
ändert sich nichts. Schärft „2026-12-27 — Stapelgrenze".
Warum: Die größte Bedrohung wird immer zuerst beschossen, und ein
gebremstes Monster wird überholt, sodass der Druide von selbst weiter
wechselt (Isor). Seit den Stufen sind Slows verschieden stark; ein
schwacher verdrängte einen starken, und das Monster wurde durch einen
Treffer schneller (Gutachten A2).
Verworfen: Druide nimmt zuerst ein Monster ohne Slow · Dranbleiben für
die Schadenstürme · Untergrenze fürs Tempo je Monster (Isors Idee; ohne
Stapeln nicht nötig, für Bosse weiter denkbar) · zwei Slows zugleich.
Bekannter Nachteil: Überholen sich Monster oft, verteilt ein Turm
seinen Schaden. Zu beurteilen, wenn sie verschieden schnell laufen.
Entschieden von Isor.

## 2027-01-02 — Turm-Panel: Skill-Slots, Rechtsklick, Texte im Inspektor

Was: Die Skill-Slots füllen sich der Reihe nach: erst die Attack
Strategy, dann die On-Hit-Effekte. Beide erben von `SkillDefinition`
(Icon, Name, Beschreibung, eigene Zahlen als Text). Die Maus auf einem
Slot zeigt oben nur den Skill, ohne Schaden und Reichweite; danach
steht wieder der Turm da.
Ein Rechtsklick legt zuerst das Bauwerkzeug weg oder schließt das
offene Panel, erst der nächste ist ein Laufbefehl. Bestellte
Bauplätze bleiben dabei stehen.
Texte, die der Spieler liest, stehen nicht fest im Code, sondern in
Feldern im Inspektor oder im Asset.
Warum: Der Slot muss nicht wissen, ob er einen Angriff oder einen
Effekt zeigt. Das Geisterbild ließ sich per Rechtsklick nicht weglegen.
Verworfen: eine feste Skill-Zeile unter den Werten (Vorschlag von
Claude).
Entschieden von Isor; die gemeinsame Basisklasse kommt von Claude.

## 2027-01-02 — Monster: Rangliste von 1 bis 16 und die Werte dazu

Was: Die 16 Monster stehen in einer festen Rangliste vom schwächsten zum
stärksten: Slime, Goblin, Mushroom, Pumpkin, Stone Golem, Dryad, Ghost,
Eyeball, Yeti, Spider, Mimic, Orc, dann die Bosse Slime King, Frost
Goblin, Lich Lord, Orc Warlord. Preis, Stärke und Einkommen richten sich
nach der Rangliste, alle Bosse liegen also über dem Orc.
Fürs gleiche Gold bringt jede Stufe etwas mehr Einkommen als die vorige
(16 % vom Preis beim Slime bis 23 % beim Orc Warlord). Goblin, Ghost und
Spider sind schnell (Tempo 3), Slime, Stone Golem, Yeti und Orc Warlord
zäh und dafür langsam (Tempo 1,5), die übrigen laufen mit 2. Stärke
heißt Leben mal Tempo, denn ein schnelles Monster steht kürzer in der
Reichweite. Kopfgeld ist ein Fünftel vom Preis. Ein Boss kostet am
Kristall 2 Leben. Startwerte: 20 Leben, 300 Gold.
Löst das Einheitstempo und die Formel-Werte aus „2026-11-22 —
Monster-Platzhalter" ab, ebenso „Werte aus der KI-Spielwiese" (2026-12-30)
für die Monster: Dort machen die Türme viel weniger Schaden.
Warum: Der Spieler soll immer motiviert sein, das teurere Monster zu
kaufen (Isor). Bei gleichem Tempo waren alle zwölf dasselbe Monster in
zwölf Größen. Bei 80 bis 100 % Kopfgeld bekam der Gegner fast alles
zurück, das GDD nennt ein Fünftel.
Verworfen: Bosse nach altem Preis zwischen den normalen · mehr Leben ohne
langsameres Tempo (fürs gleiche Gold einfach besser) · 5 und 10 Leben
Abzug beim Boss.
Offen: Namen und Arten hängen an den Assets, die es am Ende gibt · wie
lange eine Partie damit dauert, zeigt erst der Test · normale Monster
dürfen einen Skill haben, müssen aber nicht; Boss-Skills kommen später.
Rangliste, Einkommens-Regel, wer schnell und wer zäh ist, und der
Boss-Abzug sind von Isor; die Zahlen, das langsame Tempo und das
Kopfgeld hat Claude vorgeschlagen. Die Werte trug Claude ein, das
Kopfgeld hat Isor nicht einzeln bestätigt.

## 2027-01-02 — Monster: Katalog, Messenger und je Typ ein Prefab

Was: Die Monster sind jetzt verteilt wie die Türme. `MonsterCatalog`
(ScriptableObject) kennt die 16 Typen in der Reihenfolge der Rangliste.
`MonsterNetMessenger` nimmt die Sende-Anfrage an, prüft Sitz, Vorrat und
Gold und bucht. `MonsterSpawner` behält die Sende-Pools, lässt die Welle
los und stellt die Monster aufs Feld; `AddToSendPool` ist die Tür dafür.
Jeder Typ hat ein eigenes Prefab als Variante von `P_MonsterBase`, das
Datenblatt zeigt darauf. Über jedem Monster steht sein Name, wie bei den
Türmen (Platzhalter bis zu den echten Figuren).
Jede Art von Datenblatt bekommt ihren eigenen Ordner unter `SO_Settings`,
verschiedene Arten werden nicht gemischt; der Katalog liegt eine Ebene
über seinen Datenblättern.
Warum: Der Spawner trug drei Aufgaben. Mit eigenen Prefabs lassen sich
die Figuren später einzeln tauschen; was für alle gilt, steht einmal in
der Basis.
Verworfen: 16 unabhängige Prefabs (jede gemeinsame Änderung sechzehnmal).
Fallstrick: Eine Variante mit `NetworkObject` darf nie in der offenen
Szene gebaut werden. Netcode markiert sie dort als von Hand platziert,
und alle teilen sich dieselbe Netzwerk-Kennung. Im Solo fällt das nicht
auf. Gebaut wird in einer Preview-Szene, geprüft wird die Kennung in der
Datei.
Je Typ ein Prefab und je Art ein Ordner sind Isors Vorschläge, die
Varianten kommen von Claude, von Isor bestätigt.
