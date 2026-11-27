<!--
Ownership: Das Erkenntnis-Dokument der Spieleprototyp-Abgabe
(Modul 5FSC0XD101_P, Abgabe 27.11.2026) — ursprüngliche Idee und
Prototyp-Erkenntnisse, als Markdown-Manuskript, aus dem
`Kern/Werkzeuge/abgabe_bauen.py` die .docx-Abgabefassung baut
(Formatvorlage und Titelteil im Datenbaum, `Kern/PFADE.md` →
`DATENBAUM`; den Umgang mit der .docx regelt `Uni/DOCX_RULES.md`).
Roh-Material besitzt `ABGABE_NOTIZEN.md`, Begründungen die DECISIONS.
Dieser Kommentar wird beim Bauen verworfen.
-->

# Ursprüngliche Idee

Die erste Idee für dieses Semester war nicht Pathmakers TD, sondern
It's Dungeon Outbreak Time, ein deutlich größeres Konzept mit vielen
Systemen und hohem Asset-Bedarf. Nach eigener Recherche und der
Absprache mit der Dozentin wurde klar, dass dieser Umfang für ein
Semester zu komplex ist. Ich habe mich deshalb für ein Tower Defense
entschieden. Dessen Kern-Schleife funktioniert mit wenigen Systemen,
braucht weniger Assets und lässt sich in der verfügbaren Zeit in
guter Qualität umsetzen.

Aus dem anfänglichen Plan, ein klassisches Tower Defense zu bauen,
wurde schnell mehr. Ich wollte etwas Eigenes, das sich von den
üblichen Vertretern abhebt und das ich langfristig mit meinem
Streaming-Vorhaben verbinden kann. Daraus entstanden die
Besonderheiten des Spiels: Die Spieler schicken sich die Wellen
gegenseitig, jeder baut den Weg der Monster selbst, und gespielt
wird mit einer eigenen Figur auf dem Feld. Diese Entscheidung hatte
eine große Folge. Ein Wettstreit unter Freunden braucht Multiplayer,
und eine spätere Zuschauer-Interaktion über eine Stream-Anbindung
braucht ihn erst recht. Damit wurde aus dem Semesterprojekt ein
Produkt, das nach dem Semester als Early Access erscheinen und
danach weiterentwickelt werden soll.

# Erkenntnisse aus dem Prototyp

Die größte Erkenntnis betrifft den Multiplayer. Ich hatte
eingeplant, dass er Mehraufwand bedeutet, aber unterschätzt, wie
viel. Jede Aktion braucht zusätzlichen Code, und es entstehen
deutlich mehr Randfälle, die bedacht und getestet werden müssen.
Das zeigen die gemessenen Zeiten: Der Baustein Weg-Bau war mit 10
bis 12 Stunden geschätzt und hat gemessene 17,5 Stunden gekostet,
das Laufverhalten der Gegner lag bei über 18 statt geschätzten 10.
Dass die Lernkosten real sind und sich auszahlen, zeigt der
Gegenbeweis: Der Baustein Karte und Spawns hielt danach seine
Schätzung von 7 bis 8 Stunden. Bis zur Abgabewoche stehen rund 88
gemessene Stunden im Projekt.

Für den Mehrspieler habe ich ein Modell gewählt, in dem der Host
die einzige Wahrheit besitzt (server-authoritative). Die Clients
senden Anfragen, der Host prüft sie und verteilt das Ergebnis an
alle. Das verhindert Cheaten und hält die Spielstände aller Rechner
gleich, kostet aber für jede einzelne Aktion zusätzlichen Code.

Die Netztests liefen bisher stabil. Der härteste Test lief zwischen
Deutschland und den Philippinen mit einem Ping um 250
Millisekunden, das Kachellegen blieb dabei sauber. Getestet ist
damit erst der Weg-Bau. Senden und Kampf kommen als Nächstes dran,
und diese Tests werden bei jedem Meilenstein wiederholt, weil jedes
neue System neue Netz-Fehler einführen kann.

