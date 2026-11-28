# DECISIONS.md — Entscheidungen Studium

Ownership: Nur Entscheidungen zum Studium — was entschieden wurde, warum,
und welche Alternativen verworfen wurden. Kein Plan (das ist die
ROADMAP), kein Ereignis (das ist das LOG), keine ausformulierte Regel
(die steht in der jeweiligen Regeldatei; hier steht nur, warum sie gilt).
Format: `## JJJJ-MM-TT — Titel` mit **Was** / **Warum** / **Verworfen**,
je ein bis zwei Zeilen. **Älteste oben**, wie in einer Chronik.

Überholte Einträge wandern nach `_ARCHIV.md` der Schicht, mit Angabe,
wodurch sie abgelöst wurden. Ein neuer Eintrag nennt, welchen er ablöst.

Gilt eine Begründung weiter und ist nur ihre Ausführung überholt, bleibt
der Eintrag stehen und bekommt eine Zeile **Fortgeführt am `<Datum>`**
mit Zeiger auf die geltende Fassung — dann geht die Herleitung nicht ins
Archiv verloren.



## 2026-07-18 — PCG- und Engine-Tool-Aufgabe kombiniert
Was: Beide Uni-Aufgaben (ASSIGNMENT_PCG.md + ASSIGNMENT_TOOL.md) werden
mit einem Projekt erfüllt: die Terrain-Pipeline als prozedurale
Level-Generierung (PCG) plus ein Editor-Tool mit UI und mindestens einem
Design Pattern obendrauf (Engine-Tool). Bestückung nutzt vorhandene
Inhalte aus früheren Abgaben (Shader, Partikeleffekte wie
Glühwürmchen/Fackeln, vorhandene KI) und leicht beschaffbare Assets
(Haus fürs Start-Village, Bäume, Gras).
Warum: Spart Zeit, ergibt ein zusammenhängendes Spielprojekt; die
Aufgabenstellung erlaubt eigene Anwendungsfälle, Spawn-Inhalte sind frei
wählbar.
Verworfen: zwei getrennte Tools/Abgaben ohne gemeinsame Basis.

