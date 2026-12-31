<!--
Ownership: Design-Absicht des Spiels Pathmakers TD (Arbeitstitel) —
was es sein soll, nicht wie es gebaut wird — und zugleich das
Markdown-Manuskript, aus dem `Kern/Werkzeuge/abgabe_bauen.py` die
.docx-Abgabefassung baut (Formatvorlage und Titelteil im Datenbaum,
`Kern/PFADE.md` → `DATENBAUM`; den Umgang mit der .docx regelt
`Uni/DOCX_RULES.md`). Begründungen gehören in die DECISIONS dieser
Schicht, Aufgaben in die ROADMAP, Technik ins spätere TDD. Aufbau und
Pflege regelt `Kern/GDD_RULES.md`.
Format: Drei-Block-Aufbau nach `Kern/GDD_RULES.md` → „Aufbau" —
fester Kopf (Pitch · Spielwelt · Kern-Schleife), dann der
System-Block dieses Spiels in der entschiedenen Folge (`DECISIONS.md`
→ „2026-12-16 — GDD-Neugliederung"), dann der feste Schluss; die
Abgabe-Kapitel der Aufgabenstellung
(`Uni/Semester_3/ASSIGNMENT_GAME_PITCH.md`) stehen darin nach Bedarf;
Kapitel als `#` und Unterkapitel als `##` (Abgabe-Ebenen wie beim
TDD); offene Punkte als `**Offen:**` im Kapitel und gesammelt unter
„Offene Design-Fragen"; Rohes datiert im Abschnitt „Entwurf". Alles ab der Marke `abgabe-ende` ist intern und
bleibt beim Bauen draußen. Dieser Kommentar wird beim Bauen verworfen.
-->

# Pitch

Pathmakers TD ist ein Tower-Defense-Spiel für bis zu vier Spieler,
die gegeneinander antreten und den Weg der Monster selbst bauen, denn
das eigene Weg-Layout ist die halbe Verteidigung. Angegriffen wird
nicht mit automatischen Wellen, sondern mit den Monstern, die die
Spieler einander schicken, und jeder Angriff erhöht dauerhaft das
eigene Einkommen. Gebaut wird mit einer eigenen Figur in dritter
Person, die über das Feld läuft, Wege verlegt und Türme aufrüstet, im
Mehrspieler-Wettstreit wie in der Solo-Partie. Damit steht
Pathmakers TD in der Tradition der Warcraft-3-Karten Wintermaul Wars
und Legion TD (siehe Vergleichbare Produkte und Referenzen).

# Spielwelt

Pathmakers TD spielt auf einer einzigen zusammenhängenden Karte, die
ein Fluss in vier gleiche Gebiete teilt. Jeder Spieler verteidigt
eines dieser Gebiete. Ein Gebiet gliedert sich in drei Zonen. In der
Mitte liegt die Bauzone für Weg und Türme, daneben der
Wirtschaftsraum mit Mine und Sende-Gebäude, und um beides herum
rahmt ein Wald das Gebiet ein. Den Rahmen für alles gibt eine
freundliche, stilisierte Fantasy-Welt.

## Karte und Gebiete

Der Fluss durchzieht die Karte als Kreuz und teilt sie in vier
gleich große Gebiete von je 50 mal 70 Kachelplätzen, angeordnet in
zwei Reihen zu zwei Gebieten. Die Gebiete sind funktional identisch.
Jedes bietet dieselbe Baufläche, dieselbe Lage von Portal und
Kristall und denselben Rahmen aus Wald und Wiesen, und jedes trägt
eine sichtbare Zahl als Kennzeichnung. Niemand startet mit einem
Vorteil, der aus der Karte käme.

![](GDD_Spielfeld.png){width="6.3in"}

Abbildung Spielwelt von oben mit vier Gebieten und Fluss-Kreuz

Jedes Gebiet hat ein Portal, aus dem die gesendeten Monster
erscheinen, und am anderen Ende einen großen Kristall, den es zu
beschützen gilt. Erreicht ein Monster den Kristall, verschwindet es
mit einem sichtbaren Effekt und kostet den Verteidiger ein Leben.
Die Regeln dazu stehen im Kapitel Kern-Schleife.

Der Wald begrenzt jedes Gebiet sichtbar, durch ihn hindurch läuft
niemand. Die Welt dahinter ist bewusst größer als der Ausschnitt,
den die Kamera erreicht. Der Rand ist Kulisse, damit bei keiner
Bildschirm-Auflösung Leere zu sehen ist und Platz für spätere
Erweiterungen bleibt.

Gespielt wird mit zwei bis vier Spielern oder allein im Solo-Modus.
Bei weniger als vier Spielern bleiben die übrigen Gebiete leer. Die
Karte ändert ihre Größe nicht, und am Balancing ändert sich dadurch
nichts. Gebaut und gelaufen wird nur im eigenen Gebiet, der Blick
ist davon nicht betroffen. Der Blick über den Fluss gehört zum
Spiel: Jeder Spieler kann seinen Nachbarn jederzeit zusehen und die
eigene Strategie daran anpassen, die Kamera dazu beschreibt das
Kapitel Spieler. Verlaufen kann sich dabei niemand, denn die Kamera
startet auf dem eigenen Gebiet, und anklicken lässt sich nur das
Eigene.

## Bauzone

Die Mitte jedes Gebiets ist eine offene Graslandschaft und dadurch
auf einen Blick als bebaubar erkennbar. Zwischen Portal und Kristall
liegt hier die freie Kachelfläche, auf der jeder Spieler seinen Weg
verlegt und seine Türme aufstellt. Weg und Türme teilen sich diese
eine Fläche, und aus dieser Nachbarschaft entsteht das Spiel um das
beste Layout. Wie gebaut wird, beschreiben die Kapitel Kacheln und
Wegbau sowie Türme.

## Wirtschaftsraum

Neben der Bauzone liegt der Wirtschaftsraum. Hier stehen die Mine
und das Sende-Gebäude, und zwischen beiden pendeln sichtbar die
Arbeiter. Die Wirtschaft des Spiels passiert damit auf dem Feld
statt in versteckten Menüs. Wer über die Karte blickt, sieht am
Pendelverkehr des Nachbarn, wie weit dessen Ausbau ist. Was die
Arbeiter fördern und was der Ausbau kostet, beschreibt das Kapitel
Wirtschaft, das Senden hat sein eigenes Kapitel.

## Thema und Stil

Pathmakers TD spielt in einer freundlichen Fantasy-Welt und sieht
stilisiert aus. Low-Poly-Modelle, einfache Cartoon-Formen, kräftige
Farben und ein Toon-Shading über allen Assets, angelehnt an
Anime-Looks wie den von Genshin Impact (miHoYo, 2020). Der einheitliche Stil
entsteht dabei weniger in den einzelnen Modellen als im gemeinsamen
Shading, das alle Assets auf einen Look zusammenzieht.

Die Stimmung ist entspannt, warmherzig und verspielt. Die Monster
sind nichts zum Fürchten, sondern putzige Fantasy-Wesen aus dem
Abenteuer-Baukasten, Goblins, Zyklopen und Verwandtes, die in
Grüppchen über die Wege ziehen. Auch eine Niederlage bleibt
freundlich, der Wettstreit ist das Thema, nicht der Untergang.

Die Türme sind Spielfiguren, keine Bauwerke. Als Wächter ihres
Gebiets beziehen sie neben dem Weg Stellung und verkörpern ihre
Kampfrollen sichtbar. Die eigene Spielfigur ist ein Baumeister, über
dem der Spielername schwebt. So ist beim Blick ins Nachbargebiet
sofort klar, wer wer ist.

Eine Geschichte erzählt Pathmakers TD bewusst nicht. Der Rahmen ist
das anime-typische Abenteuer-Universum, in dem Bürger zu Wächtern
ausgebildet werden und den Kristall ihres Gebiets verteidigen. Der
eigentliche Inhalt ist der Wettstreit der Spieler.

# Kern-Schleife

Was ein Spieler in Pathmakers TD immer wieder tut, ist bauen, senden
und kämpfen. Er formt den Weg durch sein Gebiet und stellt Türme
daneben, er schickt Monster zu seinem Gegner und baut damit sein
Einkommen aus, und er verteidigt den eigenen Kristall gegen die
Monster, die ihm geschickt werden. Diese Schleife treibt die ganze
Partie. Ihren Takt geben zwei Phasen vor, die Bauphase und die
Wellenphase, und die folgenden Abschnitte beschreiben beide im
Einzelnen.

![](GDD_Kernschleife.png){width="6.3in"}

Abbildung Kern-Schleife mit Phasen und Rundentakt

## Rundentakt

Eine Partie läuft in Runden aus zwei Phasen, der Bauphase und der
Wellenphase. Die Phasen wechseln nicht nach einer festen Uhr,
sondern mit dem Spielstand. Wer sein Gebiet leer gekämpft hat, ist
in der Bauphase, und erst wenn alle Spieler dort angekommen sind,
erscheint der gemeinsame Timer und zählt herunter, als Richtwert
10 Sekunden. Läuft er ab, startet die nächste Welle.

Eine feste Partielänge gibt es nicht. Weil jeder Send das Einkommen
dauerhaft erhöht, schaukeln sich die Wellen im Wettrüsten von selbst
hoch, bis eine Verteidigung bricht. Gezielt wird auf eine
durchschnittliche Partie von etwa einer halben Stunde, je nach
Spielern auch kürzer oder länger.

## Bauphase

Die Bauphase gilt je Spieler. Wer sein Gebiet leer gekämpft hat,
betritt sie sofort und darf Wegkacheln legen und abreißen, während
andere noch kämpfen. Wer früher fertig ist, gewinnt dadurch
zusätzliche Bauzeit ohne Uhr, schnelles Spielen wird belohnt.

Wegkacheln werden nur in der eigenen Bauphase gelegt und abgerissen.
Alles andere geht jederzeit. Türme bauen und aufrüsten, Arbeiter
kaufen und Monster in den Sende-Pool legen sind auch mitten im Kampf
erlaubt.

## Wellenphase

Mit dem Wellenstart laufen bei jedem Spieler die Monster los, die
ihm bis dahin in den Sende-Pool gelegt wurden. Sie laufen gegen
seinen Weg und seine Türme. Im Mehrspieler verteidigt jeder sein
Gebiet gegen die Sends seines Angreifers, und wer solo spielt,
schickt an sich selbst und verteidigt gegen die eigenen. Was später
eingezahlt wird, läuft erst in der folgenden Welle. Automatische
Wellen gibt es nicht. Die Sends der Spieler sind die Welle, und hat
niemand geschickt, ist die Karte sofort leer und die nächste
Bauphase beginnt direkt.

## Leben und Sieg

Jeder Spieler beginnt mit einem Vorrat an Leben, als Richtwert 20.
Ein Monster, das den Kristall erreicht, verschwindet und kostet ein
Leben, vom kleinsten Monster bis zum Boss. Die genauen Werte stellt
der Spieltest ein. Bei null Leben scheidet der Spieler aus, kann
aber zuschauen oder die Partie verlassen. Der letzte Überlebende
gewinnt. Wer allein spielt, kann nicht gewinnen. Die Solo-Partie
läuft endlos, bis die Leben aufgebraucht sind, und gemessen wird die
erreichte Runde.

# Wirtschaft

Hinter jedem Goldstück steht in Pathmakers TD dieselbe Entscheidung:
Angriff, Verteidigung oder Sparen. Wer nie angreift, baut kein
Einkommen auf und fällt im Wettrüsten zurück, und wer nur angreift,
steht der nächsten Welle ohne Türme gegenüber. Getragen wird diese
Entscheidung von zwei Währungen mit klaren Rollen und von einem
Einkommen, das allein durch das Senden wächst.

## Zwei Währungen

Gold bezahlt den Kampf. Es kauft Türme und ihre Stufen und bezahlt
jedes gesendete Monster. Diamanten bezahlen den Ausbau. Sie kaufen
Wegkacheln und Arbeiter und sind die Währung für Upgrades. Einzige
Diamanten-Quelle ist die Mine. So bleibt jede Kaufentscheidung
lesbar. Was kämpft, kostet Gold, was bleibt, kostet Diamanten.

![](GDD_Waehrungen.png){width="6.3in"}

Abbildung Zwei Währungen und ihre Rollen

## Gold und Einkommen

Das Einkommen hat eine eigene Uhr. Alle 30 Sekunden zahlt sie Gold
aus, auch mitten im Kampf. Das Grundeinkommen ist null und wächst nur
durch das Senden. Jeder Monstertyp trägt neben dem Preis einen festen
Einkommens-Wert, der sich beim Senden dauerhaft aufaddiert, als
Richtwert ein Fünftel bis ein Viertel des Sende-Preises. Angriff ist
damit zugleich eine Investition. Ein früh gesendetes Monster verdient
seinen Preis über die folgenden Runden zurück. Zugleich werfen
gesendete Monster beim Verteidiger ein Kopfgeld ab, als Richtwert
rund ein Fünftel ihres Sende-Preises. Wer viel schickt, füttert also
auch die Kasse des Gegners.

![](GDD_Einkommen.png){width="6.3in"}

Abbildung Gold-Kreislauf mit Einkommen und Kopfgeld

## Diamanten und Mine

Diamanten entstehen sichtbar auf dem Feld. Arbeiter pendeln zwischen
der Mine und dem Sendegebäude, und mit jeder Ankunft am Sendegebäude
wird ein Diamant gutgeschrieben. Das Fördertempo ergibt sich aus der
Strecke und der Zahl der Arbeiter, nicht aus einer versteckten
Formel. Zusätzliche Arbeiter kosten Diamanten, ihre Obergrenze stellt
der Spieltest ein.

![](GDD_Mine.png){width="6.3in"}

Abbildung Wirtschaftsraum und Minen-Panel

## Startwerte

Alle Spieler starten mit denselben Werten. Diamanten beginnen bei
null, der Ausbau beginnt also bei der Mine. Dort pendelt von
Partiebeginn an ein einzelner Arbeiter und bringt die ersten
Diamanten ein. Das Start-Gold ist so
bemessen, dass es für zwei Sends und einen Turm oder zwei Türme und
einen Send reicht. Dazu kommt ein Vorrat von rund zehn Wegkacheln,
damit der Standardweg sofort umgebaut werden kann. Alle genannten
Zahlen sind Richtwerte für den Prototyp und werden in den Spieltests
und beim Balancing eingestellt.

![](GDD_Startwerte.png){width="6.3in"}

Abbildung Partiebeginn mit Gebiet und Startvorrat

# Spieler

In Pathmakers TD steuert jeder Spieler eine eigene Figur in dritter
Person, einen Baumeister mitten im eigenen Gebiet. Die Figur verlegt
den Weg, stellt Türme auf und bedient die Gebäude. Sie kämpft nicht
selbst, den Kampf übernehmen die Türme. Die folgenden Abschnitte
beschreiben die Sicht auf das Spielfeld und die Steuerung der Figur.

## Perspektive und Kamera

Die eigene Figur steht in dritter Person auf dem Feld, gesehen aus
der Feldherren-Sicht. Die Kamera blickt mit festem Winkel schräg von
oben, schwenkt frei über die ganze Karte und zoomt mit dem Mausrad
die Höhe. Die Leertaste springt zur eigenen Figur, gehalten bleibt
die Kamera an ihr dran. So liegen das Planen im eigenen Gebiet und
das Zusehen beim Nachbarn in derselben Kamera, und die Figur ist
immer einen Tastendruck entfernt.

## Steuerung

Gespielt wird mit Tastatur und Maus. Der Rechtsklick schickt die
Figur los, gehalten läuft sie dem Zeiger hinterher. WASD bewegt die
Kamera. Die Zifferntasten wählen die Baumodi als Quick-Slots, etwa
Kacheln legen, Türme bauen oder Abreißen. Escape bricht die laufende
Aktion ab und öffnet sonst das Ingame-Menü.

![](GDD_Steuerung.png){width="6.3in"}

Abbildung Steuerung mit Maus und Tastatur

Beim Platzieren von Kacheln und Türmen hängt ein halbtransparentes
Vorschaubild an der Mausposition. Der Linksklick bestätigt, und die
Figur läuft selbst zur Baustelle und beginnt dort zu bauen. Laufwege
bleiben dadurch Teil des Spiels, was weit weg ist, dauert länger.

Mit gehaltener Shift-Taste lassen sich mehrere Bauaufträge in eine
Reihe legen. Die Figur arbeitet die Reihe von selbst ab, und die
wartenden Aufträge stehen dabei als Geisterbilder sichtbar im Feld.
Ein neuer Laufbefehl bricht die wartenden Aufträge ab. Der
Rechtsklick ist damit zugleich das schnelle Umentscheiden, wie man
es aus Strategiespielen kennt.

Weitere Tastenkürzel kommen während der Entwicklung dazu, die
Grundbelegung hat der Prototyp festgelegt. Wie Aufrüsten und Senden
bedient werden, beschreibt das Kapitel zur Benutzeroberfläche.

# Kacheln und Wegbau

Die Wegkacheln sind die freie Gestaltungs-Mechanik von Pathmakers
TD. Jeder Spieler bestimmt über sein Weg-Layout selbst, wie die
Monster durch sein Gebiet laufen, und baut seine Strategie aus
Wegführung und Turm-Platzierung. Die folgenden Abschnitte
beschreiben den Kachel-Vorrat, den Weg als Verteidigung, den
Standardweg zum Partiebeginn und die Sicherung, die bei jedem
Wellenstart greift.

## Kachel-Vorrat

Wegkacheln werden im Minengebäude gegen Diamanten gekauft (siehe
Abbildung Wirtschaftsraum und Minen-Panel) und landen in einem
Kachel-Vorrat. Legen kostet eine Kachel aus dem Vorrat,
Abreißen gibt sie zurück. Wann gelegt und abgerissen werden darf,
steht in der Kern-Schleife unter „Bauphase".

![](GDD_Kachelbau.png){width="6.3in"}

Abbildung Bauen mit Geisterbild

## Der Weg als Verteidigung

Der eigene Weg ist die halbe Verteidigung. Monster laufen nur auf
Wegkacheln, und die Türme stehen auf der freien Fläche daneben. Wer
seinen Weg in Schleifen und Kehren an den Türmen vorbeiführt, hält
Monster länger in deren Reichweite und holt aus denselben Türmen mehr
Schaden heraus. Aus dieser einen Regel entstehen die Strategien des
Spiels, vom engen Knäuel um einen starken Turm bis zum langen Marsch
quer durchs Gebiet.

Der Weg darf sich gabeln. Wie sich Monster an einer Gabelung
verhalten, steht unter „Monster".

## Standardweg

Zu Partiebeginn liegt in jedem Gebiet ein Standardweg, eine gerade
Linie vom Start- zum Endpunkt. Er ist nur die erste Fassung. Auch
seine Kacheln dürfen abgerissen und versetzt werden, aus ihm formt
jeder Spieler sein eigenes Layout.

![](GDD_Standardweg.png){width="6.3in"}

Abbildung Standardweg und eigenes Layout

## Weg-Sicherung

Ein Weg zählt, wenn er Start- und Endpunkt lückenlos verbindet. Bei
jedem Wellenstart prüft das Spiel den Weg jedes Spielers. Ein
funktionierender Weg wird als Sicherung gespeichert. Ist der Weg
kaputt, etwa weil ein Umbau nicht fertig wurde, legt das Spiel die
letzte Sicherung zurück aufs Feld. Kacheln, die nicht zur Sicherung
gehören, werden dabei abgeräumt und wandern in den Vorrat zurück,
fehlende Kacheln werden aus dem Vorrat wieder gelegt. So steht kein
Spieler einer Welle ohne Weg gegenüber, und ein abgebrochener Umbau
kostet kein Material.

![](GDD_Rollback.png){width="6.3in"}

Abbildung Weg-Sicherung beim Wellenstart

# Türme

Türme sind keine Gebäude, sondern Figuren. Gebaut wird immer zuerst
der Villager, ein Bürger ohne Beruf, der als einfacher Turm bereits
mitkämpft. Sein Upgrade ist eine Ausbildung. Der Villager entscheidet
sich für eine von vier Klassen, und erst die Klasse bestimmt die
Rolle im Kampf. Die folgenden Abschnitte beschreiben den Towerbau,
das Klassensystem und die vier Klassen im Einzelnen.

## Towerbau

Türme stehen nie auf Wegkacheln, sondern auf der freien Fläche neben
dem Weg. Gebaut, ausgebildet und hochgestuft wird jederzeit, auch
mitten im Kampf. Ein Turm kann abgerissen werden und erstattet dann
einen Teil seines Preises, als Richtwert 70 Prozent.

## Klassensystem

Die Ausbildung passiert am stehenden Turm. Sein Panel bietet die
vier Klassen mit ihren Preisen zur Wahl, und mit der Entscheidung
wird aus dem Villager die gewählte Figur.

![](GDD_Turmpanels.png){width="6.3in"}

Abbildung Turm-Panel vor und nach der Ausbildung

Jede Klasse levelt in Stufen, als Richtwert bis Stufe 5. Eine höhere
Stufe macht dieselbe Figur besser, mehr Schaden, etwas mehr
Reichweite, und auf höheren Stufen wächst auch die Besonderheit der
Klasse mit. Bau, Ausbildung und Stufen kosten Gold, die Preise
werden in den Spieltests eingestellt. Die Rollen der vier Klassen
greifen ineinander, kein Turm trägt eine Verteidigung allein.

![](GDD_Klassenbaum.png){width="6.3in"}

Abbildung Villager und die vier Klassen

Weitere Klassen wie Mönch, Paladin oder Assassine und ein
Skill-System, das die Stufen ersetzt, sind für die Zeit nach dem
Release angedacht und stehen unter „Ziel und Umfang".

## Krieger

Der Krieger schlägt selten, aber sehr hart, und ist der Spezialist
gegen zähe Einzelziele. Gegen Bosse und andere Monster mit viel
Leben ist er die erste Wahl, und seine Stufen erhöhen vor allem den
Schaden des einzelnen Schlags.

## Magier

Der Magier trifft Gruppen mit Flächenschaden bei langsamem Takt. Er
ist die Antwort auf Massen-Sends, denn jeder Treffer wirkt auf alle
Monster in seinem Wirkungsbereich. Auf höheren Stufen wächst neben
dem Schaden auch die Fläche.

## Druide

Der Druide verlangsamt Monster mit seinen Treffern, macht aber
selbst wenig Schaden. Sein Wert liegt im Zusammenspiel, ein Druide
vor dem Krieger hält Monster länger in dessen Reichweite. Auf
höheren Stufen verlangsamt er stärker.

## Archer

Der Archer schießt Kettenpfeile, deren Treffer auf nahe Monster
überspringen. Damit trifft er mehr Ziele als der Krieger und
schießt öfter als der Magier, und er nimmt die kleinen Grüppchen
auseinander, für die sich der Flächenschaden noch nicht lohnt.

# Senden

Das Senden ist der Angriff von Pathmakers TD. Monster werden im
Sendegebäude gegen Gold gekauft und landen im Sende-Pool des
Gegners, mit dem nächsten Wellenstart laufen sie dort los. Wann die
Welle startet, regelt die Kern-Schleife, und dass jeder Send das
eigene Einkommen dauerhaft erhöht, beschreibt das Kapitel
Wirtschaft. Die folgenden Abschnitte beschreiben die Bremse des
Sendens und die feste Richtung, in der geschickt wird.

## Sende-Bremse

Das Senden hat eine eingebaute Bremse. Jeder Monstertyp hat einen
eigenen Vorrat, als Richtwert 10 Stück, der sich alle 5 Sekunden um
eins auffüllt. Gesendet wird aus diesem Vorrat. Wer ihn leert, muss
warten, auch wenn das Gold noch reicht. Ohne diese Bremse könnte ein
Spieler sein gesamtes Gold in einem Schlag ausgeben und eine
Verteidigung überrennen, bevor sie je gefordert war. Mit der Bremse
bleibt der große Angriff möglich, aber er muss über mehrere Wellen
angespart werden und kündigt sich an.

Die teuerste Sende-Stufe kostet grob das Achtfache der günstigsten,
die genauen Preise sind Richtwerte und werden in den Spieltests
eingestellt.

![](GDD_Sendegebaeude.png){width="6.3in"}

Abbildung Sende-Panel mit Monster-Raster

## Sende-Ring

Das Senden kennt keine Zielwahl. Die Spieler stehen in einer festen
Reihenfolge, die der Anordnung der Gebiete im Uhrzeigersinn folgt,
und jeder schickt immer an den Nächsten. Scheidet ein Spieler aus,
rückt dessen Nachfolger als Ziel nach. So hat jeder Spieler genau
einen Angreifer und genau ein Ziel. Das hält das Balancing
überschaubar und verhindert, dass sich mehrere Spieler auf einen
stürzen. Wer allein spielt, schickt an sich selbst. Die gesendeten
Monster kommen ins eigene Gebiet, und Senden bleibt auch solo eine
echte Entscheidung zwischen Einkommen und Risiko.

![](GDD_Sendering.png){width="6.3in"}

Abbildung Sende-Ring und Nachrücken

# Monster

Das Sende-Sortiment umfasst 16 Monstertypen, zwölf normale und vier
Bosse, mit aufsteigenden Sende-Preisen. Die einzelnen Monster werden
während der Entwicklung entworfen und in den Spieltests eingestellt,
das GDD legt nur die Struktur fest. Alle Monster haben feste Werte
und werden nicht von selbst stärker. Dass die Wellen wachsen, liegt
allein am steigenden Einkommen der Spieler, die mehr und teurere
Monster schicken.

## Normale

Die zwölf normalen Typen unterscheiden sich über je eine eigene
Besonderheit, etwa mehr Leben oder höheres Tempo. Auch eine
besondere Fähigkeit ist möglich, aber kein Muss, die meisten
Normalen tragen schlicht andere Werte.

## Bosse

Die vier Bosse sind deutlich stärker und deutlich teurer als die
normalen Typen. Jeder Boss trägt zusätzlich einen eigenen
Spezial-Skill, der über das Monster selbst hinauswirkt oder extrem
ausschlägt, etwa eine Aura für die Monster um ihn oder extremes
Tempo. Bosse sollen schwer zu erkaufen sein, und wer sie senden
kann, soll den Verteidiger ernsthaft fordern. Gedacht sind sie als
Druckmittel, das gut kombiniert mit normalen Sends dafür sorgt,
dass Monster durchkommen. Der teuerste Boss ist der schwerste
Gegner des Spiels.

![](GDD_Monstertypen.png){width="6.3in"}

Abbildung Normale und Bosse

## Laufregeln

Alle Monster laufen vom Portal ihres Gebiets zum Kristall und
bleiben dabei auf den Wegkacheln. Sie nehmen immer den kürzesten
Weg. Gabelt sich der Weg in zwei gleich lange Äste, teilen sich die
Monster strikt abwechselnd auf, eines links, eines rechts. Ein
längerer Ast wird dagegen nie belaufen, eine Gabelung lohnt sich
also nur, wenn beide Äste gleich weit zum Ziel führen.

Fliegende Gegner gibt es bewusst nicht. Der Weg ist die
Verteidigung, und ein Gegner, der ihn ignoriert, würde den Kern des
Spiels aushebeln.

# Benutzeroberfläche

Die Oberfläche von Pathmakers TD bleibt bewusst schlank. Im Match
zeigt ein HUD die Lage, alles Weitere wohnt in Panels direkt an den
Gebäuden und Türmen, und die Menüfolge davor und danach ist kurz.
Die folgenden Abschnitte beschreiben das HUD, das Panel-Muster, die
Menüfolge, die Hilfen im Solo-Spiel und die Barrierefreiheit.

## HUD

Das HUD im Match ist in vier Zonen geteilt. Oben links sitzt das
Spielerprofil, zum Release nur der eigene Name, daneben öffnet ein
Zahnrad-Knopf das Ingame-Menü. Oben mittig zeigt ein Phasen-Feld,
ob gerade Bauphase oder Wellenphase ist, dazu den Timer und die
Rundennummer. Oben rechts stehen die Ressourcen, Gold, Diamanten,
Kachel-Vorrat und Leben, dazu das Einkommen mit seiner
30-Sekunden-Uhr. Unten mittig liegt die Quick-Slot-Leiste mit fünf
Slots, dem Laufbefehl und den Baumodi Kacheln legen, Türme bauen,
Senden und Abreißen, bedient per Klick oder Zifferntaste. Die
gehaltene Tab-Taste blendet die Spiel-Statistik ein, dort stehen
die Daten aller Spieler, allen voran ihre Leben.

![](GDD_HUD.png){width="6.3in"}

Abbildung HUD mit vier Zonen und Quick-Slots

Welche Monster ein Gegner einem geschickt hat, zeigt das Spiel
bewusst nicht an. Was mit dem Wellenstart ankommt, bleibt bis dahin
eine Überraschung. Die einzige Ausnahme ist der Boss: Ein eigener
Klang und Effekt beim Wellenstart kündigen an, dass etwas Großes
kommt, ohne zu verraten, was noch dabei ist.

## Panels

Panels folgen einem festen Muster. Jedes hat einen Titel, ein
Schließen-Kreuz, einen Bild-Slot und eine Infobox, und Karten im
Panel aktualisieren beim Anwählen Bild und Infotext. Das Turm-Panel
zeigt die Figur mit ihren Werten und trägt die Knöpfe für
Ausbildung, Stufe und Abriss, beim Anwählen einer Ausbildung erklärt
die Infobox die Klasse. Das Sende-Panel trägt eine Kurzerklärung und
die Monster-Karten mit Bild und Preis, die Infobox zeigt zum
angewählten Monster Werte, Fähigkeit, Einkommen und Kosten. Das
Minen-Panel verkauft Kacheln und Arbeiter nach demselben Muster.
Mine und Sende-Gebäude werden jederzeit direkt mit der Maus bedient,
ohne dass die Figur hinlaufen muss. Wie die Panels aussehen, zeigen
die Abbildungen in den Kapiteln Wirtschaft, Türme und Senden.

## Menüfolge

Die Menüfolge ist kurz. Hauptmenü (Spielen, Einstellungen, Beenden),
eine Lobby mit Join-Code (der Host erstellt die Partie, Mitspieler
treten per Code bei, wer allein spielt, startet direkt), die Partie
mit ihrem Ingame-Menü (Weiterspielen, Einstellungen, zurück ins
Hauptmenü) und am Ende der Endbildschirm mit der Platzierung und
einer Statistik-Tabelle der Partie, nach einer Solo-Partie mit der
erreichten Runde. Vom Endbildschirm geht es zurück ins Hauptmenü.

## Solo-Hilfen

Wer allein spielt, bekommt zusätzliche Hilfen, mehr Tooltips,
Tutorial-Hinweise und zusätzliche Anzeigen, etwa welche Kacheln die
Monster belaufen werden.

## Barrierefreiheit

Barrierefreiheit ist ein erklärtes Ziel. Wichtige Zustände sollen
nie allein an der Farbe hängen, sondern ein zweites Merkmal tragen,
Form oder Text. Der Entwickler ist selbst farbenblind und prüft
jede Anzeige daran.

# Persistenz

Jede Partie steht für sich. Zwischen den Partien bleiben nur die
Einstellungen erhalten, es gibt keine Freischaltungen, keinen
Spielerfortschritt, kein Inventar und keine Charakterwerte. Auch
eine gespeicherte Bestmarke gibt es zum Release bewusst nicht.
Laufende Partien werden nicht gespeichert, eine Partie wird zu Ende
gespielt oder verlassen. Spielerprofil, Speicherstände und weitere
Ausbauten dieser Art stehen im Abschnitt „Nach dem Release" unter
„Ziel und Umfang".

# Audio und Musik

Die Musik bleibt ruhig und freundlich. Es gibt ein Stück für das
Hauptmenü und eine Hintergrund-Musik für die Partie. Ob die
Wellenphase eine schnellere, dramatischere Variante bekommt, wird im
Spieltest entschieden. Deutlich hörbar sind dafür die Ereignisse,
jede wichtige Aktion hat ihren Klang. Die Klänge kommen aus freien
Audio-Bibliotheken und werden während der Entwicklung ausgewählt.

Die folgende Übersicht zeigt, wofür Klänge gebraucht werden, zum
Release sind das rund 30 Einzelklänge:

| Bereich | Klänge |
|---|---|
| Musik | Menü-Titel, Spiel-Hintergrund, Wellenphasen-Variante (offen) |
| Oberfläche | Button-Klick, Panel öffnen und schließen, Ladebildschirm |
| Runde | Bauphasen-Start, Wellenstart, Boss-Ankündigung beim Wellenstart, Timer-Countdown, Sieg, Niederlage, Spieler ausgeschieden |
| Senden | Monster in den Pool legen |
| Monster | Idle-Laute, Sterben, Treffer am Kristall |
| Bauen | Kachel setzen und abreißen, Turm setzen und abreißen, Ausbildung, Stufenaufstieg |
| Kampf | Schuss je Klasse, Fähigkeiten-Effekte |
| Wirtschaft | Einkommens-Auszahlung, Gold-Gutschrift beim Kopfgeld, Arbeiter in der Mine, Abgabe am Sendegebäude, Kauf abgelehnt |
| Figuren | Klick-Feedback und Idle-Laute von Baumeister, Arbeitern und Gebäuden |
| Welt | Wasser am Fluss, Wind in den Bäumen |

  : []{#_Ref_Tab_1 .anchor}Tabelle Klang-Übersicht

# Vergleichbare Produkte und Referenzen

Pathmakers TD steht in der Tradition der Karten Wintermaul Wars (o. A., o. J.) und Legion TD (Batas, 2009) für
Warcraft 3 (Blizzard Entertainment, 2002). Von Wintermaul Wars übernimmt es das
Wellenmodell: Es gibt keine automatischen Wellen, jede Welle besteht
aus den Monstern, die die Spieler einander schicken. Von Legion TD
stammt das Einkommens-Modell, in dem jeder Send das eigene Einkommen
dauerhaft erhöht. Von beiden unterscheidet es sich an zwei Stellen:
Der Weg wird nicht durch Turm-Mauern geformt oder vorgegeben,
sondern aus Kacheln frei verlegt und ist selbst Teil der
Verteidigung, bezahlt aus einer eigenen Ausbau-Währung. Und gespielt
wird nicht aus der Befehlssicht, sondern mit einer eigenen Figur
mitten im Gebiet.

Beide Karten stammen nicht aus einem Studio, sondern aus der
Spielerschaft von Warcraft 3, die mit dem mitgelieferten
Karten-Editor eigene Spielmodi baute und über die Online-Lobbys
verbreitete. Genres wie Tower Defense sind in dieser Szene groß
geworden, und einzelne Karten wurden später zu eigenständigen
Spielen, Legion TD etwa zu Legion TD 2 (AutoAttack Games, 2021).

Unter den neueren Spielen teilen drei je einen Baustein: Isle of
Arrows (Gridpop, 2022) legt Wege aus Kacheln, zieht sie aber zufällig wie in einem
Brettspiel und bleibt ein Solo-Spiel. In Rogue Tower (Die of Death Games, 2022) wächst der Weg
von selbst und wird nur in der Richtung gelenkt, nicht frei verlegt.
Thronefall (Grizzly Games, 2024) spielt sich ähnlich entspannt mit einer eigenen Figur,
die baut und verteidigt, kennt aber keinen Wettstreit unter
Spielern. Die Kombination aus Wettstreit-Senden, eigener Spielfigur
und dem frei verlegten Weg als halber Verteidigung ist in dieser
Form nicht besetzt.

# USP

Drei Dinge machen Pathmakers TD besonders. Erstens ist der Weg die
halbe Verteidigung. Das eigene Layout entscheidet mehr als jeder
einzelne Turm, denn wer seinen Weg klug an den Türmen vorbeiführt,
holt aus demselben Gold mehr Schaden heraus. Zweitens hängt an jedem
Goldstück dieselbe Entscheidung zwischen Angriff, Verteidigung und
Sparen. Jeder Angriff ist zugleich eine Investition ins eigene
Einkommen, füttert aber über das Kopfgeld die Kasse des Gegners.
Drittens wird schnelles Spielen belohnt. Wer sein Gebiet früh
leerkämpft, betritt seine Bauphase sofort und baut ohne Uhr weiter,
während die anderen noch kämpfen.

# Zielpublikum

Pathmakers TD richtet sich an Spieler, die Tower Defense mögen und
im Wettstreit mit Freunden mehr sehen als im Alleinspiel. Partien
dauern um die halbe Stunde und laufen mit zwei bis vier Spielern per
Join-Code. Die zweite Gruppe sind Tüftler, die im Solo-Modus Layouts
und Strategien
ausprobieren und ihre beste Runde jagen. Der freundliche Look und
die einfache Steuerung halten die Einstiegshürde niedrig. Vorwissen
aus anderen Tower-Defense-Spielen hilft, ist aber nicht nötig.

# Ziel und Umfang

Ziel ist eine vollständig spielbare, releasefähige erste Version,
veröffentlicht als Early Access. Sie umfasst eine Karte mit vier
Gebieten, den Villager mit vier Klassen und Stufen bis 5, dazu 16
Monstertypen, Partien für zwei bis vier Spieler per Join-Code und
den Solo-Modus. Dieser Umfang ist bewusst klein geschnitten, alles
Weitere ist modular erweiterbar.

## Asset-Bedarf

Für den Early-Access-Umfang werden folgende Assets gebraucht. Der Prototyp läuft mit Platzhaltern, darunter eine Gras-Textur
(freestylized, o. J.) und eine Stein-Textur (ambientCG, o. J.). Die echten Assets kommen in Alpha
und Beta: Gesucht wird in verschiedenen Stores nach frei
lizenzierten CC0-Packs, dazu entstehen eigene Inhalte, wo Suchen
länger dauert als Selbermachen.

| Bereich | Bedarf | Quelle (geplant) |
|---|---|---|
| Welt | Terrain-Texturen für Gras, Stein, Wald und Fluss, dazu Bäume und Felsen | freie CC0-Packs |
| Gebäude | Mine, Sende-Gebäude, Portal, Ziel-Kristall | freie CC0-Packs |
| Figuren | Baumeister, Villager, Arbeiter und die vier Wächter-Klassen Krieger, Magier, Archer und Druide | freie CC0-Packs |
| Monster | 16 Typen, davon 12 normale und 4 Bosse | freie CC0-Packs |
| Effekte | Treffer am Kristall, Schuss und Fähigkeit je Klasse, Bauen und Abriss | freie CC0-Packs oder selbst in Unity erstellt |
| Oberfläche | Icons, Panel-Rahmen, Schrift | selbst erstellt |
| Audio | rund 30 Einzelklänge laut Sound-Tabelle, Menü- und Spiel-Musik | freie Sound-Bibliotheken |

  : []{#_Ref_Tab_2 .anchor}Tabelle Asset-Bedarf

## Nach dem Release

Pathmakers TD soll nach dem Early Access weiterwachsen. Geplant
sind:

- eine Twitch-Anbindung, bei der Zuschauer das Senden beeinflussen,
  später weitere Stream-Funktionen
- das Skill-System, das die Turm-Stufen ersetzt, zwei bis drei
  wählbare Fähigkeiten je Klasse, einzeln levelbar
- weitere Klassen wie Mönch, Paladin oder Assassine
- Kachel-Upgrades und der Verkauf von Kacheln
- ein Spielerprofil mit ausführlichen Statistiken, das die eigene
  Spielfigur sichtbar repräsentiert, dazu Skins
- das Speichern von Solo-Partien, für den Mehrspieler noch offen
- die Live-Ansicht in den Panels, eine zweite Kamera auf
  aufgestellte Figuren statt statischer Bilder
- ein Text-Chat in Lobby und Partie

Lose Ideen ohne festen Plan sind ein Turnierformat, Achievements,
saisonale Events mit eigenen Skins, ein kleines Level-System im
Spielerprofil, unsichtbare Gegner mit einem Aufdecker-Turm und eine
kleine Hintergrundgeschichte.

# Zeitplan

Der Zeitplan folgt den festen Abgabeterminen des Semesters. Jeder
Meilenstein ist rund eine Woche vor seinem Abgabetermin fertig, die
letzte Woche ist Reserve für Unvorhergesehenes. Gerechnet ist der
Plan auf rund 24 Arbeitsstunden pro Woche, kurze Einheiten an
Werktagen und lange am Wochenende. In den Ferienwochen nach
Weihnachten steigt die Kapazität auf rund 30 Stunden pro Woche. Was
einen Meilenstein zu sprengen droht, fällt in den Abschnitt „Nach
dem Release", statt den Plan zu kippen.

| Meilenstein | Zeitraum | Fertig | Abgabe | Präsentation |
|---|---|---|---|---|
| 1 · Spieleprototyp und Game Pitch | bis 27.11.2026 | 20.11.2026 | 27.11.2026 | 03.12.2026 |
| 2 · Projektplanung | 28.11. bis 18.12.2026 | 11.12.2026 | 18.12.2026 | entfällt |
| 3 · Alpha | 28.11.2026 bis 08.01.2027 | 26.12.2026 | 08.01.2027 | 14.01.2027 |
| 4 · Beta | 27.12.2026 bis 29.01.2027 | 22.01.2027 | 29.01.2027 | 04.02.2027 |
| 5 · Goldmaster | 23.01. bis 12.02.2027 | 05.02.2027 | 12.02.2027 | 18.02.2027 |

  : []{#_Ref_Tab_3 .anchor}Tabelle Meilensteine und Termine

![](GDD_Gantt_Zeitplan.png){width="6.3in"}

Abbildung Zeitplan der Meilensteine

## Meilenstein 1: Spieleprototyp und Game Pitch

Fertig 20.11.2026, Abgabe 27.11.2026, Präsentation 03.12.2026.
Ziel: Die Kern-Schleife ist testbar, die Erkenntnisse daraus sind
dokumentiert, die Spielidee steht als Dokument und Präsentation.

- Bau-Raster und Wegbau mit Kachel-Vorrat bis 08.11.
- Wirtschaft und Senden (Gold, Einkommen, Sende-Gebäude) bis 15.11.
- Erster Wächter-Turm, damit ist die Kern-Schleife testbar,
  bis 17.11.
- Design-Runde und Überarbeitung des Prototyps, die 16 Monster-Typen
  als Platzhalter, bis 25.11.
- Abgabepaket: Spieltests über das Netz, Erkenntnis-Dokument,
  spielbarer Build, aufgeräumte Projektdateien, dieses Dokument und
  die Pitch-Folien bis 27.11.

## Meilenstein 2: Projektplanung

Fertig 11.12.2026, Abgabe 18.12.2026. Ziel: ein benotbarer
Projektplan mit Umfang, Aufgaben und Terminen. Reine
Planungs-Etappe, der Alpha-Bau läuft parallel.

- Pitch-Präsentation am 03.12. halten und das Feedback sammeln.
- Feedback in dieses Dokument einarbeiten bis 07.12.
- Aufgabenplan mit Umfang, Aufgaben und Terminen, dazu die Schätzung
  gegen die gemessene Zeit („Plan gegen Wirklichkeit") bis 11.12.

## Meilenstein 3: Alpha

Fertig 26.12.2026, Abgabe 08.01.2027, Präsentation 14.01.2027.
Ziel: Der Kern ist vollständig und spielbar, Sieg und Niederlage
funktionieren, erste Oberfläche, erstes Audio-Feedback und ein
erstes Asset sind drin.

- Sieg und Niederlage (Leben auf null scheidet aus, der letzte
  Spieler gewinnt) bis 06.12.
- Einkommens-Schleife rund, damit ist die Kern-Schleife vollständig,
  bis 13.12.
- Erste Oberfläche, erstes Audio-Feedback, ein erstes echtes Asset
  als Test der Pipeline bis 20.12.
- Feinschliff an den Systemen aus dem Prototyp, laufend neben den
  neuen Bausteinen.
- Härtetest mit vier Spielern über das Netz, Aufräum-Durchgang im
  Code, Abgabepaket (Build, Ist-Soll-Präsentation, Stand dieses
  Dokuments mit markierten Änderungen) bis 26.12.

## Meilenstein 4: Beta

Fertig 22.01.2027, Abgabe 29.01.2027, Präsentation 04.02.2027.
Ziel: Feature-Complete, der Content ist vollständig, Grafik, Sound
und Oberfläche sind eingebaut. Danach nur noch Fehlerbehebung und
Feinschliff. Bauzeit sind die Ferien.

- Design-Runde für die Oberfläche, danach die Umsetzung bis 03.01.
- Welt und Modelle integrieren (die 16 Monster, die Wächter-Figuren,
  die Gebäude) bis 10.01.
- Alle vier Wächter-Klassen spielbar mit ihren Stufen, damit ist der
  Content vollständig, bis 17.01.
- Weitere Assets einbauen und laufender Feinschliff an Spielgefühl
  und Darstellung.
- Grundvertonung, Tests mit fremden Testern und das Abgabepaket
  bis 22.01.

## Meilenstein 5: Goldmaster

Fertig 05.02.2027, Abgabe 12.02.2027, Präsentation 18.02.2027.
Ziel: komplett spielbar und veröffentlichbar, der Code aufgeräumt
und wartbar. Nichts Neues mehr.

- Balancing-Messrunden (Preise, Startwerte, Einkommen, Stufen-Werte)
  bis 30.01.
- Feinschliff und Code-Aufräumen nach einheitlichen Konventionen
  bis 03.02.
- Finale Fassung dieses Dokuments und das Abgabepaket bis 05.02.

## Plan gegen Wirklichkeit

Jedes Arbeitspaket bekommt eine Schätzung in Arbeitsstunden. Die
echte Zeit wird während der Arbeit mit einem Zeiterfassungs-Werkzeug
gemessen und nachgetragen, die Abweichung kalibriert die nächsten
Schätzungen. Geeicht sind die Werte an Meilenstein 1: Dort sind bis
zur Abgabewoche bereits rund 85 Stunden gemessen, hochgerechnet
landet der Meilenstein bei etwa 100 Stunden. Die Stunden je
Meilenstein:

| Meilenstein | Geplant | Reserve | Zusammen |
|---|---|---|---|
| 1 · Prototyp und Game Pitch | 104 h | 0 h | 104 h |
| 2 · Projektplanung | 14 h | 24 h | 38 h |
| 3 · Alpha | 82 h | 60 h | 142 h |
| 4 · Beta | 112 h | 24 h | 136 h |
| 5 · Goldmaster | 46 h | 24 h | 70 h |
| Summe | 358 h | 132 h | 490 h |

  : []{#_Ref_Tab_4 .anchor}Tabelle Stunden je Meilenstein

Verplant sind damit rund 358 Stunden, das entspricht dem normalen
Wochentakt. Dazu kommen 132 Stunden unverplante Reserve vor den
Abgaben, der größte Teil davon in den Ferienwochen vor der
Alpha-Abgabe. Nur bei Meilenstein 1 ist die letzte Woche bereits mit
dem Abgabepaket verplant, dort steht deshalb keine Reserve. Der
engste Abschnitt ist der Dezember, in dem
Projektplanung und Alpha parallel laufen. Wird er eng, rutscht
zuerst die Feinschliff-Arbeit in die Reservewochen, denn sie hat
keinen festen Umfang und gefährdet keine Abgabe-Kriterien.

| Arbeitspaket | Geschätzt | Gemessen |
|---|---|---|
| M1 · Raster und Wegbau | 22 h | wird nachgetragen |
| M1 · Wirtschaft und Senden | 26 h | wird nachgetragen |
| M1 · Erster Wächter-Turm | 10 h | wird nachgetragen |
| M1 · Design-Runde und Überarbeitung | 26 h | wird nachgetragen |
| M1 · Abgabepaket samt diesem Dokument | 20 h | wird nachgetragen |
| M2 · Feedback einarbeiten | 5 h | offen |
| M2 · Aufgabenplan | 9 h | offen |
| M3 · Sieg und Niederlage | 18 h | offen |
| M3 · Einkommens-Schleife rund | 18 h | offen |
| M3 · Oberfläche, Audio, erstes Asset | 22 h | offen |
| M3 · Feinschliff Prototyp-Systeme | 10 h | offen |
| M3 · Härtetest und Abgabepaket | 14 h | offen |
| M4 · UI-Runde und Umsetzung | 24 h | offen |
| M4 · Welt und Modelle | 24 h | offen |
| M4 · Vier Wächter-Klassen | 28 h | offen |
| M4 · Weitere Assets und Feinschliff | 16 h | offen |
| M4 · Vertonung, Tester, Abgabepaket | 20 h | offen |
| M5 · Balancing-Messrunden | 18 h | offen |
| M5 · Feinschliff und Code-Aufräumen | 18 h | offen |
| M5 · Finale Fassung und Abgabepaket | 10 h | offen |

  : []{#_Ref_Tab_5 .anchor}Tabelle Arbeitspakete mit Schätzung und Messung

# Technische Daten

Zielplattform ist der PC. Gespielt wird online mit zwei bis vier
Spielern: Die Verbindung läuft über einen Relay-Dienst mit
Beitritts-Code, ein eigener Server ist nicht nötig, ein Spieler ist
zugleich der Host der Partie. Der Solo-Modus läuft ohne Verbindung.
Die Hardware-Anforderungen bleiben bescheiden, der stilisierte
Low-Poly-Look hält das Spiel auch auf schwächeren Rechnern
lauffähig. Genaue Mindestanforderungen werden am Ende der
Entwicklung gemessen statt geschätzt.

Diese Angaben beschreiben den Early-Access-Stand. Nach dem Release
kommen für Spielerprofil und Käufe eigene Online-Dienste dazu. Das
Spiel selbst bleibt beim Client-Host-Modell, nur Profil- und
Kaufdaten laufen dann über einen eigenen Dienst.

# Entwicklungsumgebung

Das Spiel entsteht in Unity (Unity Technologies, 2026a) mit C#. Die Wahl fiel auf Unity aus drei
Gründen: Der Mehrspieler-Unterbau stand dort aus früheren Projekten
bereits und ist erprobt, C# ist vertraut, und das Angebot an frei
lizenzierten Assets ist groß. Dieser Unterbau umfasst Netcode for
GameObjects (Unity Technologies, 2026b) mit Relay und Beitritts-Code, Lobby und netzsynchrones
Laden, getestet über getrennte Netze. 3D-Assets, Musik und Sounds kommen
aus fertigen, frei lizenzierten Packs. Eigene Inhalte entstehen bei
Bedarf in Blender (Blender Foundation, 2026). Die Versionsverwaltung läuft über Git (Git, 2026), die
Arbeitszeit wird mit Grindstone (Epiforge, o. J.) je Arbeitspaket erfasst.

# Vorgehensweise und Qualitätssicherung

Pathmakers TD ist ein Ein-Personen-Projekt: Design und Code liegen
in einer Hand. Gebaut wird System für System. Jeder Baustein wird
gebaut, in kleinen Zwischentests geprüft und dokumentiert, erst dann
beginnt der nächste. So gibt es zu jedem Zeitpunkt einen
funktionierenden Stand statt vieler halbfertiger Baustellen.

Design-Entscheidungen werden mit Begründung festgehalten, dieses
Dokument wird laufend nachgeführt, und der Umfang der ersten Version
bleibt bewusst klein. Vier Dinge sind die Messlatte jeder Fassung:
klarer Fokus, spürbares Gameplay-Feedback, einheitlicher Stil und
passender Sound. Balance-Werte des Wettrüstens, von den
Startvorräten bis zu den Einkommens-Werten, werden in Test-Plays mit
anderen Spielern gemessen statt geschätzt. Getestet wird doppelt, im
Mehrspieler über das echte Netz und allein im Solo-Modus. Die
gemessenen Arbeitszeiten fließen in den Abschnitt „Plan gegen
Wirklichkeit" im Zeitplan ein. Bei Assets zählen drei Prüfungen vor
dem Einsatz: die Lizenz, die Passung zum Stil und der Preis.

# Quellenverzeichnis

Stand 16.12.2026. Alle Abbildungen in diesem Dokument sind selbst erstellt. Weitere Fremdquellen werden beim Einbau eingetragen.

ambientCG, o. J. *Tiles144*. [online] Verfügbar unter: https://ambientcg.com/view?id=Tiles144 [Zugegriffen 26.10.2026].

AutoAttack Games, 2021. *Legion TD 2*. [PC-Spiel] Tampa: AutoAttack Games.

Batas, B., 2009. *Legion TD*. [Warcraft-3-Karte, PC] Irvine: Blizzard Entertainment (Battle.net).

Blender Foundation, 2026. *Blender* (5.1). [Computerprogramm] Amsterdam: Blender Foundation. Verfügbar unter: https://www.blender.org [Zugegriffen 16.12.2026].

Blizzard Entertainment, 2002. *Warcraft III: Reign of Chaos*. [PC-Spiel] Irvine: Blizzard Entertainment.

Die of Death Games, 2022. *Rogue Tower*. [PC-Spiel] Die of Death Games.

Epiforge, o. J. *Grindstone*. [Computerprogramm] Epiforge.

freestylized, o. J. *Grass 05*. [online] Verfügbar unter: https://freestylized.com/material/grass_05/ [Zugegriffen 11.08.2026].

Git, 2026. *Git* (2.54). [Computerprogramm] Software Freedom Conservancy. Verfügbar unter: https://git-scm.com [Zugegriffen 16.12.2026].

Gridpop, 2022. *Isle of Arrows*. [PC-Spiel] Gridpop.

Grizzly Games, 2024. *Thronefall*. [PC-Spiel] Grizzly Games.

miHoYo, 2020. *Genshin Impact*. [PC-Spiel] Shanghai: miHoYo.

o. A., o. J. *Wintermaul Wars*. [Warcraft-3-Karte, PC] Irvine: Blizzard Entertainment (Battle.net).

Unity Technologies, 2026a. *Unity* (6000.3.26f1). [Computerprogramm] San Francisco: Unity Technologies. Verfügbar unter: https://unity.com [Zugegriffen 16.12.2026].

Unity Technologies, 2026b. *Netcode for GameObjects* (2.13.3). [Computerprogramm] San Francisco: Unity Technologies. Verfügbar unter: https://docs-multiplayer.unity3d.com [Zugegriffen 16.12.2026].

<!-- abgabe-ende -->

# Offene Design-Fragen

*(Sammelliste, jede Frage steht auch in ihrem Kapitel)*

- Ob die Wellenphase eine eigene Musik-Variante bekommt („Audio und
  Musik", entscheidet der Spieltest).
- Ob Mehrspieler-Partien nach dem Release speicherbar werden („Ziel
  und Umfang" → „Nach dem Release").
- Wofür Diamanten außer Kacheln, Arbeitern und Minen-Upgrades noch
  gut sind, damit die Mine auch spät im Spiel attraktiv bleibt
  *(Isor, 2026-12-31; steht vorerst nur hier, das Kapitel „Zwei
  Währungen" ist unverändert)*. Isors Idee,
  nicht entschieden und für viel später: Der Wechsel in eine andere
  Klasse kostet Diamanten (Villager zu Mage, später Mage zu Fire
  Mage), die Upgrades innerhalb der Klasse kosten weiter Gold. So
  wären beide Währungen verknüpft. Bis dahin gilt der Stand vom
  2026-12-30, dort kostet die Klassenwahl Gold.
  Verwandt sind die Spezialklassen nach der Uni (DECISIONS →
  „2026-12-30 — Turm-Panel: ein Panel, Ansichten Villager und
  Klasse").

# Entwurf

*(2026-10-12, Isors Grundidee aus der Ideen-Vergleichsrunde — roh,
bindet nichts)*

- 3D-Welt, Figur in dritter Person, Kamera schräg von oben.
- Feste Start- und Endpunkte; die Monster laufen vom Start zum Ziel und
  dürfen nur auf Wegkacheln laufen.
- Den Weg baut der Spieler selbst: Wegkacheln werden abgebaut oder als
  Belohnung verdient und nach und nach verlegt; über das Layout findet
  man eigene Strategien.
- Gegner-KI im Kern nur eine: von A nach B auf den Kacheln. An
  Gabelungen teilt sich die Gruppe (etwa 50:50 oder zufällig).
- Die Figur läuft selbst hin, legt Wege, baut Türme und rüstet sie auf.
- Multiplayer denkbar: größeres Spielfeld, das man als Team bebauen
  muss.
- Wellensystem wie in einer klassischen Tower Defense.
- Isors Einschätzung: geringer in der Umsetzung, flexibel, leicht um
  Content erweiterbar, trägt schon mit minimalistischen Systemen.
- Referenz-Kandidaten (Claude, unbestätigt): Isle of Arrows
  (Weg-Kacheln und Türme auf einer Insel), Rogue Tower (Pfad wächst
  pro Welle, aber automatisch), Thronefall (minimalistisches 3D, Figur
  läuft herum und baut), Maze-TDs aus Warcraft 3 (Weg durch Bauen
  formen). Die Kombination aus Koop, eigener Figur und Weg als
  Ressource wirkt unbesetzt — bei der Recherche prüfen.
- Art-Kandidat: Kenney Tower Defense Kit (frei, Kacheln und Türme).
- *(2026-10-16)* Senden-Vorbilder von Isor benannt: Wintermaul Wars
  (Warcraft-3-Mod, sein Haupt-Vorbild) und Legion TD. Vorgemerkt für
  „Vergleichbare Produkte und Referenzen" — dort offensiv nennen:
  steht in der Tradition von X, unterscheidet sich durch Y.
- *(2026-10-16)* Beschleunigung übriger Monster gegen zähe
  Kampfphasen (Claudes Vorschlag) von Isor vorerst herausgenommen;
  nur wieder prüfen, falls Playtests Endlos-Runden zeigen.
- *(2026-10-17)* Thema-Kapitel entschieden: Stil stilisiert mit
  Toon-Shading, Türme als Wächter-Figuren, bewusst keine Story.
  Asset-Kandidaten dazu, alle frei: Quaternius-Monster-Packs (CC0,
  animiert) für die Gegner, Bug Knight Tower Defense Pack (itch.io,
  frei gegen Namensnennung, cel-shaded) für die Wächter, Kenney
  Tower Defense Kit (CC0) für Kacheln und Umgebung. Der eigene
  Toon-Shader (Semesterziel) soll die Mischung vereinheitlichen.
- *(2026-10-17)* Wellenmodell klargestellt: keine automatischen
  Wellen, die Wellen bestehen aus den Sends der Spieler
  (Wintermaul-Modell). Dazu entschieden: ein Timer (Income bei Timer
  null), Gold-Startvorrat gegen Früh-Rush, feste Monster-Werte
  (Eskalation nur übers Einkommens-Wettrüsten), Passivität wird
  bewusst allein über die Wirtschaft bestraft.
- *(2026-10-17)* Verifizierte Quellen fürs spätere Quellenverzeichnis
  (Recherche zum Referenz-Kapitel): Isle of Arrows (MobyGames,
  Entwicklerbeschreibung: zufällig gezogene Kacheln, Solo), Rogue
  Tower (Steam-Seite: Weg wächst je Level in gewählter Richtung),
  Thronefall (Reviews: Tag-Nacht-Schleife, König reitet und baut,
  kein Versus), Legion TD 2 (Einsteiger-Guide: jeder Send erhöht das
  Einkommen dauerhaft). Wintermaul Wars nach Isors eigener
  Spielerfahrung, ohne Schriftquelle.
- *(2026-10-20)* **Zweck-Kette fehlt im Abgabetext** — Befund aus dem
  Discord-Durchgang mit der Dozentin (`Uni/LOG.md`): Das Dokument sagt
  dreimal, *dass* der Weg die Verteidigung ist, nennt aber nirgends den
  Mechanismus. Beim Nachziehen hinein: Ein längerer Weg heißt mehr Zeit
  unter Beschuss, und Weg und Türme teilen dieselbe Fläche, weil Türme
  nie auf Wegkacheln stehen. Weg-Bau ist damit die Entscheidung
  zwischen Laufzeit und Feuerkraft, mit einem Optimum in der Mitte.
  Isors Bild dafür: erst die gerade Linie von A nach B, später eine
  Spirale, in der Monster zweimal am selben Turm vorbeilaufen.
- *(2026-10-20)* **Der Fall „alle halten still"** — der Satz
  „Passivität bestraft sich selbst" gilt nur für einen Passiven unter
  Aktiven. Halten alle still, bewegt sich nur die Mine, und die Partie
  endet nie. An die Dozentin ging das Argument, dass der Pakt
  Einstimmigkeit braucht und der erste Abweichler dauerhaft vorn liegt.
  Kandidaten für eine Absicherung (Claude, unbestätigt): ein Taktgeber,
  der nur bei Stillstand greift; ein hartes Rundenlimit.
- *(2026-10-20)* **Turtle-Befund** (Isor): Wer nur verteidigt, lebt vom
  Gold, das ihm die Angreifer mit ihren Sends liefern, und wird dafür
  kaum bestraft. Seine Decke ist der feste Kachelvorrat ohne Arbeiter
  und Stufe 3 als Maximum; das Einkommen des Angreifers hat keine.
  Gegenmaßnahme, falls der Spieltest das Fenster zu lang zeigt:
  stärkere Kopplung zwischen Gold und Diamanten in Richtung WMW
  (Arbeiter über Diamanten, Senden früh über Gold, Gold-Überschuss
  wandert ins Diamanten-Einkommen). Der genaue Mechanismus ist noch
  nicht ausformuliert.
- *(2026-10-20)* **Solo als Endlos-Sandbox** — Vorschlag der Dozentin:
  ein Modus, in dem man nicht verlieren kann (unendlich Leben oder
  Ressourcen). Isor dazu: eher viele Einstellungen selbst setzbar,
  falls Zeit bleibt.
- *(2026-10-20)* **Im Chat beantwortet, gehört in den Abgabetext:** der
  Grund für den festen Sende-Ring (Balancing einfach halten, freie
  Zielwahl wäre schwerer auszubalancieren), dass die Nachbarn mit der
  Kamera dauerhaft sichtbar sind, und der Grund für die Spielerfigur
  (nostalgisches Gefühl statt Handy-Spiel, Laufzeit als Spannung, Bauen
  soll sich wie Bauen anfühlen).
- *(2026-10-23)* **Aktionsleisten-Frage entschieden** (P-B2-Design-
  Runde): Die Leiste wird eine Quick-Slot-Leiste mit Kategorien
  (Kacheln, Wächter); welcher Wächter es wird, entscheidet sich am
  gebauten Platz über dessen Panel — dasselbe Panel, das Abbauen und
  Aufrüsten trägt (Sockel-Muster nach Wintermaul Wars). Fürs Kapitel
  „Benutzeroberfläche" beim G2-Nachzug: Der Satz „ob Quick-Slots,
  Befehlsfeld oder Radialmenü, entscheidet der Prototyp" ist damit
  beantwortet. Offen für die P-B7-Runde: Panel-Form am Platz (alle
  vier Wächter sofort oder neutraler Sockel) und die Preisaufteilung
  zwischen Platz und Wahl. Begründungen in `DECISIONS.md`, Einträge
  vom 2026-10-23.
- *(2026-10-29/30)* **Karten-Blockout und Zeitplan entschieden**
  (P-B3-Design-Runde): Die Karte steht als Blockout — vier gleiche
  Gebiete à 50×70 Zellen, im 2×2 angeordnet, getrennt durch ein
  10 Zellen breites Fluss-Kreuz, zusammen 220×300 m auf einem
  Unity-Terrain; Gebiete per Zahl gekennzeichnet statt per Farbe.
  Fürs Kapitel „Welt-Struktur" beim G2-Nachzug. Der Zeitplan hat
  jetzt Kalenderdaten: Der Meilenstein-Plan (Fertig-Linien und
  Inhalte je Abgabe, `ROADMAP.md` → „Meilenstein-Plan") ersetzt beim
  G2-Nachzug die datumlose Meilenstein-Folge im Kapitel „Zeitplan";
  die Fertig-Linien gehen als Pufferzeiten hinein, der interne
  Vorsprung bleibt bewusst draußen. Begründungen in `DECISIONS.md`,
  Einträge vom 2026-10-29 und 2026-10-30.
- *(2026-11-08)* **Takt + Senden entschieden** (P-B5-Design-Runde),
  drei Abweichungen vom Abgabetext für den G2-Nachzug: **(1)** Die
  Bauphase ist fest kurz (Richtwert 10 Sekunden) statt „etwa eine
  Minute", und den Bereit-Knopf gibt es nicht mehr — gebaut wird
  ohnehin jederzeit im leeren Gebiet, die Bauphase ist nur die
  Atempause („Die Schleife" anpassen). **(2)** Das Einkommen tickt
  auf einer eigenen Uhr alle 30 Sekunden ab Spielstart, phasen-
  unabhängig — nicht mehr beim Wellenstart („Wirtschaft und Senden"
  anpassen). **(3)** Das Drei-Ressourcen-Modell steht in Frage: Der
  Prototyp fährt vorerst nur Gold; ob Diamanten kommen, entscheidet
  eine eigene Design-Runde vor P-B6 — das Kapitel „Wirtschaft und
  Senden" wird danach nachgezogen. Dazu als Regeln bestätigt: Sends
  sammeln sich im Pool (Einzahlen jederzeit), beim Wellenstart zählt
  ein Schnappschuss, Späteres läuft in der nächsten Welle;
  ausgeschiedene und leere Plätze werden im Sende-Ring übersprungen,
  der letzte Aktive schickt an sich selbst. Begründungen in
  `DECISIONS.md`, sechs Einträge vom 2026-11-08.
- *(2026-11-08)* **Vorab-Gedanken zur Ressourcen-Runde P-B5v** (Isor,
  aus der Reflexionsrunde — roh, bindet nichts): Kandidat **„Gold
  kauft, Diamant verbessert"** — Monster *und* Tower kosten Gold
  (eine Kauf-Währung = jede Münze stellt dieselbe
  Angriff-oder-Verteidigung-Frage, leichter zu balancen); die Mine
  arbeitet **Diamanten** ab statt Kacheln, Diamanten kaufen Arbeiter
  und Upgrades. Alternativ angedacht: Währungen nicht separieren,
  sondern tauschbar machen. Offene Upgrade-Flächen gesammelt: Tower
  (Stufen wie im GDD oder anders?), Sende-Gebäude (Ausbau schaltet
  neue Mob-Typen frei? einzelne Mobs verbessern? globale Buffs wie
  +2 % Tempo?), Tiles, Arbeiter. Leitfragen für die Runde: woran
  hängt das Sende-Einkommen im Gold-Modell (Schneeball-Prüfung);
  wer liefert Kacheln, wenn die Mine Diamanten liefert; Folgen für
  P-B8 (bisher Streichkandidat, würde zur Diamanten-Quelle);
  welche der vier Upgrade-Flächen bleibt fürs Semester überhaupt
  offen.
  **Nachtrag aus derselben Runde** (Isor, konkretisiert): **Gold** —
  Monster senden, Türme bauen, Türme upgraden; das Einkommen zahlt
  Gold. **Diamanten** — werden in der Mine abgearbeitet; kaufen
  Kacheln (!), Sende-Gebäude-/Mob-Upgrades und (wahrscheinlich) die
  Minenarbeiter; Start mit einem Arbeiter. Die Mine hält er
  inzwischen für machbar in der Zeit („nicht so kompliziert") — das
  rüttelt am Streichkandidaten-Status von P-B8. Die Upgrade-Flächen
  bleiben bewusst offen („nur Ideen, sehen ob sie reinpassen").
  Für die Runde bleiben damit: Arbeiter-Währung (Gold oder Diamant),
  die Schneeball-Prüfung des Gold-Einkommens, der P-B8-Status und
  die Startwerte.
- *(2026-11-10)* **Ressourcen entschieden** (P-B5v-Design-Runde) —
  löst die offenen Punkte vom 2026-11-08 auf: Zwei Währungen. **Gold
  kämpft** — Senden, Türme bauen und aufrüsten; das Einkommen zahlt
  Gold, fester Einkommens-Wert je Typ addiert sich beim Senden,
  Kopfgeld für Kills bleibt. **Diamanten bauen aus** — Kacheln,
  Arbeiter (mit Maximalgrenze), Upgrades; einzige Quelle ist die
  Mine, bis P-B8 ersatzweise ein Tropf. Sende-Vorrat je Monstertyp
  (10 Stück, +1 alle 5 s) als Spam-, Performance- und
  Schneeball-Bremse; höhere Monster mit besserem Einkommen je Gold —
  Partieende durch Durchbruch. Mine = Wirtschafts-Panel (Arbeiter
  kaufen/upgraden, Kacheln kaufen), Sendegebäude bleibt pur Senden;
  Monster-Upgrades in der Mine als Idee notiert. Richtwerte: Normal
  25 Gold / +5, Leiter 50–200; Start 100 Gold, 0 Diamanten,
  5 Kacheln, Kachel-Preis 5 Diamanten, Tropf 1 Diamant / 10 s.
  Vertagt: Kopfgeld-Wert und Turmpreise in die P-B7-Runde, die
  Einkommens-Werte der höheren Typen an den Einbau der Typen.
  Begründungen in `DECISIONS.md`, vier Einträge vom 2026-11-10. Das
  Kapitel „Wirtschaft und Senden" wird beim G2-Nachzug entsprechend
  umgebaut.
- *(2026-11-15)* **Wächter entschieden** (P-B7-Design-Runde) — löst
  die vertagten Punkte vom 2026-11-10 auf und ändert den Kaufweg
  des Turm-Sets: Gekauft wird eine **Grundfigur** (Dorfschütze —
  schwacher Allrounder mit Bogen, kämpft selbst), die **am
  stehenden Turm** über das Objekt-Panel in eine von vier
  Richtungen spezialisiert wird; die Richtungen tragen die vier
  bekannten Funktionen (Ranger · Krieger als Rundumschlag im
  Nahkreis · Magier · Armbrustschütze), darüber die drei linearen
  Stufen. Namen weich bis zur Beta-Asset-Runde, Funktionen fest;
  eine zweite Spezialisierungs-Ebene (Elemente, Assassine) ist
  benannte Erweiterung nach dem Semester. Richtwerte: Preisleiter
  50 / 75 / 100 / 150, Kopfgeld rund 20 % des Sende-Preises
  (5 / 10 / 20 / 40). Dazu die Bau-Regel: Türme nur bei gültigem
  Weg — der Weg-Rollback fasst damit nie Türme an. Begründungen in
  `DECISIONS.md`, vier Einträge vom 2026-11-15. Das Kapitel „Türme
  und Upgrades" wird beim G2-Nachzug auf das Grundfigur-Modell
  umgebaut.
- *(2026-11-18)* **Zielbild Menü** (große Design-Runde, Topic 1 von 13):
  Das Menü-System bleibt wie gebaut (MainMenu → Lobby/Join-Code →
  Spiel), kein Umbau geplant. Dazu kommen: Einstiegs-Auswahl
  **Solo/Multiplayer** (beides existiert schon, erwartet werden nur
  minimale Differenzen) · **Settings** (Kandidaten: die drei
  Kamera-Schalter der Polish-Merkliste — Edge-Pan, Freiflug-Grenze,
  Kamera-Dauerfolgen —, später Audio-Lautstärke, dazu Tutorial
  an/aus) · **Credits** als fester Punkt, Inhalt aus `ASSETS.md`
  (bei CC-BY-Assets ist Namensnennung Lizenzpflicht). **Tutorial**
  ist als Tooltip-Reihe gemeint: Panels, die beim ersten Start in
  fester Reihenfolge aufgehen und weggeklickt werden; der Schalter
  schaltet sie ab. Minimal gehalten, ganz am Schluss gebaut, Umfang
  nach Restzeit — es soll nur existieren, der Ausbau kommt später.
  **Rejoin** und das optische Final-Design sind bewusst nach hinten
  geschoben (eher nächstes Semester; Rejoin-Entscheid bleibt beim
  Goldmaster-Stand, `DECISIONS.md` → „Verbindungsverlust");
  Notfall-Regel „Menü bleibt simpel" ist akzeptiert.
- *(2026-11-18)* **Zielbild Game Scene / Welt** (große Design-Runde,
  Topic 2 von 13): Die Welt wird **einmal von Hand gebaut, gebacken,
  fertig** — keine Generierung, kein Placement-Algorithmus (kleine
  Flächen, Einmalaufwand schlägt Werkzeugbau). Je Spieler-Gebiet drei
  Zonen: **Bauregion** (das PathGrid-Raster) · **Wirtschaftsraum**
  (Mine, pendelnde Arbeiter, Sendegebäude) · **Wald** als Rand. Der
  Wald ist eine echte Sperre: Die Bäume bekommen **Collider**, damit
  die Spielfläche abgegrenzt aussieht und niemand hindurchläuft —
  und als Tür für spätere Interaktion. **Fluss-Shader:** eigener,
  wenn Zeit bleibt, sonst Isors vorhandener. **Kamera-Rand:** Terrain
  an den Rändern um ein gutes Stück erweitern statt Nebelwand —
  auflösungs- und seitenverhältnis-unabhängig sieht die Kamera nie
  die Weltkante; die Kamera-Grenzen werden auf den Spielbereich
  geeicht (Settings-Schalter Freiflug-Grenze siehe Polish-Merkliste).
  Asset-Bedarf vorgemerkt für die Optik-Phase: 2–3 Baum-Assets,
  1–2 Gras-Assets, von Hand verstreut. **Offen:** Wald-Placement
  spiegeln/kopieren oder je Gebiet frei verstreuen — wird beim Bauen
  entschieden. Vorgemerkt: Beim Refactor ändern sich Bedeutungen
  einzelner Szenen-Bestandteile (Isors Ansage, Details dort).
- *(2026-11-18)* **Zielbild Spielerfigur & Steuerung** (große
  Design-Runde, Topic 3 von 13): Der Bestand ist bestätigt — Third
  Person mit Top-Down-Diagonale, Befehlsklick statt Direktsteuerung,
  Kamera mit Folgen/Edge-Pan/Freiflug, Nachbarn dauerhaft einsehbar.
  Die Figur **bleibt ein reiner Bauer**: laufen, Wege legen, Türme
  setzen, Panels bedienen — kein Kampf, keine aktiven Fähigkeiten;
  der Refactor braucht an der Spielerfigur keine Kampf-Schnittstellen.
  Benannte Tür nach dem Semester (unsicher, bindet nichts): wählbare
  Figur-Typen/Rassen (z. B. Mensch, Ork) — bis dahin bewusst eine
  einzige Spielfigur. Steuerungselemente wachsen nach Spielgefühl
  (Slot-Tasten-Anzahl offen); die Details gehören in die
  UI-Design-Runde der Polish-Merkliste (vor M4).
- *(2026-11-18)* **Zielbild HUD** (große Design-Runde, Topic 4
  von 13): **Look simpel.** Oben rechts die Ressourcen-Reihe (von
  außen nach innen: Kacheln · Gold · Diamanten); daneben der
  Wave-Timer plus **neu** ein Wellen-Zähler — Monster der Welle
  gesamt/übrig als grober Überblick, gespeist aus dem
  Wellenstart-Schnappschuss des Sende-Pools. Oben links Spieler-Info,
  mindestens der eigene Name. Unten die **runden Werkzeug-Slots**
  mit Shortcuts: Move · Kacheln · Türme · Senden · Abreißen
  (bestätigt den Refactor-Posten Werkzeug-Zustand statt Bools —
  fünf Modi brauchen einen Zustands-Wert). **Panels je Objektart:**
  Kachel-Panel (Bild, Schließen-X, Abriss mit sichtbarer
  70-%-Erstattung) · Basis-Tower-Panel (Bild, Standardtext,
  Spezialisierungs-Buttons mit Tower-Bildern — danach nur noch
  Level Up) · fertiges Tower-Panel (Bild, Werte, Level Up /
  Destroy/Sell, Hover auf Level Up zeigt die Wert-Änderung).
  **Tower-Bild als Live-Kamera:** Render Texture auf einen
  Showroom-Spot in der Welt (Tower-Figuren außerhalb der
  Spielfläche); rendert nur bei offenem Panel, kleine Auflösung —
  Fallback statisches Bild, falls die Zeit kippt. **Offen:**
  Panel-Position (seitlich, mittig oder gemischt) · weitere Inhalte
  oben links · Slot-Anzahl. Sende-Panels beim Topic Senden.
- *(2026-11-18)* **Zielbild Kacheln** (große Design-Runde, Topic 5
  von 13): Der gebaute Bestand ist als Zielbild bestätigt —
  Kachel-Kasse (5 Diamanten, Abriss erstattet 70 %), Halte-Bauen mit
  Geisterbildern, Gültigkeits-Färbung, Rollback beim Wellenstart,
  gesperrte Ein-/Austritts-Zellen, Türme nur bei gültigem Weg. Als
  Design-Aussage fürs GDD bekräftigt: Die Kacheln sind **die freie
  Gestaltungs-Mechanik** des Spiels — der Spieler bestimmt über das
  Weg-Layout, wie die Monster laufen, und baut seine Strategien aus
  Wegführung plus Turm-Platzierung (deckt sich mit der Zweck-Kette
  vom 2026-10-20, die beim G2-Nachzug in den Abgabetext geht). Neu
  dazu nur das Kachel-Panel aus dem HUD-Zielbild (Topic 4).
- *(2026-11-18)* **Zielbild Tower** (große Design-Runde, Topic 6
  von 13 — die vorgemerkte Wächter-Runde ist damit verhandelt):
  Fünf Figuren im Prototyp — Basis (Village Archer, levelt nicht)
  plus vier Spezialisierungen mit je **einem Skill-Profil**: Krieger
  = Rundumschlag im Nahkreis (AOE) · Magier = Verlangsamung ·
  Archer/Ranger = Multischuss (Stufen-Ausbau Richtung Triple) ·
  vierte Richtung = hoher Einzelschaden auf ein Ziel (Name offen,
  „Armbrustschütze" nur Platzhalter — Funktionen fest, Namen weich).
  Stufen verbessern Attribute und ab einer Stufe den Skill selbst
  (AOE größer, Multi → Triple). **Stufenzahl offen** — Kandidat:
  unbegrenzt mit Skalierungs-Formel (Basiswert × Wachstumsfaktor je
  Level für Werte und Preis, getragen von den Steckbrief-Assets);
  ersetzt die „drei linearen Stufen" aus der P-B7-Runde, der
  Abgabetext („drei Stufen je Wächter") zieht beim G2-Nachzug nach.
  Verschiedene Kaufpreise je Richtung (Leiter 50/75/100/150 bleibt
  Richtwert). **Cut fürs Semester:** nur Level Up — Spezialklassen
  als zweite Ebene (Krieger → Warrior/Paladin, Magier →
  Fire/Ice/Storm, Archer → Richtung Assassine) und Kachel-Upgrades
  sind benannte Erweiterung nächstes Semester. **Architektur-Zielbild
  für den Refactor** (löst die vertagte Wächter-Frage vom
  2026-11-15): Basisklasse „Sucher" (Ziel finden, Reichweite,
  Schuss-Takt, Stufen, Panel-Anbindung — bei allen gleich) plus
  austauschbares **Austeil-Verhalten** (Strategy Pattern:
  Einzel · Fläche · Mehrfach · Slow), Werte aus Steckbrief-Assets —
  ein neuer Turm-Typ ist dann ein Asset plus ggf. ein Verhalten,
  kein neuer Turm-Code.
- *(2026-11-18)* **Zielbild Monster** (große Design-Runde, Topic 7
  von 13): Der gebaute Bestand ist bestätigt (Steckbrief-Assets,
  Host-Simulation, Distanzfeld-Lauf). **16 Monster-Typen noch dieses
  Semester** (Isors Entscheid gegen Claudes Vier-bleiben-Empfehlung;
  überschreibt den M4-Inhalt „vier Gegnertypen" — ROADMAP-Nachzug
  beim Sichern): Auswahl offen, Richtung Slimes/Golems/Orks, ggf.
  1–2 Modelle von einem befreundeten Artist (Quellen-/
  Namensnennungs-Eintrag nötig). Normale Monster unterscheiden sich
  über **eigene Steckbrief-Attribute** (viel Leben, schneller …);
  **vier der 16 sind Boss-Monster** mit zusätzlich je einem
  Spezial-Skill, der über das Monster selbst hinauswirkt oder extrem
  ausschlägt (Aura auf Nachbarn, Extrem-Tempo, Extrem-Leben —
  Auswahl offen), dafür deutlich teurer, mehr Einkommens-Wert, mehr
  Kopfgeld. Architektur-Zielbild analog zu den Türmen: Spezial-Skill
  als optionales austauschbares Verhalten am Steckbrief —
  Normal-Monster haben keins, Bosse eins. Income/Preise über eine
  Formel-Kurve statt Handtabelle, kalibriert in den Messrunden
  (P2/M5). **Nächstes Semester** (Richtung offen): Monster-Upgrades
  — einzeln, übers Sendegebäude oder ein zweites Gebäude mit neuen
  Typen.
- *(2026-11-18)* **Zielbild Senden** (große Design-Runde, Topic 8
  von 13): Das System ist als Zielbild bestätigt — Senden immer im
  Uhrzeigersinn, ausgeschiedene Plätze werden übersprungen (sind 1,
  2, 3 im Spiel und 4 raus, sendet 3 an 1), Sende-Pool mit
  Schnappschuss beim Wellenstart, Einkommens-Wert addiert sich beim
  Senden. **Sende-Panel:** Titelzeile (Richtung „Send Monster"),
  Schließen-X, darunter die 16 Monster als **statische Bilder**
  (bewusst keine Live-Renderer — die Kür bleibt dem Tower-Panel);
  Hover auf ein Monster füllt ein Info-Feld: kleines Bild,
  Spezialitäten, Kosten, Income-Gewinn — dieselbe Hover-Logik wie
  die Level-Up-Vorschau im Tower-Panel. Für die UI-Runde vorgemerkt
  (kein Entscheid): 4×4-Raster, Bosse visuell abgesetzt (Form, nicht
  nur Farbe), nicht Leistbares ausgrauen, Klick-Verhalten samt
  Mehrfach-Komfort.
- *(2026-11-18)* **Zielbild Rundentakt & Wellenmodell** (große
  Design-Runde, Topic 9 von 13): Bewusst **kein neuer Entscheid** —
  der gebaute Takt (Rundentakt ohne Bereit-Knopf, kurze Bauphase,
  Karte-leer-Tor, Einkommens-Uhr) ist Arbeitsstand; ob er hält,
  entscheiden die Playtests mit der bestehenden
  Stellschrauben-Reihenfolge aus dem P2-Posten (erst Monster-Tempo /
  Ausschüttungs-Takt / Wegstrecken, Modell-Umbau fester Wellentakt
  nur als letztes Mittel). Konsequenz für den Refactor: Das
  Wellenende-Kriterium bleibt eine **offene Tür** — so bauen, dass
  Karte-leer-Tor gegen festen Takt tauschbar ist, ohne das
  Drumherum anzufassen.
- *(2026-11-18)* **Zielbild Ressourcen** (große Design-Runde,
  Topic 10 von 13): Das Zwei-Währungen-Modell der P-B5v-Runde ist
  als Zielbild bestätigt — **Gold kämpft** (Senden, Türme bauen und
  upgraden; Einkommen steigt durchs Senden und zahlt im Takt aus),
  **Diamanten bauen aus** (aus der Mine über Arbeiter; kaufen
  Arbeiter und Kacheln — hauptsächlich die Upgrade-Währung).
  **Neu:** Das **Income wird im HUD angezeigt**, beim
  Spieler-Info-Bereich oben links (zweiter Inhalt neben dem Namen —
  schließt die offene Stelle aus Topic 4); endgültige Platzierung
  nach Design. **Kacheln** erscheinen in der Ressourcen-Reihe als
  reine Bestandsanzeige (wie viele man hat/setzen kann); gekauft
  wird in der Mine, evtl. zusätzlich ein Schnellkauf-Button — wird
  beim Bauen entschieden. **Nächstes Semester** (offen): Diamanten
  schalten weitere Dinge frei — Kandidaten: extra Sende-Slot/-Area,
  Verbesserung spezieller Monster/Bosse.
- *(2026-11-18)* **Zielbild Mine + Arbeiter** (große Design-Runde,
  Topic 11 von 13): Die Mine ist ein **sichtbares Gebäude** im
  Wirtschaftsraum; die Arbeiter pendeln als sichtbare Figuren
  zwischen Mine und Sendegebäude, und **die Diamanten-Gutschrift
  erfolgt bei Ankunft am Sendegebäude** — die Einkommensrate ergibt
  sich aus Pendelstrecke × Arbeiterzahl, nicht aus einem Timer
  (ersetzt das Tropf-Modell; für den Refactor bleibt die
  Diamanten-Quelle eine austauschbare Komponente). Das Minen-Panel
  trägt die Wirtschafts-Funktionen: Kacheln kaufen, Arbeiter kaufen,
  Arbeiter upgraden, später weitere Upgrades. Dazu als
  system-übergreifender Polish-Posten (später): ein
  **Floating-Text-/Effekt-System** — +Gold beim Monster-Kill,
  +Diamanten bei Arbeiter-Ankunft, Effekte bei Verkauf und
  Level-Up.
- *(2026-11-18)* **Zielbild Solo-Modus** (große Design-Runde,
  Topic 12 von 13): Solo ist **kein eigenes System**, sondern der
  Sonderfall des Sende-Rings — man schickt sich die eigenen Sends
  selbst (Regel „letzter Aktiver sendet an sich selbst" greift
  schon). Dazu zwei Lernhilfen, **beide nur im Solo**: die
  Tutorial-Tooltips aus dem Menü-Zielbild (Panel-Reihe beim
  Einstieg, an-/abschaltbar — präzisiert Topic 1: das Tutorial lebt
  im Solo-Modus) und später **Richtungspfeile**, die anzeigen, in
  welche Richtung die Monster laufen. Im Multiplayer gibt es bewusst
  beides nicht.
- *(2026-11-18)* **Zielbild Endscreen, Leben & Win/Lose** (große
  Design-Runde, Topic 13 von 13): Win/Lose bleibt wie im M3-Plan
  (Leben null → ausgeschieden, letzter Aktiver gewinnt), **aber der
  Endscreen wird schon im Semester die Statistik-Tabelle**: eine
  eigene Endscreen-Szene mit den Werten aller Spieler, die eigene
  Reihe hervorgehoben, je Wert der Beste markiert, Platzierung
  dazu. Werte-Kandidaten (Liste offen): Gesamtspieldauer, höchstes
  Income, höchstes Diamanten-Income, Kacheln gekauft/gesetzt,
  meistgesendete Monster, meiste Kills. **Ablauf:** Ein
  Ausgeschiedener kann zuschauen oder jederzeit gehen (auch per
  Escape → Leave); wer geht, sieht in der Endscreen-Szene den
  Schnappschuss zum Leave-Zeitpunkt (Szenenwechsel = Partie
  verlassen, bewusst einfach). Endet die Partie, kommen alle
  automatisch in die Endscreen-Szene; von dort über die Lobby
  zurück ins Hauptmenü (Fluss-Details offen). **Konsequenz fürs
  Refactor-Zielbild:** eine Statistik-Sammelstelle je Spieler, in
  die die Systeme ihre Ereignisse melden (Kills, Sends, Käufe …) —
  die Zähler laufen ab dem Refactor mit, nicht nachgerüstet.
  **Nächstes Semester** (offen): mehr Werte, Diagramme, evtl.
  Spielerprofil mit Rängen.
- *(2026-12-03)* **Vortrags-Feedback zum Pitch** (Präsentation
  gehalten am 03.12.; das Folien-Artifact bleibt unverändert die
  abgegebene M1-Fassung — Entscheid in `DECISIONS.md`, 2026-12-03):
  zwei Punkte für den G2-Nachzug. **(1)** Beim Verteidigen
  klarstellen, dass die Welle gegen den **eigenen oder den
  gegnerischen** Weg samt Türmen läuft — Solo und Multiplayer
  tragen beides: Man schickt sich selbst oder den anderen.
  **(2)** Third-Person deutlicher nennen — dass Pathmakers TD ein
  Third-Person-Spiel ist, kommt bisher zu kurz.
- *(2026-12-04)* **Dozentinnen-Feedback zum Vortrag** (schriftlich
  erhalten am 04.12.; G2-Rohmaterial, gilt zugleich als Maßstab für
  alle weiteren Präsentationen M3–M5): **(1)** Das Wichtigste simpel
  zusammenfassen — häufig zu tief, bevor das Allgemeine geklärt ist.
  **(2)** Struktur überarbeiten: wann was in welcher Tiefe erklärt
  wird; logisch Zusammengehöriges bündeln und klar voneinander
  trennen (Isors Übersetzung: allgemeine Einleitung/Überblick, dann
  Step für Step die zusammenhängenden Systeme — z. B. Bausystem →
  Kacheln → Türme). **(3)** Aussagen wie „vielleicht haben wir"
  vermeiden — Offenes gern ansprechen, aber mit Überzeugung: „es
  wird X geben, noch offen in welcher Form, möglich wären …".
  **(4)** Referenzen mit Bildern/GIFs/Videos zeigen — nicht
  voraussetzen, dass die Zuhörer sie kennen.
- *(2026-12-04)* **P4-Design-Runde: Ingame-Menü und Quit-Weg** —
  bestätigt und präzisiert das Menü- und das Endscreen-Zielbild
  (Topics 1 und 13): Das Mini-Menü trägt Resume, Options
  (ausgegraut bis zur Settings-Runde) und Quit Game; Quit führt
  über die Endszene ins Hauptmenü, auch beim freiwilligen Gehen
  mitten in der Partie. Die Endszene zeigt im ersten Ausbau die
  Brett-Werte je Spieler, die Statistik-Tabelle wächst mit der
  Sammelstelle nach. Begründungen in `DECISIONS.md`, Eintrag vom
  2026-12-04.
- *(2026-12-14)* **Peer-Feedback Alisa (Discord, erster Teil)** —
  Rohmaterial für den G2-Nachzug. **(1)** Mehr Beispiel- und
  Referenzbilder: Spielfeld, Steuerung, UI-Layout (grob, keine
  Details), Phasen-Anzeige, Timer/Counter/Balken, Senden von
  Monstern. **(2)** GDD sehr vollständig und gut verständlich; ein
  Tippfehler „ddie" auf S. 14 — nur im .docx, das Manuskript ist
  sauber, der nächste Neubau über `abgabe_bauen.py` räumt ihn ab.
  **(3)** Befehls-Queueing verwirrte: Dass ein Laufbefehl wartende
  Bauaufträge verwirft, überraschte sie; ihr Vorschlag eine
  Sims-artige sichtbare Warteschlange mit Einzel-Entfernen. Das GDD
  trägt bereits Shift-Queueing und den RTS-üblichen Abbruch
  („Steuerung"); ob Text-Schärfung reicht oder eine sichtbare
  Queue-Anzeige dazukommt, entscheidet die Steuerungs-Runde des
  Durchgangs. Aus derselben Session: Kapitel Pitch geprüft, keine
  Änderung; Bildstil und Kern-Schleife-Abbildung entschieden
  (`DECISIONS.md`, zwei Einträge vom 2026-12-14).
- *(2026-12-15)* **Panel-Muster aus dem G2-Bilddurchgang** (Isors
  Skizzen; Begründungen in `DECISIONS.md`, drei Einträge vom
  2026-12-15): Alle Gebäude- und Turm-Panels folgen demselben
  Aufbau — Titelzeile · Bild plus Text und Werte (Name, kleine
  Hintergrundgeschichte, Werte) · Aktionsfläche (Kauf-Raster mit
  Preis am Feld oder Upgrade/Sell-Buttons). Skills als
  Rechteck-Slots mit Platz für spätere; die Münze heißt
  ausschließlich „kostet", Erstattung als Plus-Betrag, Sell mit
  Abrissbirne. Fürs UI-Kapitel und die UI-Design-Runde vor M4.
- *(2026-12-16)* **Neugliederung entschieden — Arbeitsgrundlage für
  den Umbau** (Begründungen in `DECISIONS.md`, Eintrag vom 2026-12-16;
  Regelwerk in `Kern/GDD_RULES.md` → „Aufbau"): neue Kapitelfolge
  Pitch → Spielwelt (Karte und Gebiete · Bauzone · Wirtschaftsraum ·
  Thema und Stil samt Story) → Kern-Schleife (Rundentakt · Bauphase ·
  Wellenphase · Leben und Sieg) → Wirtschaft (Zwei Währungen · Gold
  und Einkommen · Diamanten und Mine) → Spieler → Kacheln und Wegbau →
  Türme (Towerbau · Klassensystem · je Klasse) → Senden → Monster
  (Normale · Bosse · Laufregeln) → Benutzeroberfläche → Persistenz →
  Audio → Referenzen → USP → Zielpublikum → Ziel und Umfang →
  Zeitplan → Technik → Quellen. Je Kapitel ein Einleitungstext, dann
  die Unterkapitel; zwei Ebenen. Beim Umbau außerdem: Anker-Satz zur
  Referenz-Tradition in den Pitch · WC3-Custom-Map-Kultur ins
  Referenzen-Kapitel (K4) · den Format-Kommentar im Dateikopf auf das
  neue Regelwerk nachziehen · die offenen Kapitel-Runden (Wellen und
  Gegner · Welt-Struktur · Steuerung samt Queue-Frage · UI) laufen je
  Kapitel im Umbau, die Bilder direkt danach.