Die zweite große Erkenntnis: Das Spielgefühl entscheidet, nicht der
Plan. Die erste Lauf-Regel ließ die Monster an jeder Gabelung
abwechselnd abbiegen. Im ersten Sichttest war das unbrauchbar. Die
Wege wurden unlesbar, und als Spieler konnte ich nicht mehr
vorhersehen, wie Gegner laufen, also auch nicht strategisch bauen.
Die Regel wurde noch am selben Tag ersetzt. Monster nehmen jetzt
immer den kürzesten Weg, und eine Gabelung teilt die Gruppe nur,
wenn beide Äste gleich lang sind.

Beim freien Testen zeigte sich außerdem, dass ein Weg-Umbau kurz
vor dem Wellenstart halb fertig liegen bleiben kann. Daraus entstand
das Sicherungs-System: Bei jedem Wellenstart prüft das Spiel den
Weg, und ein kaputter Umbau wird auf die letzte funktionierende
Fassung zurückgesetzt. Zwei weitere Lücken habe ich nur gefunden,
weil frei gespielt statt nur geprüft wurde. Eine Bestellung mit
anschließendem Wegklicken baute aus der Ferne, und das Vorschaubild
versprach Bauplätze, die der Host ablehnte. Beide Funde wurden als
Design-Entscheidungen gelöst statt als schnelle Flicken: Ein neuer
Laufbefehl storniert alle wartenden Aufträge, und der Client prüft
vor, was er anfragt.

Auch der Komfort entstand erst durch das Spielen. Einzelnes Legen
und Abreißen war unbequem, jetzt gibt es Reihen-Bauen mit
gehaltener Shift-Taste und Zieh-Abriss. Ein Klick-Marker zeigt das
Laufziel der Figur. Panels konnten sich doppelt öffnen und sich
gegenseitig blockieren, dafür gelten jetzt feste Panel-Regeln, und
Quick-Slots machen die Baumodi direkt erreichbar.

Zwei Werkzeuge haben sich bewährt. Die Arbeitszeit wird je
Arbeitspaket erfasst, dadurch konnte ich die Schätzungen für den
Zeitplan an gemessenen Zahlen kalibrieren. Und ein Spiel-Log
schreibt Zustandsänderungen mit. Er bekam im Test die Regel, nur
echte Änderungen zu loggen, als Nächstes bekommt er Zeitstempel,
damit Fehler einer Uhrzeit zuzuordnen sind.

Unterschätzt habe ich neben dem Multiplayer auch den Aufwand für
Grafik und Ton. Deshalb kommen die meisten Assets aus frei
lizenzierten CC0-Packs, und eigene Inhalte entstehen nur dort, wo
sie dem Spiel Wiedererkennung geben. Für eigene Sounds habe ich ein
Mikrofon angeschafft.

# Was sich ändert

Die wichtigste Anpassung ist der Schnitt zwischen Early Access und
fertigem Spiel. Alles, was den Kern nicht trägt, ist aus dem
Semester in die Zeit nach dem Release gewandert: die
Stream-Anbindung mit Zuschauer-Interaktion, die Live-Kamera in den
Panels, Spielerprofil, Speichern und Laden, weitere Klassen und das
Skill-System. Im Semester bleibt ein einfaches Stufen-System, damit
die Kern-Mechanik und der Spielspaß stehen. Der Zeitplan wurde an
den Messwerten neu kalibriert, von anfangs grob 300 Stunden auf 358
verplante Stunden plus 132 Stunden Reserve. Als Ausblick ist offen,
das Projekt im vierten Semester mit einem Team weiterzuführen.

# Was bleibt

Bewährt hat sich der Kern. Die Schleife aus Bauen, Senden und
Verteidigen trägt, und die Sende-Regel fühlt sich richtig an: Beim
Wellenstart wird der Sende-Pool eingefroren, alles, was danach
eingezahlt wird, läuft erst in der folgenden Welle. Das
Host-Modell bleibt die Grundlage des Mehrspielers. Und die
Arbeitsweise bleibt gleich, System für System bauen, in kleinen
Zwischentests prüfen und dokumentieren, erst dann weiterbauen. So
gab es im ganzen Prototyp zu jedem Zeitpunkt einen spielbaren
Stand, und so soll es bis zum Release bleiben.