## 2026-08-07 — Claude bearbeitet die TDD-Datei direkt
Was: Änderungen am TDD schreibt Claude selbst in
`01_Uni\Semester_2\Arbeitsdateien\TDD Softwareplanung.docx`, nicht mehr als
Textblock zum Kopieren. Technisch wird nur `word/document.xml` als Text
verändert, alle übrigen Archivteile werden unverändert übernommen — Bilder,
Formatvorlagen und Beziehungen werden nicht angefasst. Vor jeder Änderung
entsteht eine Kopie unter `Arbeitsdateien\Sicherung\` mit Zeitstempel; nach
jeder Änderung wird geprüft, dass die Teilezahl gleich blieb und außer
`document.xml` nichts abweicht. Bedingung: Die Datei darf in Word nicht offen
sein. Bilder einfügen, Verzeichnisse erzeugen und Seitenumbrüche bleiben bei
Isor. Neue Aufzählungspunkte werden aus einem bestehenden Punkt derselben
Liste geklont, damit Nummerierung und Einrückung sicher stimmen.
Warum: Der Weg über Textblöcke kostete pro Kapitel zweimal Arbeit — Isor musste
einfügen, und Claude musste anschließend das ganze Dokument neu einlesen, um zu
sehen, was angekommen ist. Diese Volldumps waren der mit Abstand teuerste Posten
der Session. Direktes Schreiben spart sie vollständig. Dazu kommt Isors
Lese-Rechtschreib-Schwäche: Abtippen erzeugt Fehler, Kopieren aus dem Chat
schleppt Formatierung nach Word.
Die frühere Zurückhaltung („Claude fasst die .docx nicht an") bezog sich auf den
Verlust der 16 Abbildungen — der entstand aber durch Words Formatwechsel
zwischen `.odt` und `.docx`, nicht durch XML-Bearbeitung.
Verworfen: Textbausteine als `.txt` neben der Arbeitsdatei (ein Umweg mehr statt
weniger, von Isor nach einem Versuch abgelehnt); Blöcke im Chat mit
`Strg+Umschalt+V` (funktioniert, löst aber weder die Nacharbeit noch das
Wiedereinlesen).

## 2026-08-07 — Zeiterfassung im TDD tageweise, ohne Schätzspalte
Was: Die neuen Zeitkapitel 5.3 bis 5.6 führen eine Zeile pro Arbeitstag statt
pro Arbeitsschritt und haben nur noch vier Spalten — die Spalte „Geschätzte
Zeit" entfällt. Die Gliederung folgt den vier Work Items aus Grindstone
(`Semester2_PCG` 37:41, `Semester 2_Isor Tower` 27:24, `Thread Optimierung`
9:56, `SoftwarePlanung` 7:44, zusammen 82:45). PCG und Engine-Tool stehen in
einem gemeinsamen Kapitel.
Warum: Feiner aufzuteilen als gemessen wurde hieße, die Stunden innerhalb eines
Tages zu schätzen — erfundene Zahlen in einer Zeiterfassungstabelle. Die
Tagessumme ist gemessen, und was an dem Tag entstand, steht datiert im
FEATURE_LOG; damit ist jede Angabe belegt. Geschätzt wurde für diese Module
nichts, also steht dort auch nichts; die Methodenänderung wird im Fließtext
benannt statt kaschiert. PCG und Tool gemeinsam, weil das Tool die
Bedienoberfläche der Pipeline ist und jede Pipeline-Stufe ihre Bedienung sofort
mitbekam — eine getrennte Erfassung wäre nachträglich konstruiert.
Festgehalten wird außerdem, dass die Werte eine Untergrenze sind: Tutorials in
der Freizeit wurden nicht getrackt, und rund zehn Stunden Gras-Arbeit vom
04./05.08. liegen unter „Isor Tower", gehören fachlich aber zur PCG-Aufgabe.
Verworfen: Stunden nachträglich auf Einzelaufgaben verteilen; die Schätzspalte
mit nachgereichten Werten füllen; die Gras-Stunden ins PCG-Kapitel umbuchen
(hätte die Messung frisiert).

## 2026-08-07 — Prefab-Painter wird im TDD nicht erwähnt
Was: Das Prefab-Painter-Werkzeug bleibt im Projekt und in der Projektkopie
der Abgabe (2026-08-11), wird im TDD aber nicht beschrieben.
Warum: Es gehört zu keinem der bewerteten Lernziele und hätte den
Textumfang ohne Gegenwert erhöht.
Verworfen: ein eigener TDD-Abschnitt dazu; ebenso, es aus der
Projektkopie zu entfernen.
## 2026-08-08 — Beschriftungen und Verweise im TDD sind Word-Felder
Was: Alle 48 Beschriftungen wurden auf Zählfelder (`SEQ`) umgestellt und mit
einer Textmarke umschlossen; alle 39 Verweise im Fließtext („siehe Abbildung
19") wurden zu Verweisfeldern (`REF`) auf diese Marken. Vorher enthielt das
Dokument kein einziges Feld, alle Nummern waren getippt. Kontrolle: sichtbarer
Text vorher und nachher zeichengleich (85.453 Zeichen), kein Verweis ohne
Textmarke, Archivteile 56 → 56.
Warum: Die neuen Diagramme gehören in die Kapitel UML und Programmablaufplan,
die **vor** dem Shader-Kapitel stehen. Jedes eingefügte Diagramm hätte von Hand
31 Beschriftungen und 31 Verweise verschoben — bei jeder Einfügung neu. Zweiter
Grund: Abbildungs- und Tabellenverzeichnis lassen sich ohne Felder überhaupt
nicht erzeugen, und beide sind laut Formatierungsvorgaben Pflicht.
Isors eigener Versuch scheiterte an der Alles-oder-nichts-Eigenschaft: Ein
`SEQ`-Feld zählt nur andere `SEQ`-Felder, nie getippten Text. Eine einzelne
automatische Beschriftung zwischen 47 getippten wird deshalb korrekt als
„Abbildung 1" ausgewiesen und sieht dadurch kaputt aus.
Merkposten für die Bedienung: `Alt+F9` schaltet zwischen Feldfunktion und Wert
um — steht die Anzeige auf Feldfunktion, erscheinen alle Felder als Code,
inklusive der Seitenzahl in der Fußzeile. `Strg+A` und `F9` aktualisiert die
Werte.
Verworfen: nur die Beschriftungen umstellen und die 39 Verweise am Ende von Hand
prüfen (billiger, aber die Handarbeit fällt bei jeder Einfügung erneut an);
Umstellung erst nach dem Einfügen der Diagramme (dann käme die Umnummerierung
von Hand obendrauf).

## 2026-08-08 — TDD-Kapitel 6.3 nach Pipeline-Stufen statt nach Klassen
Was: Kapitel 6.3 ist in sieben Unterkapitel entlang der Pipeline gegliedert
(Überblick, Config, Heightmap, Plateau, Mesh, Placer, Gras-Rendering) statt in eine
Überschrift je Klasse wie in 6.1 und 6.2.
Warum: Eine Überschrift je Klasse hätte 24 Unterkapitel ergeben, und der Ablauf der
Pipeline — das eigentlich Erklärungsbedürftige — wäre in der Liste untergegangen.
Klassen werden innerhalb ihres Abschnitts genannt und erklärt.
Verworfen: 24 Einzelkapitel (konsistent zum Rest, aber unlesbar); drei getrennte
Hauptkapitel je Ordner (hätte die Pipeline als Zusammenhang zerschnitten).

## 2026-08-08 — Vier neue Diagramme für den Terrain-Ast, Sheep-System braucht keins
Was: Erzeugt wurden Terrain-Pipeline (5 Klassen), Platzierung (14, mit vollständig
dargestelltem Strategy-Muster), Gras-Rendering (8) und Editor-Tool (8, MVP von links
nach rechts lesbar). DayNightSystem und Sheep-FSM wurden neu erzeugt, die
handgezeichneten Vorgänger archiviert.
Warum: Die Tool-Aufgabe verlangt Klassendiagramm und Ablaufdiagramm, und für den
gesamten Terrain-Ast existierte keines. Vier statt zwei Diagramme, weil ein einzelnes
mit 25 Klassen unlesbar würde — das Sheep-Diagramm hat 17 und ist bereits voll.
`Sheep_System_UML` wurde ersatzlos archiviert: `Sheep_Komponenten` deckt es
vollständig ab und enthält sechs Klassen mehr.
Verworfen: alle alten Diagramme sofort neu erzeugen (Prüfung zeigte nur einen harten
Fehler; die Zeit gehört in die fehlenden Pflichtdiagramme).

## 2026-08-09 — Messreihe als Tabelle mit 10-pt-Schrift
Was: Die Messreihe in TDD 6.5 steht zusätzlich als Tabelle (sechs Messpunkte,
Spalten Erzeugen/Filtern, Ausschluss, Zellbau, Gesamt, Verbesserung). Tabellenschrift
10 pt statt der 12 pt des Fließtextes.
Warum: Bei 12 pt passen sechs Spalten nicht auf die Satzbreite — Word trennt dann
mitten im Wort („Ausschlussfilte r"). Weiche Trennzeichen halfen nicht, Word zeigt
sie in dieser Datei durchgehend an. Spalten zu streichen hätte die Aussage gekostet:
Erst die Abschnittsspalten zeigen, dass der Gewinn zwischen den Messpunkten die
Stelle wechselt. Die Formatvorgaben regeln Fließtext (11–12 pt) und Beschriftungen
(9–11 pt), nicht den Tabelleninhalt.
Nebenwirkung: Die Tabelle steht vor der Asset-Tabelle und wird damit Tabelle 8; die
Asset-Tabelle rückt auf 9. Beide Nummern sind SEQ-Felder und rechnen beim
Aktualisieren selbst nach.

## 2026-08-11 — Fazit dreiteilig statt als Mängelliste
Was: Kapitel 13 des TDD gliedert sich in erreichten Stand, tragfähige Ergebnisse und
offene Punkte nach Bereichen. Der Aufwand von 51 Stunden Dokumentation wird benannt
und mit der mehrsemestrigen Nutzung begründet.
Warum: Isors Sammlung offener Punkte war vollständig, aber zu 95 % eine Mängelliste.
Die stärksten Ergebnisse des Semesters sind gedanklich — Amdahl als Auswahlkriterium,
die Zwischenmessung, der dokumentierte gescheiterte Versuch. Ein Fazit, das nur
Restarbeit aufzählt, verschenkt sie. Die offenen Punkte stehen weiterhin vollständig
drin, aber als Reihenfolge-Entscheidung statt als Versäumnis.

## 2026-08-11 — Lizenzkapitel: Quellen selbst nachlesen statt Notizen glauben
Was: Vor dem Schreiben von TDD 12.4 bis 12.6 wurden alle drei Anbieterseiten
aufgerufen. Ergebnis: zwei Korrekturen an dem, was in unseren Notizen stand.
Warum: In `_Nachladen.md` stand pauschal „alle genannten Quellen sind CC0". Für
freestylized stimmt das nicht — dort gilt eine Royalty Free License, und die
Einschränkung zur Weitergabe steht nur auf der About-Seite, nicht bei der Textur.
Zweitens war der Verdacht, die Bäume stammten aus dem falschen Quaternius-Pack, ein
Fehlalarm: Die beigelegte `License.txt` ist bei allen Packs dieselbe. Lehre: Eine
Lizenzanalyse ist genau die Stelle, an der eine übernommene Angabe nichts wert ist.

## 2026-08-11 — S4-Abgabe aus dem TDD als Formatvorlagen-Spender gebaut
Was: Die verlorene Word-Fassung der S4-Aufgabe wurde neu erzeugt, indem alle Teile des
TDD-Pakets außer `document.xml` übernommen wurden — Formatvorlagen, Schrift, Fußzeile,
Nummerierung. Der Text kam wortgetreu aus der abgegebenen PDF.
Warum: So sieht die Abgabe ohne Nacharbeit aus wie das TDD, und es entsteht keine
zweite Formatwelt. Inhaltlich geändert wurden nur die Quellenangaben: Das Sekundärzitat
Shaker et al. wurde zum Direktbeleg, die Calgary-Quelle stand mit Vornamen statt
Nachnamen und mit fremdem Titel im Verzeichnis, und die Einleitung von Übungstext 4
hatte gar keinen Beleg. Damit ist das Feedback der Fachbetreuung („1–2 mehr Quellen")
erfüllt, ohne den Text umzuschreiben.

## 2026-08-12 — Abgabe in zwei Ständen
Was: Es wird zweimal abgegeben. Stand 1 am So 16.08. ist vollständig und
benotbar, als gäbe es keinen zweiten Termin; Stand 2 am Mi/Do 19./20.08.
bringt nur noch Kleinigkeiten. Frist bleibt der 21.08.
Warum: Ein vollständiger früher Stand nimmt das Risiko aus der letzten Woche —
was am Sonntag liegt, kann nicht mehr schiefgehen. In der Woche darauf ist
ohnehin kaum Zeit, dort passen nur kleine Korrekturen.
Verworfen: einmal abgeben kurz vor der Frist (setzt alles auf einen Tag).

## 2026-08-12 — Spiel vor Dokumentation
Was: Do Ton, Fr UI, Sa Welt beleben und Abgabe-Material, So die gesamte
TDD-Restarbeit an einem Stück. Der frühere Plan hatte es umgekehrt.
Warum: Bis Samstag kommen Ton, UI und Beleuchtung dazu, die im Text stehen
müssen — ein früher Textstand beschreibt einen Stand, den es Sonntag nicht
mehr gibt. Zweitens ist der sichtbare Eindruck der schwächste Punkt des
Projekts (Zeugnis 2026-08-11: „die Systeme sind gut, aber sie zeigen sich
nicht"), und der Build entscheidet laut Vorgabe über die Funktionalitätsnote.
Verworfen: Textarbeit in die kurzen Abende legen und das Spiel ans Wochenende
(hätte doppelte Textarbeit erzeugt).

## 2026-08-12 — Neuer Abgabe-Satz statt Umbau des alten
Was: Der Endstand wird als eigener Ordner `Semester_2\Abgabe_Final\` nach
SAE-Vorgabe aufgebaut; die bestehenden Portfolio-Ordner unter `Abgabe\`
bleiben unangetastet. Die Unity-Projektkopie liegt einmal je Portfolio, nicht
je Aufgabe — die übrigen Aufgabenordner verweisen über den READ_ME-Baustein
„Folgende Aufgaben sind in anderen Ordnern zu finden".
Warum: Die alte Struktur ist der Beleg der formativen Abgaben und weicht in
drei Punkten von der Vorgabe ab (`Other` statt `other`, README je Aufgabe
statt einem READ_ME, keine Nummerierung). Getrennt aufbauen kostet nichts und
kann nichts zerstören. Die Kopie einmal je Portfolio spart 2 × 198 MB und hält
nur einen Stand nachziehbar.
Verworfen: die bestehenden Ordner an Ort und Stelle umbenennen; Projektkopie
je Aufgabenordner.

## 2026-08-12 — READ_ME knapp, Lizenzen als Tabellenzeile
Was: READ_ME der Abgaben sind Stichpunkte mit einem Ordnerbaum und den
Kriterien-Kürzeln je Aufgabe — kein Fließtext wie im ersten Semester. Neue
Audio-Quellen kommen als Zeilen in die Asset-Tabelle (Tabelle 9), nicht als
eigenes Unterkapitel.
Warum: Für die Bewertung zählt, dass der Prüfer die geforderten Punkte findet,
nicht wie ausführlich sie beschrieben sind. Eine Tabellenzeile mit Quelle und
Lizenz erfüllt den Nachweis vollständig; ein Unterkapitel je Sound würde den
Text doppeln.
Verworfen: Feature-Beschreibungen als Fließtext; Audio-Lizenzen als eigenes
Kapitel wie die Texturquellen in 12.1 bis 12.3.

## 2026-08-12 — Eigene Unity-Version trotz abweichender Vorgabe
Was: Das Projekt läuft auf `6000.5.2f1` und weicht damit von den beiden in
der Aufgabenstellung genannten Versionen ab.
Warum: Die Dozentin hat persönlich freigegeben, dass eine eigene Version
gewählt werden darf (Isor, 2026-08-12). Kein Handlungsbedarf — hier
festgehalten, falls die Abweichung später jemandem auffällt.
Verworfen: Rückbau auf eine der Vorgabe-Versionen.


## 2026-08-17 — Abgabe in zwei Uploads, erster Stand vollständig
Was: Am 17.08. wurden beide Portfolios vollständig gepackt und hochgeladen,
obwohl das Lernziel S3 noch offen ist. Ein zweiter Upload nach dem Polishing
ersetzt den ersten.
Warum: Ein vollständiger, benotbarer Stand auf dem Server nimmt das Risiko
aus den letzten vier Tagen. Was liegt, kann nicht mehr schiefgehen.
Verworfen: erst nach dem Polishing hochladen; nur eines der beiden Module
vorab abgeben.

## 2026-08-17 — KI-Kennzeichnung im TDD unter Tabelle 1
Was: Der Absatz zur KI-Nutzung steht unter der Beschriftung von Tabelle 1
(Entwicklungsumgebung), nicht auf der Titelseite und nicht als eigenes Kapitel.
Warum: Dort stehen Claude und ChatGPT ohnehin schon als Werkzeuge in der
Tabelle — der Leser trifft die Erklärung im Zusammenhang. Ein eigenes Kapitel
hätte alle Nummern dahinter verschoben.
Verworfen: Titelseite unter der Rechtevereinbarung (erste Umsetzung, von Isor
verworfen — wirkt dort deplatziert); eigenes Kapitel 15.

## 2026-08-17 — Keine KI-Kennzeichnung im S4-Dokument
Was: Die Ausarbeitung „Arbeiten nach akademischen Standards" bekommt keinen
KI-Hinweis.
Warum: Isor hat den Text vollständig selbst verfasst. Eine Erklärung über
Hilfsmittel, die nicht benutzt wurden, wäre schlicht falsch.
Verworfen: denselben Absatz wie im TDD einsetzen (von Claude vorgeschlagen).

## 2026-08-17 — Audiopakete als Block statt eigener Unterkapitel
Was: Die sieben Audiopakete stehen als Zeilen in Tabelle 9 plus ein Absatz
nach der Einleitung von Kapitel 12; sie bekommen keine eigenen Unterkapitel
wie die fünf Bild-Assets.
Warum: Alle sieben sind CC0 — dieselbe Antwort auf alle fünf Prüfpunkte.
Sieben fast gleiche Unterkapitel hätten den Text aufgebläht, ohne etwas zu
zeigen. Der Absatz steht bewusst vor der Tabelle, damit der Leser vorher
weiß, warum auf zwölf Assets nur fünf Unterkapitel folgen.
Verworfen: je Paket ein Unterkapitel; den Absatz unter die Tabelle setzen
(erste Umsetzung, von Isor verworfen).

## 2026-08-17 — Ältere Videos und TDD-Abbildungen bleiben in der Abgabe
Was: Die zu kurzen Entwicklungsvideos und die `Abbildung`-Screenshots bleiben
in den Aufgabenordnern, obwohl sie die Vorgabe für Press-Material verfehlen.
Das jeweilige Abgabevideo wird stattdessen im READ_ME benannt.
Warum: Isor will sie als Beleg behalten, falls etwas schiefgeht. Und in
Aufgabe 2 sind die Shader- und VFX-Graphen sogar die Antwort auf das
Feedbackelement „Lassen sich die Materialeigenschaften flexibel einstellen?".
Verworfen: sie ins Archiv verschieben (von Claude vorgeschlagen, zweimal).

## 2026-08-17 — Build vom 16.08. trotz geänderter Szene behalten
Was: In beiden `release`-Ordnern liegt der Build vom 16.08., obwohl die Szene
am 17.08. um 18:22 mit 21.354 platzierten Bäumen neu gespeichert wurde.
Warum: Der Build zeigt eine gültige generierte Welt und läuft; ein Neubau war
Isor den Aufwand nicht wert (Isor, 17.08.).
Verworfen: vor dem Zippen neu bauen, damit `src` und `release` denselben Stand
zeigen (von Claude empfohlen).

## 2026-08-19 — Balkendiagramm kommt nicht ins TDD
Was: Die Grafik der Messreihe wurde erzeugt, aber nicht in Kapitel 6.5 neben
Tabelle 8 eingesetzt. Das TDD bleibt unverändert.
Warum: Isor hält den Aufwand am Dokument für nicht lohnend; die verbleibende
Zeit geht in den Spielstand. Die Grafik erreicht die Bewertung trotzdem, weil
sie als `Messreihe_Balkendiagramm.png` im Messungs-Ordner der D003-Abgabe
liegt und im `Messreihen_README.md` genannt ist — dort, wo auch die sechs
Rohlogs liegen.
Verworfen: Einbau über `Verweise → Beschriftung einfügen` samt Querverweis
und F9-Durchlauf (von Claude empfohlen — die Aufgabenstellung nennt
visualisierte Performancedaten ausdrücklich, und die Dozentin hat am 18.08.
grafische Auswertungen gewünscht). Die Textbausteine dafür liegen fertig in
`Arbeitsdateien\Textbaustein_Abbildung_Messreihe.txt`, falls es doch noch
gemacht wird.

## 2026-08-19 — Zweiter Upload am Donnerstagabend, nicht heute
Was: Mi 19.08. und Do 20.08. wird gebaut, hochgeladen wird erst Do abends.
Warum: Ein zweiter Upload mit nur einem Feature lohnt den Aufwand nicht —
Build, beide `release`-Ordner, `src` nachziehen, zippen und hochladen kosten
rund zwei Stunden, unabhängig davon, wie viel drin ist. Der Freitag bis 20:00
bleibt als Puffer.
Risiko, bewusst getragen: Bis zum Upload ist Stand 1 vom 17.08. der einzige
bewertbare Stand. Fällt der Donnerstag aus, zählt nichts von dieser Woche.
Verworfen: heute Abend hochladen und morgen einen dritten Stand nachschieben.

## 2026-09-07 — Engine- und Sprachfokus: Unreal + C++ für Studium, Isor's Tower und Beruf

Was: Ab heute läuft alles auf einem Stack — Modul 5-101, die
Berufsvorbereitung und der Tower-Neustart auf **Unreal Engine + C++**
(kurz: die **Stack-Entscheidung**).
Die beiden C++-Pflichtaufgaben werden darauf ausgelegt: das
Konsolenprojekt (Lane Defender) als C++-Lernumgebung, der
3D-Model-Viewer als Shader-Labor für den Stylized-Look des Towers.
Entschieden von Isor am Abend der Moduleinführung, nach ausführlicher
Abwägung mit Claude.

Warum: Das Modul verlangt C++ ohnehin (Konsolenprojekt, OpenGL-Viewer,
Portfolio-Kriterium „Ich beherrsche C++") und lehrt Unreal
(27.10.–17.11.) direkt vor der Prototyp-Phase — mit Unity liefe die
Hauptproduktion neben dem Unterricht her, mit Unreal in ihm. Dazu
Isors eigene Berufslogik: C++ → C# ist der leichte Wechsel, umgekehrt
der schwere; C++ öffnet Games- und Nicht-Games-Türen (u. a. Omega
Robotik). Drittens das Ein-Gleis-Bedürfnis: Unity hätte drei parallele
Stränge bedeutet (C++-Pflichtaufgaben, C#-Produktion,
C++-Jobvorbereitung). Die Engine-Eignung fürs eigene Spiel (stylized
RPG, KI-lastig, Steam, solo) ist keine Falle — Belege auf beiden
Seiten (Unreal u. a. Manor Lords, Palworld); der Look hängt am Shader,
nicht an der Engine. Die Unreal-Empfehlung des Dozenten (erklärter
Unreal-Fan) steht damit nicht allein — das Curriculum bestätigt die
Richtung unabhängig.

Verworfen: Unity + C#. Die Vorteile — vertraute Umgebung, schnellster
Produktionsstart, flüssigere Code-Iteration — wiegen die drei
parallelen Gleise und die fehlende Unterrichts-Rückendeckung nicht
auf; es wäre nur die bessere Wahl, wenn schnellstes Solo-Indie-Shipping
das einzige Ziel wäre. Ebenso verworfen: die Strategie vom 2026-09-06,
Unreal/C++ nur als Parallelstrang neben dem Unity-Tower zu führen.

Notausgang, damit nicht neu verhandelt wird: Kontrollpunkt ist die
Prototyp-Phase (Ende Nov., vor dem Pitch am 2026-12-03). Steht bis
dahin kein kleiner spielbarer Unreal-Prototyp, wechselt die
Hauptproduktion zurück auf Unity; die C++-Pflichtaufgaben bleiben
davon unberührt. **Bis zu diesem Kontrollpunkt wird die Entscheidung
nicht wieder aufgemacht** — bei Zweifel wird dieser Eintrag gelesen
statt neu diskutiert (von Isor ausdrücklich so gewünscht).

Folgen: Das Semester-Spiel wird eine Variante in der Tower-Welt —
Spielform und Umfang entscheidet das GDD, die Spielidee wird vorab mit
der Fachbereichsleitung abgesprochen (verlangt die Aufgabe ohnehin).
Multiplayer-tauglich gebaut wird von Anfang an; ob Multiplayer
mitliefert oder auf Singleplayer gedrosselt wird, entscheidet das GDD.
Der Tower-Neustart in Unreal gehört beim Design-Neustart in die
DECISIONS des Projekts. `Kern/CODE_GUIDELINES.md` ist um
C++-Konventionen zu ergänzen (SAE-Konvention fürs Konsolenprojekt,
Epic C++ Coding Standard fürs Spiel) — offener Punkt für die ROADMAP.

Fortgeführt am 2026-10-01: Kontrollpunkt und Spielziel sind neu
gefasst — siehe „2026-10-01 — Engine-Kontrollpunkt vorgezogen" und
„2026-10-01 — Semester-Spiel: eigenständiges kleines Spiel statt
Tower-Variante". Die Herleitung hier gilt weiter.

## 2026-09-08 — Semester-3-Roadmap: Frontloading mit 24-Stunden-Wochen

Was: Die Semester-Roadmap (Phasenplan in `ROADMAP.md` → „Der Phasenplan
— beschlossen am 2026-09-08") steht auf drei Grundsätzen.
**Frontloading:** Jede Abgabe soll vor dem geschätzten Termin und vor
dem zugehörigen Unterricht fertig sein — das Konsolenprojekt bis
~05.10., der 3D-Model-Viewer direkt danach im Oktober-Fenster mit
OpenGL im Selbststudium (der Unterricht ab 29.10. wird Vertiefung),
damit ab dem Unreal-Block alles ins Spielprojekt geht (Isor: „immer
versuchen, früher fertig zu werden als Abgabe und Unterricht").
**24 Stunden je Woche als Rechengrundlage:** Mo–Fr etwa zwei Stunden am
Tag, Sa und So je acht bis neun; mehr geht, wird aber nicht verplant —
der Überschuss ist die Crunch-Reserve. **Schätzlogik:** Vorjahresdaten
plus Versatzspanne +5,7 bis +6,6 Monate, kalibriert an den vier festen
Präsentationsterminen; jede Schätzung gilt nur, bis Isors echter
Canvas-Termin sie ersetzt. Dazu die Puffer-Regel: eine Woche vor jedem
Fixtermin Feature-Stopp, die Betreuungstermine 07.01./28.01./11.02.
dienen als Generalproben für Alpha/Beta/Gold.

Warum: Hinten ist dieses Semester dichter als das des Vorjahrgangs —
zwischen Pitch und Goldmaster bleiben nach Abzug der Weihnachtslücke
rund 60 % von dessen Bauzeit, Alpha→Beta drei statt sechs Wochen. Der
Ausgleich kann nur vorn passieren, wo der Stundenplan bis zum 27.10.
Luft lässt. „Bronze/Silber/Gold" (Isors Zuruf vom 2026-08-30) sind die
Uni-Meilensteine selbst; eigene Scope-Stufen braucht es nicht — die
Muss-Listen je Meilenstein schreibt das GDD.

Verworfen: der Model-Viewer nach Vorjahresmuster im November (~05.11. —
dichtester Monat, kollidiert mit Prototyp und Stack-Kontrollpunkt); ihn
hinter den Pitch zu schieben (Claudes Empfehlung — hätte mit dem
Alpha-Bau kollidiert und bricht das Frontloading); ihn neben dem
Prototyp zu strecken.

Fortgeführt am 2026-09-14: Schätzlogik und Puffer-Regel sind durch
„2026-09-14 — Fertig-vor-fällig" ersetzt (echte Termine liegen vor);
Frontloading und die 24-Stunden-Rechnung gelten unverändert weiter.

## 2026-09-08 — Unity-Version des Altstands: bei Wiederanfassen die Blattversion
Was: Solange der Unity-Altstand des Towers ruht, wird seine
Unity-Version nicht angefasst. Wird wieder in Unity gearbeitet, gilt
sicherheitshalber die Version vom aktuellen SAE-Versionsblatt (Stand
Studienjahr 0925: 6000.0.59f2). Ansage der Fachleiterin, von Isor am
2026-09-08 so übernommen.
Warum: Die Fachleiterin nennt die Unity-Version „aktuell egal" — ein
Upgrade ohne Anlass riskiert den eingefrorenen Stand, ein Arbeiten auf
einer als veraltet markierten Version die Kompatibilität einer Abgabe.
Ergänzt den Eintrag „2026-08-12 — Eigene Unity-Version trotz
abweichender Vorgabe": Der galt der damals laufenden Abgabe mit
persönlicher Freigabe, dieser hier dem ruhenden Altstand.
Verworfen: sofortiges Upgrade des ruhenden Altstands (Aufwand ohne
Nutzen); dauerhaft auf der alten Version bleiben (vom Blatt
ausdrücklich als veraltet gestrichen).

## 2026-09-14 — Fertig-vor-fällig: Phasenplan an den echten Abgabeterminen

Was: Mit den echten Canvas-Terminen (`Semester_3/STUNDENPLAN.md`) ist
der Phasenplan neu geschnitten (`ROADMAP.md` → „Der Phasenplan —
beschlossen am 2026-09-08"). Jede Phase endet mit einem **Fertig-Ziel
vor dem Abgabetermin** — der Puffer ist damit eingebaut und das
Fertig-Ziel ist zugleich der Feature-Stopp. Der Plan trägt nur zwei
Terminarten, Fertig-Ziele und Abgabetermine; Projekt-Meilensteine
werden erst beim Start der jeweiligen Phase dazwischengesetzt, damit
ablesbar ist, in welcher Phase man steht und ob man im Verzug ist
(Isor). Die Betreuungstermine 07.01./28.01./11.02. prüfen als
Vortag-Checks den fertigen Stand — sie sind keine
Präsentations-Generalproben, denn die Abgabe liegt vor der Präsentation.
Ersetzt an „2026-09-08 — Semester-3-Roadmap" die Schätzlogik und die
Puffer-Regel; Frontloading und 24-Stunden-Rechnung gelten weiter.

Warum: Die echten Termine zeigen zweierlei. Jede Projekt-Abgabe ist
freitags fällig, die Präsentation folgt erst am Donnerstag danach —
wer auf die Präsentation plant, verpasst die Abgabe (Alpha: Abgabe
08.01., Präsentation 14.01.; die Weihnachtslücke ist damit Bauzeit).
Und das Konsolenprojekt ist am 02.10. statt ~15.10. fällig — ohne
eigenes Fertig-Ziel davor bliebe kein Puffer.

Verworfen: die Phasen bis zum Abgabetag laufen lassen (kein Puffer,
die Abgabewoche wäre Bauzeit); die Präsentationstermine als
Planungsanker behalten (die Abgabe ist früher fällig); alle
Meilensteine schon jetzt setzen (vor dem Start einer Phase nur
Rauschen).

## 2026-10-01 — Bewertungslage Semester 3: nur das Spielprojekt wird benotet

Was: Nach Isors Gespräch mit der OCE am 01.10. gilt: Konsolenprojekt,
Game Jam (08./15.10., `Semester_3/STUNDENPLAN.md`) und 3D-Model-Viewer
sind reine Abhak-Kriterien ohne Benotung und ohne Extrapunkte; bewertet
wird allein das Spielprojekt (Pitch, Prototyp und die Folgestufen). Das
Konsolenprojekt hat die OCE am gezeigten Stand vom 01.10. bereits als
bestanden bezeichnet. Konsequenz: Der Aufwand je Abhak-Aufgabe geht auf
das Minimum, die frei werdende Zeit ins Spielprojekt. Nach Isors
Verständnis sind zudem nur Zwischenprüfung (18.12.) und Portfolio
(26.02.) harte Termine, die übrigen Abgaben formativ — unbestätigt,
wird bei Gelegenheit in den Canvas-Kriterien gegengelesen.
Warum: Zeit gehört dorthin, wo bewertet wird; das verschärft das
Frontloading-Prinzip („2026-09-08 — Semester-3-Roadmap"), statt ihm zu
widersprechen.
Verworfen: in Abhak-Aufgaben Qualität über das Kriterium hinaus bauen
(bringt keine Note und kostet Spielprojekt-Zeit).

## 2026-10-01 — 3D-Model-Viewer minimal: früh abgeben, Feedback statt Tiefe

Was: Der Viewer erfüllt nur die Minimalkriterien der Aufgabenstellung
plus einen bewusst simplen Toon-Shader. Vor dem Bau wird die
Aufgabenstellung (`Semester_3/VORJAHR_AUFGABEN.md`, Aufgabe 2) einmal
gegen eine Minimal-Checkliste gelesen. Abgabe so früh wie möglich
(Ziel ~23./24.10., Frist 30.10.), danach fragt Isor die OCE, ob der
Stand reicht oder etwas nachkommen muss. Arbeitsteilung: Claude
schreibt das Drumherum (Fenster, Laden, Boilerplate), Isor baut und
versteht den Shader-Teil.
Warum: Abhak-Kriterium (siehe Bewertungslage-Eintrag oben); die
Feedback-Frage macht das Kriterium verbindlich statt geraten. Der
Toon-Shader ist der einzige Teil mit Wiederverwendungswert für den
Stylized-Look des Semester-Spiels. OpenGL/GLFW-Tiefe lohnt laut OCE
nur für eigene Engines/handgeschriebene Shader — kein aktuelles Ziel.
Verworfen: der Viewer als vertieftes Shader-Labor (Stretch-Ziel vom
2026-09-11) — bei reiner Abhak-Bewertung Aufwand ohne Gegenwert.

## 2026-10-01 — Engine-Kontrollpunkt vorgezogen: Entscheidung bis 2026-11-02 nach Hands-on

Was: Fortführung von „2026-09-07 — Engine- und Sprachfokus". Die
Engine des Semester-Spiels wird nicht mehr am Prototyp-Fallbeil Ende
November entschieden, sondern früher und mit eigener Anschauung: Nach
der Viewer-Abgabe sehen sich Isor und Claude Unreal gemeinsam an
(Toolchain-Test plus etwa zwei Mini-Übungen, ~24.10.–01.11., parallel
startet am 27.10. der Unterrichtsblock). **Entscheidung spätestens
So 02.11.** — danach bleiben 3,5 Wochen für den Prototyp bis 27.11.
Isors Tendenz heute: 80 % Unity/C#, 20 % Unreal/C++. Bis zur
Entscheidung läuft das Spielkonzept engine-neutral (Core Loop, Idee,
Pitch-Material). Der Unreal-Unterricht wird in jedem Fall besucht —
Lernschiene ohne Lieferdruck, kein zweites Produktionsgleis. Und
grundsätzlich: **eine Stack-Entscheidung pro Portfolio-Spiel** — nach
dem Goldmaster wird für das nächste Spiel neu entschieden, dann mit
dem ganzen Unreal-Unterricht als Erfahrung.
Warum: Neue Datenlage statt Grübelschleife — die Bewertungslage
(Eintrag oben), der OCE-Rat, das Zeugnisprojekt nicht im unsicheren
neuen Stack zu bauen, und das geänderte Spielziel (Eintrag unten).
Zeitrechnung (Schätzung vom 01.10., 24-h-Wochen-Maßstab): Unity-Pfad
~140 h fürs Spiel, Unreal-Pfad ~50 h im fremden Stack, weil nutzbare
Zeit erst mit dem Unterrichtsblock beginnt. Hands-on ersetzt
Vermutung; das feste Datum verhindert die Endlos-Verhandlung.
Verworfen: Unity sofort festlegen (Claudes Empfehlung — Isor will
erst selbst in Unreal gearbeitet haben, bevor er entscheidet); am
Fallbeil Ende November festhalten (verbrennt die Pitch- und
Prototyp-Phase im womöglich falschen Stack).

## 2026-10-01 — Semester-Spiel: eigenständiges kleines Spiel statt Tower-Variante

Was: Das Semester-Spiel gehört nicht mehr zum Tower-Universum. Ziel
ist ein kleines eigenständiges Spiel mit simplem, ansprechendem Core
Loop, theoretisch releasefähig, gern mit fertigen Materialien/Assets
statt Eigenbau. Dahinter steht Isors Portfolio-Strategie: erst drei,
vier kleine Spiele fertig machen und veröffentlichen, dann das
Haupt-Traumprojekt — und Bewerbungen ab ~März 2027 (nach der
Portfolio-Abgabe 26.02.), vor allem auf C#/Unity-Stellen. Ersetzt die
„Folgen"-Festlegung des Eintrags 2026-09-07 (Variante in der
Tower-Welt, multiplayer-tauglich).
Warum: Kleine fertige Spiele lehren die Basis-Erfahrung, füllen das
Portfolio und senken das Fehlerrisiko im späteren Hauptprojekt; ein
Tower-Spiel hätte die große Design-Last des Universums an ein
Abhak-Semesterprojekt gebunden.
Verworfen: Minigame im Tower-Universum (Beschluss vom 2026-09-07);
direkt mit dem Hauptprojekt beginnen.

## 2026-10-09 — Engine-Entscheid: Das Semester-Spiel entsteht in Unity

Was: Der Kontrollpunkt vom 2026-10-01 ist **vorzeitig eingelöst** —
das Semester-Spiel wird in **Unity/C#** gebaut. Vorentschieden in der
Reflexionsrunde vom 08.10. nachts, ausgeschlafen bestätigt am 09.10.
(„Das ist festgesetzt"). Die Unreal-Hands-on-Phase (~24.10.–01.11.)
entfällt als Entscheidungsgrundlage; der Unreal-Unterricht ab 27.10.
wird weiter besucht — Lernschiene ohne Lieferdruck. Es bleibt bei
einer Stack-Entscheidung pro Portfolio-Spiel (nach dem Goldmaster
wird neu entschieden).
Warum: Eigener Hands-on-Befund aus zwei C++-Projekten (Lane Defender,
Model-Viewer) statt der geplanten Unreal-Mini-Übungen — C++ trägt
fürs Lernen, ist für ein Portfolio-Hauptstück bis zum Prototyp
27.11. aber noch zu bröckelig; C#/Unity ist zugleich der
Bewerbungsfokus (~März 2027), und das frische Grafik-Verständnis aus
dem Viewer (Shader, Pipeline, Culling) zahlt direkt auf Unity ein.
Verworfen: die Unreal-Hands-on-Phase abwarten (neue Datenlage — zwei
eigene C++-Projekte sind Anschauung genug, und jeder gewonnene Tag
gehört jetzt dem Pitch); Unreal fürs Semester-Spiel.

## 2026-10-13 — Zwei Konzepte parallel bis zur Wahl der Dozentin

Was: Für das Semester-Spiel entstehen zwei vollständige GDDs
nebeneinander: Isor's Outbreak (`Projekte/Isors_Outbreak/`) und die
Weg-Bau-Tower-Defense Isor's Detour (`Projekte/Isors_Detour/`). Beide
gehen an die Dozentin; sie wählt, welches das Semester-Spiel wird, und
gibt erneut Feedback. Das nicht gewählte Konzept bleibt als fertiges
GDD für ein späteres Spiel liegen. Reihenfolge: erst das Outbreak-GDD
(läuft in einer eigenen Session weiter), danach Detour. Ziel: beide
fertig bis Do/Fr 15./16.10., dann gehen sie zusammen an die Dozentin.
Warum: Das Freigabe-Feedback vom 2026-10-12 (`LOG.md`) hält Outbreak
in der Formulierung für zu groß: zu viele ineinandergreifende Systeme,
kein klarer Fokus, ein 3D-Echtzeit-Kampfsystem ausdrücklich abgeraten.
Detour trifft die von ihr genannte TD-Richtung (einfache Gegner-KI auf
einem Pfad, Vielfalt in den Türmen) und bringt mit dem selbst gebauten
Weg einen eigenen Kniff mit. Isor will Outbreak trotzdem nicht
verwerfen; zwei fertige Konzepte zahlen zugleich auf das Ziel „zwei
fertige Spiele bis Studienende" ein (`ROADMAP.md`).
Verworfen: sofortiger Wechsel auf Detour (Claudes Vergleich vom
2026-10-12 sah Detour vorn — Isor will beide ausarbeiten und die
Dozentin wählen lassen); die Idle-Clicker-TD als drittes Konzept
(trägt weder Koop noch 3D-Figur und zeigt als Programmierprojekt
wenig); Outbreak unverändert weiterführen (widerspricht dem Feedback).

## 2026-10-20 — Semester-Spiel: Pathmakers TD; It's D.O.T wird privates Projekt

Was: Das Semester-Spiel des Moduls 5FSC0XD101_P ist **Pathmakers TD**.
It's D.O.T wird privates Projekt ohne Termin; die Schicht
`Projekte/Its_DOT/` bleibt bestehen und wird nicht archiviert. Die am
2026-10-17/18 begonnene D.O.T-Testarea wird nicht fortgeführt; ihr
Netzwerk- und Spieler-Teil ist für Pathmakers TD weiter nutzbar, weil
auch dort vier Spieler über Relay zusammenkommen. Nächste Schritte:
Prototyp bauen und das GDD daran nachziehen. Schließt „2026-10-13 —
Zwei Konzepte parallel bis zur Wahl der Dozentin" ab — der dort
beschriebene Ablauf ist eingetreten.
Warum: Die Dozentin hat im Discord-Durchgang vom 2026-10-20 (`LOG.md`)
Pathmakers TD empfohlen, mit drei Begründungen: fokussierter und mit
weniger aufeinander abzustimmenden Systemen; kein Action-Combat nötig,
weil Projektile und Schadensradien genügen; rundenbasiert mit
getrennten Gebieten, was die Echtzeit-Synchronisierung im Netz
entschärft. Ausschlaggebend war ihr Qualitäts-Argument: In Erinnerung
bleibt, wie gut sich das Gameplay anfühlt, und sie riet ausdrücklich
davon ab, ein Spiel auf eine Mechanik zu bauen, die man nicht zu
optimieren vorhat — in D.O.T wäre das der Kampf-Schnitt vom 2026-10-14
gewesen (je Waffe nur ein Basisangriff). Isors eigene Gründe:
Pathmakers TD lässt sich im Zeitrahmen ruhiger und sauberer
ausarbeiten und verspricht damit das bessere Portfolio-Ergebnis; ein
wirklich ausgereiftes D.O.T schätzt er auf etwa ein Jahr Arbeit
(eigene Schätzung, nicht gemessen). Technisch lag das Risiko von
D.O.T ohnehin nicht bei der Gegner-KI, sondern bei der Navigation der
Gegner um frei gebaute Mauern im Netz.
Verworfen: It's D.O.T als Semester-Spiel trotz der höheren Motivation
(Isor am 2026-10-20: „von der Motivation ist das DOT mein Favorit");
die Testarea bis 31.10. als Entscheidungsgrundlage abwarten (das
Qualitäts-Argument hängt nicht am Messergebnis — es gilt auch dann,
wenn die Technik trägt); It's D.O.T archivieren (bleibt als privates
Projekt liegen).

## 2026-10-20 — Material sammeln ab jetzt, veröffentlichen später

Was: Zu jedem Projekt wird ab sofort laufend Rohmaterial gesammelt:
Clips, Screenshots und kurze Videos, ungeschnitten, in
`02_Projekte\<Projekt>\Media\` des Datenbaums (`Kern/PFADE.md` →
`DATENBAUM`), benannt mit Datum und Baustein-Kürzel vorn
(`2026-10-20_B1_Spieler_laeuft.mp4`). Gegriffen werden der erste Lauf
eines Systems, sichtbare Vorher-Nachher-Änderungen und ein Clip am
Baustein-Ende. Veröffentlicht wird davon zunächst nichts: Twitch und
Publikumsaufbau beginnen erst, wenn wieder Zeit ist, womöglich erst
nach dem Studium. Unberührt davon bleibt die arbeitgeberseitige Hälfte
— Portfolio-Seite und spielbare Builds —, weil sie mit der
Portfolio-Abgabe Ende Februar ohnehin fällig ist. Social Networking ist
keine Studienleistung der SAE (Isor, 2026-10-20).
Warum: Rohmaterial ist das Einzige, was durch Warten wirklich verloren
geht; der Moment, in dem ein System zum ersten Mal läuft, lässt sich
nicht nachproduzieren. Sammeln kostet Minuten und fällt am
Baustein-Ende ohnehin an, Veröffentlichen kostet Stunden und
Aufmerksamkeit, die bis zum Goldmaster dem Spielprojekt gehören. Ein
Publikum entsteht zudem erst an einem veröffentlichten Spiel; vorher
postet man auf etwas, das es noch nicht gibt. Die Beschriftung liefert
der Harness gratis: Datum und Baustein-Kürzel im Dateinamen plus das
LOG der Schicht genügen, um einen Clip später einzuordnen.
Verworfen: jetzt mit Social Media anfangen (nimmt Zeit vom
Semesterprojekt, und ein leerer Account wird älter, nicht größer); gar
nicht sammeln und das Material später nachproduzieren (bei Erstläufen
unmöglich); je Clip eine Notizdatei (Aufwand, den die Gewohnheit nicht
überlebt).

## 2026-11-26 — Grindstone-Ritual je Uni-Arbeitsblock

Was: Zu jeder Uni-Aufgabe läuft ein Grindstone-Slice je
Arbeitsblock. Claude erinnert am Blockbeginn an den Timer und
liefert ungefragt eine Slice-Notiz zum Einfügen; am Blockende nennt
Isor die gemessene Zeit, und Claude trägt sie ins Log der Schicht
und in die „wird nachgetragen"-Felder des GDD-Abschnitts „Plan gegen
Wirklichkeit" ein. Tabellen werden früh als Felder angelegt und erst
mit Messwerten gefüllt; ungetrackte Strecken werden als Untergrenze
vermerkt, nie geschätzt eingetragen.
Warum: Die Schätz-Kalibrierung des Zeitplans lebt von echten Zahlen,
und ohne Erinnerung fällt der Timer aus — belegt am GDD-Slice, der
erst nachträglich mit einer Grobschätzung angelegt wurde.
Entschieden von Isor (Ansage beim GDD-Bau, 2026-11-26).
