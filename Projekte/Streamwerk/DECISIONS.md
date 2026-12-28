# DECISIONS.md — Entscheidungen Streamwerk

Ownership: Nur Entscheidungen zu Streamwerk, dem eigenen Stream-System
(C#-Zentrale plus Browser-Anzeigen) — was entschieden wurde, warum, und
welche Alternativen verworfen wurden. Kein Plan (das ist die ROADMAP
dieser Schicht), kein Ereignis (das ist das LOG). Kanal, OBS-Aufbau,
Grafik und Gewerbe besitzt der STREAMLOG im Datenbaum unter `06_Stream\`
(`Kern/PFADE.md` → `DATENBAUM`).
Format: `## JJJJ-MM-TT — Titel` mit **Was** / **Warum** / **Verworfen**,
je ein bis zwei Zeilen. **Älteste oben**, wie in einer Chronik.
Überholte Einträge wandern ins Archiv der Schicht (wird beim ersten
Fall angelegt), mit Angabe, wodurch sie abgelöst wurden.

## 2026-12-22 — Eigene Projekt-Schicht, Gründungsentscheidungen bleiben im STREAMLOG

Was: Streamwerk bekommt die Schicht `Projekte/Streamwerk/` (DECISIONS,
ROADMAP, LOG) und die Marke `PROJEKT_STREAMWERK` in `Kern/PFADE.md`.
Entscheidungen zum Code stehen ab jetzt hier. Die Gründungsentscheidungen
vom selben Abend (eigenes System statt Twitch-Widgets, Zentrale als
einzige Stelle mit Twitch-Zugang, Anzeigen als Browser-Quellen, Claude
schreibt den Code) werden nicht kopiert: Sie stehen im STREAMLOG unter
„2026-12-22 (abends) — Streamwerk: eigenes System statt Twitch-Widgets".
Warum: Je Projekt eine Schicht (`Kern/DOC_RULES.md`, Abschnitt 10), und
Code-Entscheidungen sollen sich nicht mit Kanal- und Gewerbe-Themen
mischen. Entschieden von Isor beim Session-Start.
Verworfen: STREAMLOG bleibt allein führend (weniger Dateien, aber
gemischte Themen) · später entscheiden und vorläufig dort weiterschreiben.

## 2026-12-22 — Zielbild: ein Programm mit eigenem Fenster

Was: Isors Ziel in seinen Worten: auf die exe klicken, ein Fenster geht
auf mit dem Programm, das ihn zu einem besseren Streamer macht. Die
Reihenfolge hat er Claude überlassen: erst der Statistik-Sammler, dann
das eigene Fenster, dann die Auswertung im Fenster.
Warum: Zahlen eines Streams lassen sich nachträglich nicht mehr holen,
und die nächsten Streams sind für den 24. bis 26.12. geplant. Ein
Fenster ohne Daten zeigt nichts, was der Browser nicht schon zeigt.
Verworfen: zuerst das Fenster (sichtbarer, aber die Feiertags-Streams
blieben ungemessen).

## 2026-12-22 — Statistik-Sammler: eine Datei je Stream, nur anhängen

Was: `StreamRecorder` schreibt je Stream eine `.jsonl`-Datei: eine Zeile
je Messpunkt (etwa alle 30 s: Zuschauer, Follower, Titel, Spiel) und
eine je Ereignis (Follow, Abo, Bits, Raid). Ob ein Stream läuft, fragt
die bestehende Schleife bei Twitch ab; der Dateiname kommt aus Twitchs
Startzeit und Stream-ID. Der Ablageort steht als `dataFolder` in der
lokalen Konfiguration, bei Isor `C:\IsorBackup\06_Stream\Statistik\`.
Warum: Angehängte Zeilen überstehen einen Absturz. Die Stream-ID im
Namen lässt einen Neustart mitten im Stream in derselben Datei
weiterlaufen. Die Abfrage braucht kein neues Leserecht. Messdaten
gehören dorthin, wo die Sicherung hinreicht.
Verworfen: eine JSON-Datei, die je Messpunkt neu geschrieben wird
(Absturz kostet die Datei) · eine Datenbank (Abhängigkeit ohne Nutzen
bei einem Messpunkt je 30 s) · Twitchs Ereignisse „Stream an/aus" und
Titelwechsel (Titel und Spiel stehen ohnehin in jedem Messpunkt) ·
Daten im Repo-Ordner (von git ignoriert, von keiner Sicherung erfasst).

## 2026-12-22 — Eigenes Fenster: WinForms mit WebView2, Zentrale im selben Prozess

Was: Streamwerk ist ein Windows-Programm ohne Konsole (`Streamwerk.exe`,
gebaut nach `app\`). Ein WinForms-Fenster zeigt das Kontrollpult über
WebView2, die eingebaute Browser-Technik von Edge. Die Zentrale läuft
im selben Prozess (`HubHost`), schreibt ihr Protokoll in eine Datei
statt in die Konsole und zeigt die Twitch-Anmeldung im Fenster. Fenster
zu heißt Zentrale aus.
Warum: Ein Prozess und eine exe statt Konsole plus Browser-Tab. Die
Seiten bleiben Webseiten, weil OBS dieselben als Browser-Quellen zeigt;
das Kontrollpult wird so nicht doppelt gebaut, und die Auswertung kann
später Web-Grafik nutzen. WebView2 ist auf Windows 11 vorinstalliert.
Verworfen: Edge im App-Modus aus der Startdatei (kein eigenes Programm,
zwei Prozesse, Fenster schließen beendet die Zentrale nicht) · die
Oberfläche nativ neu bauen (Kontrollpult doppelt, OBS braucht die
Seiten trotzdem) · Electron (zweite Laufzeit neben .NET).

## 2026-12-22 — Oberfläche: Seitenleiste mit Übersicht, Streams und Alerts

Was: Das Fenster zeigt eine Seite (`overlay/app.html`) mit Seitenleiste
und drei Bereichen. „Übersicht" beantwortet zuerst „bin ich live?" und
trägt, was während eines Streams gebraucht wird (Countdown). „Streams"
zeigt je Stream Kennzahlen und Zuschauer-Kurve. „Alerts" fasst
Einstellungen und Testknöpfe zusammen. Unten in der Leiste steht auf
jeder Seite die Verbindungs-Prüfung (Twitch, Overlays). Zustände tragen
Blau und Orange plus ein eigenes Zeichen, nie Rot gegen Grün. Beenden
fragt einmal nach. Das alte Kontrollpult leitet nur noch weiter.
Warum: Isor hat Gestaltung und Bedienbarkeit Claude überlassen. Das alte
Kontrollpult stellte Stand, Testknöpfe und Einstellungen gleichrangig
auf eine Seite; was selten gebraucht wird, stand neben dem, was im
Stream zählt. Die Verbindungs-Prüfung zeigt vor dem Stream, ob OBS
angeschlossen ist.
Verworfen: eine lange Seite wie bisher · Reiter oben (wenig Platz für
weitere Bereiche) · je Bereich ein eigenes Fenster.

## 2026-12-23 — Keine Namen auf der Platte, Probe-Daten sind Wegwerf-Daten

Was: Streamwerk speichert von Zuschauern nur, **was** geschah (Art und
Menge), nie **wer** es war — weder in der Stream-Datei noch im
Protokoll. Namen werden nur live angezeigt. Ein fremder Stream im
Testmodus (`--watch`) wird in einen Wegwerf-Ordner im Temp-Verzeichnis
gemessen, der beim Start und beim Ende des Probelaufs geleert wird.
Warum: Twitchs Entwickler-Vertrag (gelesen am 2026-12-23, Stand laut
Seite 11/01/2023): Kopien fremder Daten nur als Zwischenspeicher für 24
Stunden (Schedule 1 C); Daten anderer Nutzer nur so lange wie nötig und
mit Einwilligung, Datenschutzhinweis und Löschen auf Wunsch (VI D, VI F,
XIII B). Die Statistik braucht keine Namen. Isors Maßstab: rechtliche
Sicherheit geht vor Funktion.
Offen: Ob die **eigene** Zuschauer-Kurve länger als 24 Stunden liegen
darf, deckt der Wortlaut nicht eindeutig — Grauzone, Isor entscheidet.
Verworfen: Namen speichern und auf Wunsch löschen (verlangt
Datenschutzhinweis und Einwilligung, bringt der Statistik nichts).

## 2026-12-23 — Eigene Zahlen bleiben, Zuschauer-Daten nie

Was: Die Zahlen des eigenen Streams (Zuschauer-Kurve, Follower-Stand,
Titel, Spiel, Zählungen von Ereignissen) bleiben dauerhaft gespeichert.
Von Zuschauern selbst bleibt nichts: angezeigt, dann vergessen. Aus
keiner Datei darf sich zurückverfolgen lassen, wer da war.
Warum: Isors Entscheidung. Es sind reine Zähler über den eigenen Kanal
ohne Bezug zu einer Person, und Twitch gibt dieselben Zahlen selbst als
Export heraus. Die Grauzone im Wortlaut von Schedule 1 C ist damit
bewusst angenommen, nicht übersehen.
Verworfen: Twitch schriftlich fragen und bis dahin behalten (Claudes
Empfehlung; Isor hält die Frage bei reinen Zählern für unnötig) · nach
24 Stunden löschen (nimmt der Auswertung den Sinn).

## 2026-12-23 — Leitplanken-Dokument und Prüf-Agent je Baustein

Was: Die Schicht bekommt `LEITPLANKEN.md` — die Twitch-Regeln mit
Fundstelle und Verweis aufs Original, eigene Regeln und die
Fertig-Linie. Am Ende jedes Bausteins liest ein Agent den Code gegen
dieses Dokument; seine Funde gehen an Isor.
Warum: Isor will bei seiner ersten eigenen App abgesichert sein und eine
Messlatte haben wie im Harness. Eine eigene Fassung macht die Regeln
prüfbar, der Verweis aufs Original fängt ab, was die Fassung verkürzt.
Der Agent prüft unabhängig — er bekommt das Dokument und den Code, nicht
Claudes Urteil.
Abgrenzung: Das Review bleibt in der Hauptsession (`CLAUDE.md`, „Sparsam
arbeiten"). Der Prüf-Agent kommt dazu, er ersetzt es nicht.
Verworfen: die Regeln verteilt in den DECISIONS lassen (nicht als
Prüfliste benutzbar).

## 2026-12-23 — Reiter „Aufbau" als lebende Karte

Was: Das Fenster bekommt einen vierten Bereich, der zeigt, wie
Streamwerk gebaut ist — mit den echten Dateinamen, und lebend: Eine
Meldung läuft sichtbar durch die Stationen. Gebaut wird gleich die
lebende Fassung, keine stehende Vorstufe.
Warum: Isor will am eigenen Programm lernen und den Aufbau live im
Stream erklären können. Die lebende Fassung zeigt den Weg einer Meldung,
statt ihn zu behaupten.
Verworfen: erst eine stehende Karte (Claudes Empfehlung als Zwischen-
schritt; Isor will das Ziel direkt) · eine Karte außerhalb des Programms.

## 2026-12-23 — Nach der ersten Regelprüfung: Protokoll bleibt aus dem Fenster, Zentrale antwortet nur eigenen Seiten

Was: Die Funde 1 bis 8 des ersten Prüflaufs sind behoben, auf Isors Ja.
- Die Statuszeile des Fensters entfällt. Protokollzeilen und rohe
  Fehlertexte erscheinen nirgends mehr im Fenster; den Zustand zeigen
  die Prüfpunkte der Seite.
- Eine Abfragerunde fängt jeden Fehler ab, und jede Anfrage hat eine
  Frist von 15 Sekunden. Nach einem Fehler gilt immer die volle Pause.
- Die Zentrale prüft bei jeder Anfrage, woher sie kommt (Host, Origin,
  Sec-Fetch-Site), und weist alles ab, was nicht von ihren eigenen
  Seiten stammt.
- Der Zugang wird stündlich bei Twitch geprüft. Lehnt Twitch die
  Anmeldung ab, fragt Streamwerk nicht weiter. Die Meldungs-Leitung
  wartet nach jedem Fehlversuch doppelt so lange, höchstens 5 Minuten.
- Das Protokoll nennt weder Dateinamen noch Testnamen, weder den
  Anmelde-Link noch den Kanal eines Probelaufs. Texte, die Zuschauer
  einem Cheer oder Resub mitgeben, werden nicht mehr übernommen.
Warum: Der wichtigste Fund war kein rechtlicher — eine hängende Abfrage
hätte die Zentrale mitten im Stream beendet. Die übrigen schließen
Stellen, an denen eine Regel aus `LEITPLANKEN.md` nur fast galt.
Verworfen: eine Statuszeile mit gefilterten Texten (eine zweite Stelle,
die sauber gehalten werden müsste; die Seite zeigt den Zustand schon) ·
nur bestimmte Fehlerarten abfangen (genau das ließ die Zeitüberschreitung
durch).
Offen: Fund 9 (Ereignisse sekundengenau in der Stream-Datei) wartet auf
Isors Entscheidung.

## 2026-12-23 — Nach der zweiten Regelprüfung: Probe und Stream teilen sich die Anmeldung gefahrlos

Was: Neun der zehn Punkte des zweiten Prüflaufs sind behoben, auf Isors
Ja.
- Bevor Streamwerk eine Anmeldung aufgibt, liest es die Anmelde-Datei
  neu. Hat eine zweite Instanz den Zugang schon erneuert, übernimmt es
  deren Stand. Die Datei wird erst daneben geschrieben und dann
  getauscht.
- Kein Fehler einer einzelnen Overlay-Seite kann die Zentrale mehr
  beenden.
- Nimmt Twitch kein einziges Abo an, zählt das als Fehlversuch — die
  Pause wächst weiter.
- Fehlertexte nennen nur noch den Pfad der Anfrage, nie den Kanal eines
  Probelaufs.
- Die stündliche Prüfung läuft nach jedem Fehler weiter und holt ihn
  nach 5 Minuten nach.
- Ein normaler Start räumt Probe-Dateien weg, die älter als eine Stunde
  sind.
- Der Anmelde-Code steht nicht mehr im Fenster, und eine abgelaufene
  Anmeldung heißt dort auch so.
Warum: Der wichtigste Punkt war wieder einer für den laufenden Stream —
eine Probe hätte der echten Zentrale die Anmeldung nehmen können.
Abgrenzung: Der dritte Prüflauf kommt mit dem nächsten Baustein, nicht
eigens für diese Runde; er liest ohnehin den ganzen Code.
Offen: die sekundengenauen Ereigniszeiten, weiter bei Isor.

## 2026-12-23 — Ereignisse auf die Minute

Was: Die Stream-Datei speichert ein Ereignis (Follow, Abo, Bits, Raid)
mit der Zeit auf die Minute, nicht mehr auf die Sekunde. Die
Messzeilen der Zuschauer-Kurve bleiben sekundengenau.
Warum: Isors Entscheidung zum letzten offenen Fund der Regelprüfung —
„Minuten reichen, Sekunden wären zu viel". Die genaue Sekunde ließe
sich mit Twitchs eigener Follower-Liste abgleichen; der Grundsatz in
`LEITPLANKEN.md` will, dass eine Datei möglichst wenig darüber verrät,
wer da war.
Grenze: Das Runden macht die Zuordnung gröber, nicht unmöglich. Der
Rest steht in `LEITPLANKEN.md` unter „Bekannte offene Stelle".
Verworfen: sekundengenau lassen und nur vermerken (Claudes Empfehlung)
· Ereignisse ganz ohne Zeit (nimmt der Kurve ihre Zeichen).

## 2026-12-23 — Twitch meldet, Streamwerk fragt nur noch das Nötige

Was: Ob der Stream läuft und ob Titel oder Spiel sich ändern, meldet
Twitch jetzt von selbst (Ereignisse `stream.online`, `stream.offline`,
`channel.update` — kein neues Leserecht nötig, in Twitchs Doku
nachgelesen). Regelmäßig gefragt wird nur noch im Stream, alle
30 Sekunden, für die Zuschauerzahl. Offline fragt Streamwerk alle
5 Minuten als Sicherheitsnetz. Reißt die Meldungs-Leitung ab, gilt
wieder der 30-Sekunden-Takt, und nach jedem Wiederverbinden folgt eine
Abfrage, die Verpasstes nachholt.
Warum: Isors Vorschlag — ereignisgesteuert statt Abfragen im Takt (Push
statt Pull). Der Gewinn liegt in der Zuständigkeit, nicht in der Last:
Twitch sagt Bescheid, gefragt wird nur, wo es kein Ereignis gibt.
Grenze: Für die Zuschauerzahl und für „jemand entfolgt" bietet Twitch
kein Ereignis.
Verworfen: alles im 30-Sekunden-Takt lassen · offline gar nicht fragen
(ein verlorenes Ereignis bliebe bis zum Neustart unbemerkt).

## 2026-12-23 — Probe bleibt bei echten Zahlen eines fremden Kanals

Was: Der Probemodus misst weiter den gerade größten Live-Kanal, nur
lesend und in den Wegwerf-Ordner.
Warum: Isors Entscheidung, nachdem geklärt war, dass dabei nichts auf
dem fremden Kanal geschieht und nichts liegen bleibt. Die Probe prüft so
auch, ob Twitchs echte Antwort richtig gelesen wird.
Verworfen: ein Probemodus mit erfundenem Stream (nähme die Regel
„Fremde Kanäle nur flüchtig" aus dem Spiel, prüft aber Twitchs Antwort
nicht mehr).

## 2026-12-23 — Eigenes Alert-Blatt mit Ton, OBS-Umbau

Was: Streamwerk bekommt eine eigene Seite nur für Alerts, die auch den
Ton spielt; HUD und Szenen-Seiten zeigen dann keine Alerts mehr. In OBS
tritt die Quelle „Streamwerk Alerts" an die Stelle von „Twitch Alerts"
— dieselbe Ebene, Ton über OBS, die alte Quelle wird nur ausgeblendet.
Eingestellt wird der Ton im Reiter „Alerts", laut gestellt im Mixer von
OBS. Dazu sendet OBS künftig 1920×1080 mit 5800 kbps Video.
Warum: Isors Vorschlag war Ton und Einstellungen in Streamwerk. Das
eigene Blatt löst drei Dinge zugleich: Die Alerts liegen wieder ganz
oben statt unter dem Chat, der Ton kann nie doppelt laufen, und der
Tausch in OBS ist eins zu eins umkehrbar. Faustregel der Aufteilung:
OBS entscheidet, wo etwas liegt und wie laut es ist; Streamwerk, was
erscheint und wann.
Zahlen: 5800 Video plus 160 Ton sind 5960 kbps, unter Twitchs Grenze
von 6000; Twitch hatte „Bitrate zu hoch" gemeldet. 1080 statt 720
Zeilen auf Isors Wahl — in seinen Dev-Streams zählt lesbarer Text.
Abgrenzung: Die Töne des gekauften Pakets kommen in einen Ordner, den
Git ignoriert. Sie sind für den Stream gekauft, nicht zur Weitergabe.
Verworfen: Alerts im HUD-Blatt lassen und es in OBS nach oben schieben
(Ton liefe in jeder Seite mit Alerts) · 1664×936 als Mittelweg · bei
720 Zeilen bleiben.

## 2026-12-23 — Arbeitsweise: Code im Hauptfenster, Agenten fürs Breite

Was: Claude schreibt den Code im Hauptfenster, Block für Block mit
Isors Go. Agenten lesen OBS-Dateien, bauen, erkunden und prüfen Regeln.
Für Streamwerk gibt es keine Artifact-Seiten, Bilder nur im Chat.
Warum: Der Code hat 3.604 Zeilen; was ein Agent schriebe, müsste das
Hauptfenster zum Prüfen ohnehin lesen. Den dauerhaften Überblick soll
der Reiter „Aufbau" im Programm liefern (Isor).
Verworfen: Agenten schreiben auch (ändert die Agenten-Regel in
`Kern/WORKFLOW.md`) · alles im Hauptfenster.

## 2026-12-23 — Alert-Blatt: eine Seite, zwei Adressen

Was: `alerts.html` zeigt die Alerts über dem Spiel-HUD,
`alerts.html?layout=scene` an den Positionen der Vollbild-Szenen. In
OBS sind das zwei Quellen: „Streamwerk Alerts" (Zocken, Dev) und
„Streamwerk Alerts Szene" (Start, Pause, Ende).
Warum: Die Szenen-Positionen standen in `scene.html` und hätten nach
dem Umzug nicht mehr gewirkt. Eine OBS-Quelle hat nur eine Adresse.
Verworfen: eine Position für alle Szenen (Alert läge über dem
Szenen-Titel).

## 2026-12-23 — OBS-Umbau vorgezogen, per Skript über das Terminal

Was: Schritt 4 lief vor den Tönen, auf Isors Wunsch. Ein Skript schrieb
die Sammlung „Streamwerk" und das Profil bei geschlossenem OBS, erst im
Trockenlauf, dann mit Schreiben; kontrolliert wurde in OBS selbst per
Computer-Steuerung. Isors drei Entscheidungen dazu: Start, Pause und
Ende zeigen die Streamwerk-Seiten statt der Banner-Videos · die sechs
ausgeblendeten Altlasten (StreamElements-Alerts, Streambar, Streambar
Rahmen, Goal, Sub-Goal, Brave Hintergrund) sind aus der Sammlung
entfernt · „Twitch Alerts" und die Banner bleiben ausgeblendet liegen.
Warum: Was diese App direkt nach AppData schreibt, kann in einer
privaten Kopie landen, die OBS nie sieht; das Terminal schreibt echt.
Die Computer-Steuerung allein hätte 60 bis 100 Bildschirmfotos im
Hauptfenster gekostet.
Abweichung: Gesichert wurden nur die vier geänderten Dateien, nicht das
ganze Profil. Die Datei mit dem Stream-Schlüssel blieb unberührt und
unkopiert. Skript und Sicherung liegen im Lösch-Archiv des Datenbaums,
Ordner `OBS_Umbau_2026-12-23`.
Verworfen: alles per Computer-Steuerung · Isor klickt nach Ansage.

## 2026-12-23 — Die Zentrale schickt „no-cache" mit jeder Seite

Was: Jede Datei aus `overlay` geht mit `Cache-Control: no-cache`
hinaus (`HubHost.cs`).
Warum: Ohne den Hinweis behielt OBS Gestaltungs- und Skriptdateien
rund zwei Stunden im Zwischenspeicher. `live.js` lädt nur die Seite
selbst neu. Zweimal zeigte OBS deshalb einen alten Stand, obwohl Datei
und Zentrale den neuen hatten.
Verworfen: Versionsnummer an jeder Datei-Adresse (bleibt als Rest im
Code) · warten, bis der Speicher verfällt.

## 2026-12-23 — Drei Alert-Stufen: klein, mittel, groß

Was: Neu ist „mittel", 720×130, oben mittig, eigene Dauer (6 s).
Isors Aufteilung: Follow klein unten · Abo und Abo verlängert mittel ·
verschenkte Abos, Raid, neues Ziel und Ziel geschafft groß. Bits unter
100 bleiben klein.
Warum: Der große Alert belegt 16 % des Spielbilds und fast alles
landete in ihm; mittel belegt 6 %. Eine eigene Stufe lässt die Wahl je
Meldungsart bei Isor im Reiter statt im Code.
Von Claude gesetzt, nicht von Isor: Bits ab 100 auf mittel, „groß"
unverändert bei 1000×250.
Überholt in Teilen noch am selben Abend: Isor will den Platz von der
Größe trennen und Bits in drei Stufen (ROADMAP dieser Schicht →
„Alert-Regel je Meldungsart").
Verworfen: „groß" selbst schrumpfen und nur „Ziel geschafft" als
Sonderfall groß lassen · alles Normale als kleine Meldung nach oben.

## 2026-12-23 — Alert-Regel je Meldungsart, Bits in Stufen, Ton

Was: Je Meldungsart gilt eine Regel mit fünf Feldern: Größe, Platz
(oben oder unten, für jede Größe), Ton, Lautstärke, Animation. Bits
tragen statt einer Regel eine Stufenliste, jede Stufe ist eine ganze
Regel: ab 1 klein unten ohne Ton, ab 100 klein oben, ab 1000 mittel, ab
2000 groß (die drei oberen Schwellen von Isor). „Groß" schrumpft von
1000×250 auf 860×170. Der Ton spielt nur im Alert-Blatt und blendet mit
der Meldung aus. Die Lautstärke je Regel gleicht die Dateien an, die
Gesamtlautstärke bleibt im Mixer von OBS. Der Stil des großen Alerts
hat noch zwei Formen, Rahmen und Figur; ob ein Video läuft, sagt die
Regel.
Warum: Größe, Platz und Ton hingen an vier verstreuten Einstellungen,
und Größe und Platz waren aneinandergekettet. Mit einer Zeile je
Meldungsart hat jede Frage „warum kam das so?" genau eine Antwort.
Zahlen: „groß" belegt 9,4 % des Spielbilds statt 16,1 % und ist das
1,6-Fache von „mittel" statt das 2,7-Fache. Fünf der sechs Töne sind
mit 9 bis 10 s länger als ihre Meldung (5 bis 8 s), aus Dateigröße und
Bitrate gerechnet.
Von Claude gesetzt, auf Isors „mach so, wie du denkst": alles außer den
drei Bits-Schwellen und der Feldliste der Regel.
Abgrenzung: Die Dauer bleibt je Größe, nicht je Regel. Die Stufenliste
gibt es nur für Bits; verschenkte Abos und Raids könnten dieselbe Liste
später nutzen. Im Code steht kein Ton als Vorgabe, die Zuordnung liegt
in Isors Einstellungen.
Verworfen: 800×150 für „groß" (Animation nur noch so groß wie das Bild
in „mittel") · nächste Meldung wartet auf das Ton-Ende (fünf Follows
brauchten 50 s statt 28 s) · Töne überlappen lassen · Gesamtlautstärke
in Streamwerk (zweiter Regler für dieselbe Sache wie der OBS-Mixer).

## 2026-12-23 — Nach der dritten Regelprüfung: nach einem Fehler gilt der laufende Takt

Was: Scheitert eine Fragerunde, wartet die Zentrale den Takt, der
gerade gilt (30 s im Stream, 300 s offline), statt fest 30 s
(`HubHost.cs`, Schleife in `ServeAsync`). Der Hinweis im Fenster nennt
keine Sekundenzahl mehr.
Warum: Offline fragte sie nach einem Fehler zehnmal so oft wie im
Normalbetrieb. Die Regel „Maß halten" verbietet genau das.
Abgrenzung: Fällt das ganze Netz aus, reißt auch die Ereignisleitung
ab, und dann gilt weiter der 30-s-Takt aus „Twitch meldet, Streamwerk
fragt nur noch das Nötige". Die Behebung greift, wenn nur Twitchs
Antworten scheitern und die Leitung steht. Die fünf Randfälle des
Prüflaufs sind nicht entschieden.
Verworfen: nach jedem Fehler länger warten als im Normalbetrieb (mehr
Regelwerk, als die Regel verlangt).

## 2026-12-23 — Platz „unten" sitzt bei den Quests, Chat rückt in die Mitte

Was: In Start, Pause und Ende sitzt eine kleine Meldung mit Platz
„unten" unter dem Ticker bei 130/954, bündig mit Quests und Ticker
(alle 700 breit). Mittel und Groß stehen in diesen Szenen immer oben,
auch wenn ihre Regel „unten" sagt. Im Spiel-HUD tauschen Chat und
Quests die Seiten: Quests und Ticker links bei 24, Chat-Rahmen bei 748
neben der Kamera. Der Platz „unten" zieht dort mit den Quests nach
links.
Warum: Mittig bei 610/620 deckte die Meldung die Ecke des Bildes und
die Ecke des Chat-Rahmens (Isors Fund beim Test). Unter dem Ticker sind
138 Bildzeilen frei, die kleine Meldung braucht 84; mittel (130) und
groß (170) passen dort nicht. Nach dem Tausch gilt in jeder Szene
dasselbe: Die Meldung „unten" sitzt bei den Quests.
Von Isor: Follower und kleine Bits unter die Quests, Mittel und Groß
nach oben, Chat in die Mitte, Meldung bei den Quests. Von Claude
gesetzt: die Zahlen, und dass der Platz an Größe und Regel hängt statt
an der Meldungsart. Heute stehen nur Follow und Bits unter 100 auf
„klein unten".
Folge: Die Chat-Quelle in OBS zieht in Zocken und Dev von 50/882 nach
774/882.
Verworfen: der mittige Platz für Mittel und Groß mit „unten" (genau
der Platz, der störte) · ein fester Platz nur für die Meldungsart
Follow (zweite Stelle neben der Regel-Tabelle, die über den Platz
entscheidet).

## 2026-12-23 — „LIVE"-Schild folgt dem Stream-Zustand

Was: Das Schild am Kamera-Rahmen ist nur sichtbar, während der Stream
läuft. Es erscheint schon auf Twitchs Meldung „Stream läuft", nicht
erst, wenn der Stream in Twitchs Liste steht. Offline ist es weg.
Warum: Es war ein fester Schriftzug in `hud.html` und stand auch
offline im Bild (Isors Fund beim Test). Die Zentrale kennt den Zustand
und schickt ihn jeder Seite schon mit. Twitchs Liste hinkt der eigenen
Meldung um Minuten nach.
Von Claude gesetzt, auf Isors „mach so, wie du denkst".
Verworfen: ein Schild „OFFLINE" (stünde bei Aufnahmen ohne Stream im
Bild).

## 2026-12-23 — Spalte „Animation" statt „Video", Haken nur wo er wirkt

Was: Die Spalte „Video" der Regel-Tabelle heißt „Animation". Der Haken
steht nur in Zeilen, zu deren Meldungsart ein Video im Ordner liegt,
sonst steht dort ein Strich. Ausgegraut bleibt er, solange die Größe
der Zeile nicht „groß" ist.
Warum: Isor konnte den Haken nicht deuten. Er wirkt nur beim großen
Alert und nur, wenn es ein Video gibt; am 2026-12-23 sind das „Neue
Quest" und „Quest geschafft". In allen anderen Zeilen tat er nichts.
Verworfen: den Haken überall lassen und nur den Hinweistext unter der
Tabelle schärfen.

## 2026-12-23 — Randfälle der dritten Regelprüfung: zwei Sorten Runden, alte Protokolle weg

Was: Im Stream fragt die Takt-Runde (alle 30 s) nur noch den Stream
und schreibt die Messzeile. Die Runde nach einer Meldung fragt Follower
und Ziele und schreibt keine Messzeile. Follower und Ziele kommen
zusätzlich alle 5 Minuten als Sicherheitsnetz. Beim Start löscht die
Zentrale jedes Protokoll, das älter als 2 Tage ist, gleich von welchem
Port. Unverändert bleiben: der 30-s-Takt ohne Ereignisleitung, die
neue Zugangsprüfung 5 Minuten nach einer gescheiterten, und die Reste
eines hart beendeten Probelaufs bis zum nächsten Start. Diese drei
stehen als bekannter Stand in `LEITPLANKEN.md`.
Warum: „Maß halten" verlangt, nur zu fragen, was Twitch nicht selbst
meldet, und Follower und Ziele meldet Twitch. Die Messzeile der
Sonderrunde trug die neue Follower-Zahl rund 2 s nach dem Follow auf
die Sekunde und hob damit das Runden der Ereignisse auf die Minute
auf. Zahlen: 144 statt 360 Anfragen je Stunde im Stream, Runden nach
Meldungen nicht mitgezählt. Ein Follow ist danach nur noch auf 30 s
ablesbar, wie es die Leitplanken schon beschreiben.
Von Claude vorgeschlagen, von Isor bestätigt.
Verworfen: Messzeiten auf die Minute runden (zwei Messpunkte je Minute
trügen dieselbe Zeit) · die Regel „Maß halten" dem Code anpassen statt
den Code der Regel.

## 2026-12-23 — Nach der vierten Regelprüfung: zwei getrennte Schleifen, Hauptprotokoll bleibt

Was: Die Zentrale fragt in zwei unabhängigen Schleifen. Die
Stream-Schleife fragt im Takt nur den Stream und schreibt die
Messzeile. Meldungen über den Stream selbst („Stream läuft", „Stream
beendet", Titelwechsel) wecken sie sofort. Die Kanal-Schleife fragt
Follower und Ziele: 2 s nach einer Meldung, sonst alle 5 Minuten, ohne
Ereignisleitung alle 30 s. Steht die Ereignisleitung (wieder), fragen
beide. Solange die Follower-Zahl noch nie angekommen ist, trägt eine
Messzeile keine. Beim Start gelöscht werden nur Protokolle von
Nebenports, die älter als 2 Tage sind, das Hauptprotokoll und sein
Vorgänger nie.
Warum: Die erste Fassung vom selben Abend stellte beide Fragen in einer
Schleife. Der Prüf-Agent fand darin zwei Fehler und einen Randfall:
Bei dichten Meldungen fiel die Messung aus · scheiterte nur die
Stream-Anfrage, galten Follower und Ziele trotzdem als frisch gefragt ·
eine Messung direkt hinter einem Follow verriet ihn auf rund 3 s. Alle
drei hatten dieselbe Ursache. Und das Löschen „gleich von welchem Port"
hätte bei einem Probelauf das echte Protokoll entfernt, das nach einem
Absturz gebraucht wird.
Löst ab: aus „Randfälle der dritten Regelprüfung: zwei Sorten Runden,
alte Protokolle weg" die Sätze zur Takt-Runde, zur Runde nach einer
Meldung und zum Löschen. Die Zahlen dort (144 statt 360 Anfragen je
Stunde, Follow auf 30 s ablesbar) gelten weiter.
Von Isor: dieser Weg, gewählt aus dreien. Von Claude: der Zuschnitt.
Verworfen: die eine Schleife flicken (die zwei Fragen blieben
verknotet) · den Block zurücknehmen und später neu bauen.

## 2026-12-23 — Nach dem Gegenlesen des Umbaus: eigener Takt nach einem Fehler, Senden in Reihenfolge

Was: Scheitert eine Runde der Kanal-Schleife, wartet sie ihren eigenen
Takt (5 Minuten, ohne Ereignisleitung 30 s), nicht den der
Stream-Schleife. Zustand bauen und senden ist ein Schritt hinter einer
Schranke (`PublishAsync` in `HubHost.cs`). Beim Start gelöscht werden
nur Protokolle mit einer Portnummer im Namen.
Warum: Der zweite Prüf-Agent des Abends fand einen Fund bei „Maß
halten": Nach einem Fehler fragte die Kanal-Schleife im Stream alle
30 s statt alle 5 Minuten. Dazu zwei Randfälle aus dem Umbau: Zwei
Sender konnten sich beim Senden überholen, und das Lösch-Muster hätte
auch eine von Hand angelegte Datei getroffen.
Preis: Nach einem einzelnen Aussetzer können Follower und Ziele im Bild
bis zu 5 Minuten alt sein; Isor hat das mit dem Fund bestätigt.
Abgrenzung: Die übrigen Randfälle dieses Laufs sind nicht entschieden,
sie stehen in der ROADMAP dieser Schicht.
Verworfen: ein dritter Prüf-Agent über diese drei Stellen.

## 2026-12-23 — Zielbild erweitert: Streamwerk ist der Controller

Was: Streamwerk wird die Hauptschnittstelle für den Stream. Es holt
Daten von Twitch, steuert OBS und steuert das eigene System. Später
docken daran an: ein Stream Deck, Ziele anlegen, Käufe der Zuschauer
mit Münzen, Chat-Befehle. Grundsatz dazu: Streamwerk steuert, was OBS
und Twitch schon können, und baut es nicht nach.
Warum: Eine Stelle, an der sich alles einstellen lässt, gibt die
Freiheit, den Stream selbst zu gestalten. OBS zu ersetzen wäre
Doppelarbeit. Gemessen am selben Abend: Zentrale 40 MB, Fenster 232 MB,
OBS 530 MB, dessen Browser-Quellen 1.021 MB. Steuern kostet fast keinen
Speicher, jede zusätzliche Browser-Seite schon.
Ergänzt: „2026-12-22 — Zielbild: ein Programm mit eigenem Fenster",
das Fenster bleibt.
Von Isor: Zielbild und Grundsatz. Von Claude: die Messung.
Verworfen: OBS durch Streamwerk ersetzen.

## 2026-12-23 — OBS-Fernsteuerung, Stufe 1: Verbindung und Neuladen

Was: Eine neue Klasse `ObsRemote` hält eine Verbindung zu OBS auf
demselben Rechner (obs-websocket, in OBS eingebaut) und versucht es
weiter, solange OBS nicht läuft. Jede Seite meldet beim Verbinden,
welche sie ist. Fehlt die Seite einer Browser-Quelle, deren Adresse auf
die Zentrale zeigt, lässt Streamwerk genau diese Quelle neu laden. Das
Fenster zeigt, ob OBS verbunden ist, und die aktive Szene. Das Passwort
liest Streamwerk aus OBS' eigener Einstellungsdatei, nur in den
Arbeitsspeicher. Eingeschaltet wird die Fernsteuerung in OBS einmalig
per Skript bei geschlossenem OBS.
Warum: Startete OBS vor Streamwerk, blieben die Browser-Quellen leer,
denn eine nie geladene Seite kann nicht warten. Die Fernsteuerung löst
das und ist zugleich der Anschluss, den das Zielbild ohnehin braucht
(Szenen schalten, Stream Deck).
Preis: eine neue Verbindung im Programm, und Streamwerk liest eine
Datei von OBS.
Von Isor: die Fernsteuerung, gewählt aus vier Wegen, und das Go zum
Zuschnitt. Von Claude: der Zuschnitt.
Verworfen: lokale Warte-Seite je Quelle (die Zentrale weist fremde
Seiten ab, `IsOwnRequest` in `HubHost.cs`, es hätte eine Tür in dieser
Sperre gebraucht) · Streamwerk startet OBS mit (hilft nur, wenn OBS nie
direkt gestartet wird) · OBS-Schalter „neu laden, wenn Szene aktiv
wird" (bricht laufende Meldungen ab) · Passwort als Kopie in einer
eigenen Datei · Passwortschutz in OBS aus · immer alle Quellen neu
laden · Quellennamen fest im Code.

## 2026-12-23 — Nach der Regelprüfung der Fernsteuerung: nur Seiten in OBS zählen

Was: Eine Seite meldet sich der Zentrale nur noch, wenn sie in OBS
läuft (OBS gibt seinen Browser-Quellen das Objekt `window.obsstudio`).
Nur solche Seiten zählen als Overlay und als „verbunden". Der
Neulade-Zähler je Quelle lebt so lange wie die Zentrale. Lehnt OBS eine
einzelne Anfrage ab, läuft die Runde für die übrigen Quellen weiter.
Neuer Zustand „gestört": der Port antwortet, die Verbindung kommt aber
nicht zustande.
Warum: Der Prüf-Agent fand, dass eine Vorschau oder ein Browser-Tab mit
derselben Seite eine leere OBS-Quelle verdeckte. Die Zentrale fragte
nur „ist irgendwer verbunden", nicht „ist es OBS".
Folge: Die Kennung „Fenster" (`data-role="app"`) entfällt, und die
Vorschau zählt nicht mehr als drei Overlays.
Von Isor: die Wahl der vier Punkte. Von Claude: der Weg über
`window.obsstudio`.
Verworfen: eingebettete Seiten am Rahmen erkennen (ein Browser-Tab
hätte weiter verdeckt).

## 2026-12-23 — OBS-Fernsteuerung, Stufe 2: Szenen schalten über einen Befehls-Eingang

Was: Das Fenster bekommt je Szene einen Knopf und zeigt, welche Szene
läuft. Die Namen kommen aus OBS (heute Start, Ende, Pause, Zocken,
Dev). Der Befehl geht über einen gemeinsamen Befehls-Eingang in die
Zentrale, „Szene wechseln" ist der erste Befehl darauf. OBS steuern
darf nur die Zentrale auf dem Hauptport, eine Probe auf dem Nebenport
liest nur.
Warum: Stream Deck und Chat-Befehle sollen später denselben Eingang
benutzen, sonst entsteht jede Funktion mehrfach und wird wieder
umgebaut (Gutachten vom 2026-12-23, Naht „Befehls-Eingang"). Eine
Probe, die schalten könnte, würde mitten im Stream die Szene wechseln.
Stand: entworfen, nicht gebaut.
Von Isor: Knöpfe mit den Szenennamen aus OBS, das Ja zu Eingang und
Probe-Sperre. Von Claude: Befehls-Eingang und Probe-Sperre als
Vorschlag.
Verworfen: eine eigene Route nur für Szenen · feste Szenennamen im Code.

## 2026-12-23 — Übersicht wird das Kontrollpult für den Stream, Countdown zieht in „Einstellungen"

Was: Die Übersicht zeigt klein, ob Isor on oder offline ist, den Kanal
mit Followern und Abos, die Szenen-Knöpfe mit der laufenden Szene, und
nimmt später weitere Schalter auf: ein neues Ziel anlegen, den Look
wechseln (Weihnachten, normal). **Die Zuschauerzahl steht nicht in der
Live-Anzeige**; in der Statistik bleibt sie. Der Countdown zieht in
einen eigenen Reiter „Einstellungen": an oder aus, Zeit frei wählbar
in Stunden, Minuten und Sekunden, für die Szenen, die ihn zeigen
können (nach Isors Stand nur die Startszene).
Warum: Isor will die Zuschauerzahl während des Streams für sich
ausgeblendet haben. Die Übersicht soll die eine Stelle sein, von der
aus er den Stream steuert.
Stand: Isors Vorgabe, nicht entworfen und nicht gebaut. Zu klären beim
Entwurf: ob die Abo-Zahl ein neues Leserecht braucht
(`LEITPLANKEN.md` → „Nur nötige Rechte").
Von Isor: alles in „Was". Von Claude: der Hinweis auf das Leserecht.

## 2026-12-23 — Weihnachtsversion: Schmuck-Ebene über dem Layout, Bewegung aus der Seite

Was: Der Weihnachtslook ist eine durchsichtige Schmuck-Ebene, die über
den bestehenden Seiten liegt. Sie entsteht per Skript: ChatGPT
bearbeitet einen Screenshot unseres Layouts, und alles, was sich
gegenüber dem eigenen Screenshot geändert hat, wird zur Ebene. Text,
Zahlen, Balken und Rahmen bleiben Besitz der Seite. Es gibt eine Ebene
für Start, Pause und Ende und eine fürs HUD. Bewegung kommt aus der
Seite, nicht aus dem Bild: Lichter blinken, Schnee fällt, Kugeln
pendeln, Schneemann und Figur wippen, die Laterne flackert; bewegliche
Stücke werden dafür einzeln ausgeschnitten. Im großen Bildrahmen steht
je Szene ein eigenes Weihnachtsbild statt des Emotes. Der Look ist
schaltbar, die Normalversion bleibt unberührt.
Warum: Gemessen am 2026-12-23 an drei Bildern: ChatGPT hält die Rahmen
auf 0 bis 1 Pixel (bezogen auf 1920×1080) und liefert 16:9. Die Probe
mit den Originalen trägt: Schmuck vollständig, lebende Inhalte frei,
Spielfläche und Kamera-Feld im HUD unberührt. Eine eigene Ebene lässt
sich aus- und einschalten, ohne die Seiten anzufassen.
Stand: entworfen und geprobt, nicht gebaut. Der erste HUD-Entwurf war
Isor zu schlicht (Claudes Auftrag hielt ChatGPT zu eng); die zweite
Fassung ragt links und rechts 17 % der Bildhöhe ins Spielbild, in der
Mitte 2,6 %. Vorlagen, Aufträge 21 bis 23 und Ergebnisse liegen im
Datenbaum unter `06_Stream\Grafik\` (`Kern/PFADE.md` → `DATENBAUM`).
Offen für den Bau: Rahmenlinien aus der Ebene nehmen · der Schneemann
der Startszene sitzt auf dem Ladebalken und darf nur mit ihm
erscheinen · wo der Schalter sitzt · die Last in OBS messen.
Von Isor: der Weg (ChatGPT bearbeitet das Layout, das Ergebnis liegt
über dem jetzigen), der Wunsch nach Bewegung, eigene Bilder statt
Emote, mehr Schmuck im HUD, das Go. Von Claude: Abheben per Skript,
die Bewegungsarten, die Messung.
Verworfen: das bearbeitete Bild deckend über die Seite legen (verdeckt
die lebenden Zahlen) · ein Blatt mit Einzelteilen von ChatGPT, per CSS
gesetzt · nur der Hintergrund gemalt (wirkt nicht im HUD) · Emote mit
aufgemalter Mütze (passt nur auf ein Bild) · animierte Figur als Video.

## 2026-12-24 — Look als Ordner und als Einstellung der Zentrale

**Was:** Die Optik heißt im Code „Look". Ein Look ist ein Ordner
`overlay\assets\looks\<Name>\` mit den Bildern, einer von Hand
geschriebenen `look.css` (wie er sich bewegt) und je Seite einer
erzeugten Stil-Datei (`scene.css`, `hud.css`: wo Stücke und Lampen
sitzen). Welcher Look gilt, steht als Wert `Look` in den Einstellungen
der Zentrale („normal" oder „christmas") und reist mit der
Zustands-Nachricht zu allen Seiten. Das gemeinsame Skript `look.js`
kleidet die Seite ein. Geschaltet wird in der Übersicht des Fensters,
Karte „Overlay".
**Warum:** Die Leitung für Einstellungen gab es schon (so kommt auch
der Stil der großen Alerts an), ein eigener Weg wäre doppelt. Der
Ordner macht einen zweiten Look zu einer Frage von Dateien, nicht von
Code. Im normalen Look lädt keine Seite eine einzige Datei des Looks.
**Einzelheiten:** Die Seite merkt sich den letzten Look selbst, damit
ein Szenenwechsel in OBS nicht kurz das normale Layout zeigt (gemerkt
wird nur der Name des Looks). `?look=christmas` in der Adresse zeigt
einen Look als Vorschau, ohne ihn zu schalten. Die Ebene liegt unter
LIVE-Schild, Plakette und Münze. Der Schneemann ist ein eigenes Stück
und fehlt in Szenen ohne Ladebalken. Bewegt wird nur über `transform`
und `opacity`.
**Aus dem Bau gelernt:** ChatGPT zeichnet die Oberkanten der Felder
rund 3 Pixel tiefer als die Seite. Farbtests gegen die fremde Linie
treffen auch Lämpchen und Schleifen; es gilt eine feste Regel (im
Streifen an der Oberkante jedes Felds darf nur Schnee in der Ebene
stehen). Helligkeits-Animationen zählt das Foto-Werkzeug (Edge ohne
Fenster) nicht mit, geprüft wird das im echten Browser.
Von Isor: der Schalter in der Zentrale („Weihnachts-Overlay
einklicken oder normales"), die drei Rückmeldungen zur Ebene. Von
Claude: Ordner je Look, Vorschau über die Adresse, gemerkter Look.
Verworfen: reines CSS über ein Attribut an der Seite (lädt alle Bilder
immer mit) · Zweige als pendelnde Stücke (Schnittkante am Bildrand) ·
Rahmenreste über die Farbe erkennen.

## 2026-12-24 — Befehls-Eingang `HubCommands`: eine Tür für alles, was etwas auslöst

**Was:** Eine neue Klasse `HubCommands` nimmt jeden Befehl an die
Zentrale entgegen, über eine einzige Adresse (`POST /api/command`). Ein
Befehl ist ein Name plus benannte Werte, beides im Inhalt der Anfrage,
nie in der Adresse. Die Klasse kennt eine feste Liste und lehnt alles
andere mit Grund ab. Die ersten vier Befehle: `scene.switch`,
`countdown.set`, `alert.test`, `hub.stop`. Countdown, Test-Alert und
Beenden ziehen damit im selben Baustein um, ihre alten Adressen
entfallen. Die Einstellungen behalten ihre eigene Adresse.
**Szenen:** `ObsRemote` hält die Szenenliste aus OBS (beim Verbinden
geholt, danach über OBS' Meldungen zu neuen, gelöschten und umbenannten
Szenen) und kann eine Szene schalten. Das Fenster bekommt in der
Übersicht eine Karte „Szenen" mit einem Knopf je Szene, alle fünf in
der Reihenfolge aus OBS. Der Knopf schaltet direkt das Programm; den
Studio-Modus benutzt Isor nicht. Als aktiv gilt ein Knopf erst, wenn
OBS den Wechsel meldet. Ohne Verbindung zu OBS sind die Knöpfe grau,
mit Grund daneben.
**Probe-Sperre:** OBS steuert nur die Zentrale auf dem Hauptport (5510)
außerhalb des Beobachtungsmodus. Eine Probe liest die Liste, das
Schalten wird ihr verweigert.
**Warum:** Heute gibt es vier Formen nebeneinander (Einstellungen als
Paket, Countdown mit Minuten in der Adresse, Test-Alert als Abruf mit
Namen in der Adresse, Beenden ohne Inhalt). Jede neue Funktion wüchse
als fünfte daneben. Stream Deck und Chat-Befehle sollen später dieselbe
Tür benutzen. Einstellungen sind Speichern und kein Befehl. Die
Szenenliste löst nebenbei den Randfall „der Szenenname kann veralten"
aus Stufe 1.
Ergänzt: „2026-12-23 — OBS-Fernsteuerung, Stufe 2: Szenen schalten über
einen Befehls-Eingang".
Von Isor: alles zieht mit um, kein Studio-Modus, alle fünf Szenen. Von
Claude: Klasse, Datenmodell, Befehlsnamen, Rückmeldung erst nach OBS'
Bestätigung, Platz der Karte; Isor hat den Entwurf mit dem Bauauftrag
angenommen.
Verworfen: eine Route je Funktion · Werte in der Adresse (sie landen in
Protokollen) · ein allgemeines Nachrichten- oder Plugin-System · den
Knopf schon beim Klick als aktiv markieren.

## 2026-12-24 — Gutachten, zweites Viererpaket: Schlange, Senden, Seiten und Einstellungen werden gebaut

**Was:** Vier Punkte des Gutachtens vom 2026-12-23 werden gebaut, jeder
als eigene Zeile in der ROADMAP dieser Schicht.
b5: Die Alert-Schlange bekommt eine Obergrenze, dazu „überspringen" und
„leeren" als Knöpfe im Fenster über den Befehls-Eingang.
b3: Das Senden an eine Seite bekommt eine Zeitgrenze. Eine Seite, die
nicht annimmt, wird getrennt und verbindet sich von selbst neu.
b7: Beim Bau wandern die Seiten mit in den Ordner `app`, die exe von
dort zeigt nur diese Kopie. Die Probe auf dem Nebenport liest weiter
den Arbeitsordner.
b4: Der Countdown wird aus den Einstellungen gelöst, und die
Einstellungen werden über eine Entwurfsdatei geschrieben.
**Warum:** Es sind die vier Punkte, die in einem laufenden Stream am
ehesten schaden: eine Bot-Welle ohne Bremse, eine hängende Seite, die
alles anhält, eine halbfertige Seite auf Sendung, eine zerstörte
Einstellungsdatei. Zu b7 kam der Beleg in derselben Nacht: Isors
Fenster lud die neuen Seiten, während noch die alte exe lief.
**Preis:** Bei b7 braucht jede Seitenänderung einen neuen Bau, bevor
sie im Stream ankommt.
**Stand:** entschieden, nicht entworfen und nicht gebaut. b5 und b7
brauchen vor dem Bau eine Design-Runde (Größe der Grenze und was mit
dem Rest geschieht; woran die Zentrale erkennt, welchen Ordner sie
liest).
Von Isor: die vier Entscheidungen. Von Claude: Auswahl des Pakets und
die Vorschläge, am Code gegengelesen.
Verworfen: bei b7 „die Startdatei baut neu, wenn die Quellen jünger
sind" (löst nicht das Senden halbfertiger Seiten) und „lassen wie es
ist" · bei b4 „nur die Entwurfsdatei".

## 2026-12-24 — Die exe entscheidet, welche Seiten sie zeigt

**Was:** `dotnet publish` legt eine Kopie des Ordners `overlay` neben
die exe (`app\overlay`). Findet die Zentrale beim Start einen Ordner
`overlay` neben ihrer eigenen exe, zeigt sie nur den. Sonst zeigt sie
den Arbeitsordner im Repo. Das gebaute Programm in `app` hat die Kopie
immer, ein Bau aus den Quellen (die Probe) nie. Das Protokoll nennt
beim Start, woher die Seiten kommen.
**Warum:** So hängt die Frage an einer einzigen Tatsache, die sich
nicht verstellen lässt: Welches Programm läuft. Was auf Sendung ist,
ändert sich erst mit dem nächsten Bau nach `app`.
**Folge:** Eine Probe, die aus `app` gestartet wird, zeigt ebenfalls
die Kopie. Töne werden aus demselben Ordner gelistet wie die Seiten.
Die Kopie wird bei jedem Bau erst gelöscht und dann neu geschrieben,
damit eine im Repo gelöschte Seite nicht weiterlebt.
Setzt um: „2026-12-24 — Gutachten, zweites Viererpaket", Punkt b7.
Von Isor: Seiten mit in `app`, und die Ansage, die offenen Punkte zu
bauen. Von Claude: der Weg über den Ordner neben der exe; die
angekündigte Design-Runde fiel auf Isors Ansage weg.
Verworfen: nach dem Port entscheiden (eine Probe aus `app` läse dann
den Arbeitsordner, das gebaute Programm auf einem anderen Port auch) ·
ein Schalter in der Konfiguration (lässt sich vergessen).

## 2026-12-24 — Zuschnitt von Sende-Grenze, Countdown und Alert-Schlange

**Was:** Drei Punkte aus „Gutachten, zweites Viererpaket" im Einzelnen.
b3: Nimmt eine Seite eine Nachricht nicht binnen 3 Sekunden an, trennt
die Zentrale sie; die Seite verbindet sich von selbst neu. Es bleibt
bei einer Sende-Sperre für alle Seiten.
b4: Der Countdown steht nicht mehr in den Einstellungen, sondern oben
im Zustand, den die Zentrale an die Seiten schickt, und nur noch im
Arbeitsspeicher. Die Einstellungen werden erst als Entwurf geschrieben
und dann an ihren Platz verschoben, wie die Anmeldedatei.
b5: Es warten höchstens 20 Alerts. Was darüber hinaus kommt, wird nicht
gezeigt; die Statistik zählt es trotzdem. Zwei neue Befehle über den
Befehls-Eingang: `alert.skip` beendet den Alert, der gerade zu sehen
ist, `alert.clear` verwirft zusätzlich alles, was wartet. Die Zentrale
reicht beide als neue Nachrichtenart „control" an die Seiten weiter,
die Schlange selbst bleibt in der Alert-Seite. Im Fenster stehen die
zwei Knöpfe in der Übersicht, Karte „Alerts im Stream".
**Warum:** 3 Sekunden sind weit über dem, was eine gesunde Seite auf
demselben Rechner braucht, und kurz genug, dass eine hängende Seite
keinen Alert spürbar aufhält. 20 wartende Alerts sind bei 5 bis 8
Sekunden je Alert rund zwei bis drei Minuten. Die Schlange bleibt in
der Seite, weil nur sie weiß, was gerade zu sehen ist.
**Folge:** Ein Neustart der Zentrale beendet einen laufenden Countdown.
Die Zentrale weiß nicht, wie viele Alerts warten oder verworfen wurden,
das Fenster zeigt deshalb keine Zahl dazu.
Von Isor: bauen, und die Ansage, die offenen Punkte ohne Rückfrage zu
bauen. Von Claude: alle Zahlen und der Zuschnitt; die angekündigte
Design-Runde zu b5 fiel auf Isors Ansage weg.
Verworfen: eine Sende-Sperre je Seite (größerer Umbau, die Zeitgrenze
begrenzt den Schaden schon) · den Countdown in einer eigenen Datei
behalten · überzählige Alerts zu einer Sammelmeldung zusammenfassen ·
die Schlange in die Zentrale holen.

## 2026-12-24 — Rest des Gutachtens: drei kleine Punkte gebaut, neun als Aufgabe, zwei als bekannter Stand

**Was:** Isor hat den Rest der Gutachten-Liste Claude überlassen („nach
meiner Empfehlung", Auswahl im Klickfeld). Entschieden ist damit:
Gebaut werden a4 (das Fenster beantwortet „live?" wie das HUD aus „auf
Sendung"), a5 (das unbenutzte Pflichtfeld `channel` entfällt, ein
Fehler vor dem Lesen der Konfiguration nennt die Konfigurationsdatei
statt des Protokolls) und aus a8 das verschwundene Ziel (die Zeile
fällt auf den Strich zurück).
Als Aufgabe in die ROADMAP, nicht gebaut: a6 (Umzug der
Ereignisleitung ohne Lücke) · aus a8 der Serverfehler beim Start und
das abgelehnte Thema · b2 (Start ohne Netz, neu anmelden ohne
Neustart) · b6 mit Naht 4 und dem Teilen von `HubHost.cs` · b9 mit
Naht 2 (Tabelle der Ereignisarten) · der Rest von Naht 3 (gezieltes
Senden) · der Rest von Naht 5 (Farben als Variablen-Datei) · b8
(Tests) · b10 (.NET 10).
Bekannter Stand, wird nicht gebaut: a2 (die Pause nach einem Fehler,
von Isor am 2026-12-23 als Preis bestätigt) · die zwei Randbemerkungen
zu den Leitplanken (versteckte Warnung MSB3277, Pause der
Ereignisleitung springt bei jeder Begrüßung auf 5 Sekunden).
**Warum:** Gebaut ist, was klein ist und nur eine Stelle berührt. Die
neun Aufgaben greifen in die Anmeldung, die Ereignisleitung oder den
Aufbau von `HubHost.cs` ein; das sind eigene Bausteine mit Design-Runde
und nichts für die Nacht vor dem ersten Stream. a6 und b10 stützen
sich auf Aussagen über Twitch und .NET, die erst am Original
gegengelesen werden.
**Folge:** Jeder Punkt der Liste ist entschieden. Die Liste kann ins
Archiv, sobald Isor diese Entscheidungen gesehen hat.
Von Isor: der Auftrag. Von Claude: jede einzelne Zuordnung.
Verworfen: die neun Aufgaben in derselben Nacht mitzubauen.

## 2026-12-24 — Offene Randfälle: vier erledigt, die übrigen bleiben bekannter Stand

**Was:** Isor hat auch die offenen Randfälle Claude überlassen (Auswahl
im Klickfeld). Erledigt sind durch die Arbeit derselben Nacht: „der
Szenenname kann veralten" (Szenenliste folgt OBS' Meldungen) · „hängt
eine Seite beim Empfang, steht die Messung" (Zeitgrenze beim Senden) ·
„Fenster und HUD zeigen am Anfang und Ende Verschiedenes" (eine Quelle
für „live") · „ein Plattenfehler beim Messen setzt ‚Twitch ok' auf
falsch" (schon seit dem 2026-12-23 getrennt gemeldet, am Code
nachgesehen: `StreamRecorder.cs` fängt den Fehler selbst).
Alle übrigen bleiben als bekannter Stand in der ROADMAP stehen und
werden nicht gebaut: die zwei weiteren Punkte der OBS-Fernsteuerung
Stufe 1, die neun weiteren aus dem Gegenlesen des Umbaus, und das
„LIVE"-Schild, das beim Wegfall der Zentrale stehen bleibt.
**Warum:** Die übrigen Punkte sitzen in den zwei Frage-Schleifen und
im Schreiben der Stream-Datei. Dieser Code ist viermal geprüft und
läuft; keiner der Punkte verletzt eine Regel, und jeder wäre ein
Eingriff in den Takt in der Nacht vor dem ersten Stream. Beim
„LIVE"-Schild ist der heutige Stand der richtige: Fällt die Zentrale
mitten im Stream weg, ist Isor weiter live.
Von Isor: der Auftrag. Von Claude: die Zuordnung.
Verworfen: das „LIVE"-Schild ausblenden, sobald die Zentrale nicht
mehr antwortet.

## 2026-12-24 — Erste Fassung: Übersicht ohne Zuschauerzahl, Reiter „Einstellungen" mit freiem Countdown

**Was:** Eine erste Fassung von Isors Vorgabe vom 2026-12-23
(„Übersicht wird das Kontrollpult für den Stream, Countdown zieht in
‚Einstellungen'"). Die Übersicht zeigt oben nur noch on oder offline,
im Stream dazu „Live seit" und „Aufzeichnung", **keine Zuschauerzahl**.
Darunter die Karten Szenen, Alerts im Stream, Dein Kanal und Overlay.
Der Countdown steht in einem neuen vierten Reiter „Einstellungen":
Stunden, Minuten, Sekunden frei, „Starten" und „Aus". Das Fenster
merkt sich die zuletzt eingetragene Zeit. Der Befehl `countdown.set`
nimmt Sekunden statt Minuten, höchstens einen Tag.
**Warum:** Die Vorgabe war genau genug für eine Fassung, an der Isor
weiterformen kann. Der Countdown hatte seit derselben Nacht seinen
eigenen Befehl und lag nicht mehr in den Einstellungen der Zentrale.
**Nicht gebaut:** die Abo-Zahl im Kanal (braucht ein neues Leserecht
und davor das Original des Entwickler-Vertrags, `LEITPLANKEN.md` →
„Nur nötige Rechte") · „ein neues Ziel anlegen" · der Aufbau des
Fensters mit Trenner und Einträgen je Bereich, der nach Isors Ansage
ganz am Schluss entworfen wird.
**Stand:** gebaut und auf dem Nebenport geprobt, von Isor nicht
gesehen. Es ist ein Vorschlag, kein abgenommener Entwurf.
Von Isor: die Vorgabe und der Auftrag, sie ohne Rückfrage zu bauen
(Klickfeld; Claude hatte davon abgeraten). Von Claude: Aufteilung,
Feldgrenzen, der gemerkte Wert.
Verworfen: die Abo-Zahl über ein neues Leserecht noch in dieser Nacht.

## 2026-12-24 — Test: über Nacht automatisch von Version 1.0 auf Version 3.0

**Was:** Isor nennt den Stand von 01:30 „Version 1.0" und gibt Claude
für die Nacht den Auftrag, ohne Rückfragen und ohne Freigaben eine
„Version 3.0" zu bauen: so viel Inhalt und Schliff, als wären drei
Wochen am Stück daran gearbeitet worden. Was 3.0 enthält, entscheidet
Claude. Ein Team aus Prüf-Agenten bewertet die App neutral, wie ein
Fachteam ein fremdes Produkt: Gestaltung, Fehler, Aufbau, Tempo. Claude
setzt um, das Team prüft erneut, bis es nichts mehr findet.
**Warum:** Ein Test, wie weit ein solcher Kreislauf ohne Isor kommt.
Der Rückweg auf Version 1.0 ist Bedingung.
**Regeln, die Claude sich dafür setzt:**
- Der Ordner `app` bleibt der eingefrorene Stand von 01:14; der erste
  Stream läuft mit ihm.
- Version 1.0 liegt als startbares Programm samt Quelltext unter
  `releases\v1.0` im Streamwerk-Repo, Version 3.0 daneben.
- Kein Commit und kein Push durch Claude. Isor bekam vor dem Start
  einen Befehl zum Anklicken, der Version 1.0 committet.
- Nichts, was nach außen wirkt: kein neues Leserecht bei Twitch, keine
  neue Anmeldung, nichts schreibt in den Chat, kein Zugang aus dem
  Netz.
- Geprobt wird nur auf dem Nebenport, der OBS nicht steuern darf.
- `LEITPLANKEN.md` gilt unverändert und wird in jeder Runde geprüft.
- Die Prüf-Agenten lesen und bewerten nur; geschrieben wird in der
  Hauptsession. Jeder Fund wird am Original gegengelesen.
- Schluss ist, wenn eine Runde keinen Fund über „Kleinigkeit" bringt,
  spätestens nach sechs Runden. „Bis das Team nichts mehr findet" hat
  sonst kein Ende.
**Abweichung von der Fertig-Linie:** Der Punkt „durchgegangen" entfällt
für die Nacht, Isor schläft. Version 3.0 ist deshalb bis zu seinem
Durchgang ein Vorschlag und kein fertiger Baustein.
Von Isor: Auftrag, Versionsnamen, das Prüf-Team als Idee, der Rückweg
als Bedingung. Von Claude: die Regeln und die Abbruchbedingung.

## 2026-12-24 — Sieben neue Twitch-Rechte für Version 3.0, Chat-Tests erlaubt

**Was:** Isor will in Version 3.0 einen Chat-Bot mit Befehlen,
Abstimmungen, Wetten und ein Zufallsrad, und er will vor dem
Schlafengehen alle Freigaben erteilen, die dafür nötig sein könnten.
Die Anmeldung fragt seitdem elf Rechte an, vier alte und sieben neue:
`user:read:chat`, `user:write:chat`, `channel:manage:broadcast`,
`channel:manage:polls`, `channel:manage:predictions`,
`channel:read:redemptions`, `clips:edit`. Isor hat die neue Anmeldung
gegen 01:50 nach der Rechneruhr selbst im Browser bestätigt.
Erlaubt ist außerdem, nachts Testzeilen in den Chat seines Kanals zu
schreiben (Klickfeld: bis zu 30, „kannst auch höher gehen").
**Warum:** Die Bestätigung im Browser kann nur Isor geben, und nur
solange er wach ist.
**Damit überholt** ist die Regel aus dem Eintrag darüber „kein neues
Leserecht bei Twitch, keine neue Anmeldung, nichts schreibt in den
Chat". Es bleibt: kein Zugang aus dem Netz, kein Eingriff in OBS.
**Abweichung von den Leitplanken:** „Nur nötige Rechte" verlangt ein
Recht erst, wenn ein gebauter Baustein es braucht. Hier wurden die
Rechte einige Stunden vor dem Bau geholt. Ausgleich: Ein Recht, dessen
Baustein am Morgen nicht steht, kommt wieder aus der Liste, und der
Bericht nennt es. Der Entwickler-Vertrag ist vorher neu gelesen
worden (Stand unverändert 11/01/2023).
**Folge:** Zwei Zeilen in `LEITPLANKEN.md`: „Chat nur live" ist in
Kraft, „Bot ohne Spam" ist neu (Wortlaut von Claude).
Ein Zugang mit mehr Rechten passt auch zu den älteren Ständen in `app`
und `releases\v1.0`: sie prüfen nur, ob ihre vier Rechte dabei sind.
Von Isor: der Wunsch, der Auftrag „alle Freigaben holen", die
Bestätigung. Von Claude: die Auswahl der sieben Rechte.
Verworfen: nur Chat lesen und schreiben, mit eigener Abstimmung über
den Chat statt der von Twitch.

## 2026-12-24 — Version 3.0: Aufbau und Umfang

**Was:** Version 3.0 ist ein eigener Stand neben Version 1.0
(`releases\v1.0`, Etikett `v1.0`) und neben dem Stream-Stand in `app`.
Sie liegt als startbarer Ordner in `releases\v3.0`. Isor hat alle
Entscheidungen über Inhalt und Aufbau an Claude abgegeben (Eintrag
„Test: über Nacht automatisch von Version 1.0 auf Version 3.0").
Entschieden von Claude:
- **Umfang.** Bühne im Alert-Blatt (Bauchbinde, Laufschrift, Zähler,
  Uhr, Tagesziele, Zufallsrad, Effekte, Töne) · Deck mit eigenen
  Tasten und Tastenkürzeln · Abläufe aus mehreren Befehlen ·
  Chat-Befehle und Kanalpunkte · Titel, Spiel, Marker, Clip ·
  Abstimmung und Vorhersage von Twitch, zusätzlich als Tafel im Bild ·
  Werte von OBS (Mikrofon, Aufnahme, verlorene Bilder) · Fenster neu
  mit neun Seiten und Befehlssuche.
- **Besitzer je Feature.** `HubStage`, `HubDeck`, `HubTwitch` besitzen
  je ihren Zustand, ihre Datei und ihre Befehle und melden die Befehle
  beim Befehls-Eingang an. `HubHost` verdrahtet nur.
- **Themen statt einer Sammelmeldung.** Eine Seite sagt beim Verbinden,
  welche Themen sie hören will (`stage`, `deck`, `twitch`, `vote`,
  `obs`). Die Zentrale merkt sich je Thema die letzte Meldung.
- **Eine Datei je Feature und je Port.** `stage.local.json`,
  `deck.local.json`, `twitch.local.json`; eine Probe schreibt
  `<name>.<port>.local.json`. `settings.local.json` behält ihr Format,
  damit Version 1.0 und `app` sie weiter lesen.
- **Chat.** Der Bot schreibt unter Isors eigenem Konto, kein zweites
  Konto. Schreiben ist ab Werk aus. Höchstens eine Zeile je drei
  Sekunden, höchstens fünf wartende. Eine Probe schreibt nie von
  selbst, auch wenn das Schreiben in der echten Datei an ist.
- **Zuschauer steuern OBS nicht.** Ein Chat-Wort oder eine Belohnung
  darf keinen Befehl auslösen, der OBS steuert, auch nicht über einen
  Ablauf (Fund der Prüfrunde am Morgen, behoben in `HubDeck.cs`).
- **Was der Editor nicht überschreibt.** Was Befehle ändern
  (Zählerstand, sichtbar oder nicht, Haken der Tagesziele), nimmt die
  Zentrale nie aus dem Editor, nur Namen, Texte und Reihenfolge.
- **Tastenkürzel.** Ein Buchstabe braucht Strg, Alt oder Win dazu,
  allein dürfen nur F13 bis F24 stehen. Sonst würde ein Kürzel das
  Tippen im Spiel schlucken.
**Warum:** Jedes Feature sollte sich einzeln prüfen und einzeln
abschalten lassen, und der alte Stand sollte lesbar bleiben.
**Nicht gebaut** (stand im Plan der Nacht, fiel dem Stillstand zum
Opfer, `Kern/STOERUNGEN.md`): `HubHost` aufteilen · Start ohne Netz ·
Tests · Sparen an `scene.html` und an der Stream-Liste.
**Offen für Isor:** Der ganze Umfang ist Claudes Wahl. Isor hat ihn
noch nicht gesehen und nichts davon abgenommen.
Verworfen: ein zweites Bot-Konto (zweite Anmeldung, zweiter Schlüssel)
· eine eigene Abstimmung über Chat-Zeilen statt der von Twitch ·
Tasten, die frei JavaScript ausführen.

## 2026-12-24 — Version 3.5: Bedienung und Aussehen

**Was:** Isor hat Version 3.0 am Vormittag selbst gestartet und
gemeldet: „hier gibt es extrem viel", er wisse nicht mehr, was was
ist. Auftrag: bis zu seinem Stopp-Zuruf in einer Schleife eine
Version 3.5 bauen, die nichts Neues kann, aber übersichtlicher,
ruhiger und schöner ist. Ein Agenten-Team prüft nur das Design, ein
Prüfer liest jede Runde auf Fehler, einer gegen die Leitplanken; alle
gemeldeten Fehler werden behoben. Entschieden von Claude nach zwei
Design-Gutachten (Erstnutzer-Blick, Gestalter-Blick):
- **Alltag und Einrichten getrennt.** Was im Stream gedrückt wird,
  steht offen. Was einmal eingerichtet wird, liegt in Karten, die zu
  sind, bis man sie öffnet (im Code `fold`). Zu zeigt eine Karte
  ihren Zustand in einer Zeile und die ein, zwei Knöpfe für den
  Stream.
- **Seitenleiste mit vier Seiten.** Kontrollpult, Deck, Bühne,
  Chat & Twitch. Abläufe, Alerts, Streams und Einstellungen liegen
  hinter „Mehr". Der Check hat keinen Eintrag mehr, ihn öffnet das
  Statusfeld unten links.
- **Nichts doppelt.** Die Leiste oben zeigt auf dem Kontrollpult nur
  noch, was einen Blick braucht. Countdown, Szene, Mikrofon und
  Aufnahme stehen dort auf der Seite selbst.
- **Rahmen nur mit Bedeutung.** Karten sind Flächen ohne Rand. Ein
  Rand steht nur noch für einen Zustand (live, Warnung, gewählt, im
  Bild) oder für ein schwebendes Teil. Fünf Schriftgrößen statt elf.
  Gold heißt Marke, „im Bild" und die eine Hauptaktion einer Karte.
- **Namen.** „Bauchbinde" heißt jetzt „Textschild". „Deck" und
  „Bühne" bleiben. Der Prüfer schlug „Tasten" und „Einblenden" vor;
  das ist Isors Wahl und offen.
- **Umzug.** „Streamwerk beenden", die Adressen für OBS und die
  Ordner stehen jetzt unter „Einstellungen", nicht mehr auf dem Check.
**Warum:** Der Befund beider Gutachten deckt sich mit Isors Eindruck:
Alltag und Einrichten lagen auf denselben Seiten, vieles stand
doppelt da, überall lagen Kästen in Kästen.
**Unverändert:** Befehle, Dateien, Twitch-Rechte, das Stream-Bild.
Version 3.0 bleibt in `releases\v3.0`, 3.5 kommt nach `releases\v3.5`.
Von Isor: der Auftrag, der Maßstab („userfreundlicher für den
App-Bediener, der ich bin"), die Prüfer für Fehler und Richtlinien.
Von Claude: jede einzelne Gestaltungs-Entscheidung.
Verworfen: ein Schalter „Erklärungen zeigen" (noch eine Einstellung;
stattdessen ist jede Erklärung auf eine kurze Zeile gekürzt und steht
in der geöffneten Karte) · Seiten zusammenlegen.

## 2026-12-26 — Test: Agenten-Teams bauen Streamwerk, Isor schaut live zu

**Was:** Isor lässt Streamwerk von drei Teams weiterentwickeln (Design,
Entwicklung, neutrale Prüfung). Die Teams entscheiden selbst, er sieht
über einen Monitor zu „wie bei einem Film". Reihenfolge: zuerst der
Monitor, danach Streamwerk selbst. Schluss nach fünf Bausteinen.
**Warum:** Das Wochenkontingent bis zum 2026-12-30 war fast unbenutzt,
und Isor wollte die Arbeitsweise ausprobieren.
**Regeln für den Lauf:**
- Ein Baustein nach dem anderen: Design, Bau, Prüfung, höchstens eine
  Korrekturrunde. Besteht er dann nicht, hält der Lauf an.
- Zwei Prüfer auf Fable, einer für Code und Regeln, einer für Aussehen
  und Bedienung. Sie haben nichts davon entworfen oder gebaut.
- Kein Commit, nichts wird gelöscht, `app` bleibt unberührt, nichts
  löst in OBS oder bei Twitch etwas aus. Geprobt wird auf den Ports
  5512 bis 5517; Isors Zuschau-Zentrale läuft auf 5511.
**Abweichung von der Arbeitsteilung:** „Block für Block mit seinem Go"
entfällt für diesen Lauf. Alles daraus ist bis zu Isors Durchgang ein
Vorschlag.
Von Isor: der Auftrag, die drei Teams, die Reihenfolge, fünf Bausteine,
Fable als Prüfer, mehrere Agenten je Team. Von Claude: die Regeln.

## 2026-12-26 — Werkstatt-Monitor: Büro von oben und Karte der Dateien

**Was:** Eine Seite `werkstatt.html` in der Zentrale mit zwei Ansichten.
*Büro* (öffnet zuerst): Vogelperspektive mit Räumen für Design,
Entwicklung und Prüfung, Kaffeeküche und Regal „Fertig"; jede Figur ist
ein echter Agent, der läuft, tippt, spricht und beschriftete Ordner
weitergibt. *Karte*: die Quelldateien mit ihren Verbindungen, die gerade
geänderte Datei leuchtet.
**Warum:** Isor will beim Bauen zusehen und Veränderungen und
Zusammenhänge erkennen, ohne Code oder Chatverlauf zu lesen.
- **Nichts ist erfunden.** Dateiänderungen meldet ein Hook von Claude
  Code, der `tools/werkstatt_melden.py` aufruft; Sätze, Übergaben und
  Feierabend melden die Agenten mit demselben Skript. Gemeldet werden
  Dateiname und Zeilenzahlen, nie der Inhalt.
- **Die Zentrale führt Buch, die Seite spielt nur vor.** Nach dem
  Neuladen steht das Büro sofort richtig. Verworfen: die Seite rechnet
  den Stand aus den letzten 300 Ereignissen aus, dann gehen alte Ordner
  und Zahlen verloren.
- **Der Hook steht in `.claude/settings.local.json`** des Harness, nicht
  in der ausgelieferten `settings.json`: Bis März 2027 wird der Harness
  benutzt und nicht umgebaut.
- **Pfade werden gekürzt**, der Windows-Benutzername dieses Rechners
  wird ersetzt („Nichts Geheimes im Bild", `LEITPLANKEN.md`).
**Verhältnis zum Reiter „Aufbau":** Die Karte setzt die Idee aus
„2026-12-23 — Reiter ‚Aufbau' als lebende Karte" als eigene Seite um.
Die Meldung, die durch die Stationen läuft, und der Platz im Fenster
fehlen.
Von Isor: Zuschauen als Ziel, die Firma mit Abteilungen, die
Chibi-Figuren, die Vogelperspektive, die sichtbare Übergabe. Von den
Teams: alle Einzelheiten.
Verworfen: eine Seitenansicht mit drei Zimmern (Claudes erste Skizze,
von Isor korrigiert) · eine schwebende Karte für Einzelheiten, sie
verdeckt das Büro.

## 2026-12-27 — Eigener Chat statt Twitchs Chat-Seite

**Was:** Streamwerk zeichnet den Chat selbst: in den Rahmen „Chat-Log"
von HUD, Start, Pause und Ende sowie als freie Seite `chat.html` für
Szenen ohne Rahmen. Der Schalter für die Rahmen ist ab Werk aus, damit
nichts doppelt steht, solange Twitchs Chat noch in OBS liegt.
**Warum:** Im Stream vom 2026-12-24 zeigte Twitchs Seite den Chat erst
nicht und dann abgeschnitten (alter Kanalname, Kopfzeile, Rangliste).
Entschieden von den Teams:
- **Die Zentrale schickt immer die ganze aktuelle Liste.** Neuladen,
  Wiederverbinden, Löschen und Sperren sind dann derselbe Fall, und
  nichts steht doppelt. Verworfen: einzelne Hinzufügen- und
  Lösch-Aufträge.
- **Fällt die Leitung aus, leert sich der Chat sofort.** Twitch liefert
  verpasste Löschungen nicht nach. Preis: Nach einem Abriss ist der Chat
  kurz leer.
- **Höchstens 60 Zeilen und 10 Minuten, nur im Arbeitsspeicher**
  („Chat nur live", `LEITPLANKEN.md`). Löschen, Sperren und Leeren
  kommen über drei weitere Twitch-Themen, ein neues Recht ist nicht
  nötig.
- **Nur Emotes des eigenen Kanals sind Bilder**, alle anderen stehen als
  Wort da. Grund ist die Leitplanke „Eigene oder lizenzierte Bilder".
  **Offen:** ob Isor sie für den Chat lockern will.
- **Eine Probe-Zentrale zeigt nur erfundene Zeilen.** So kann kein Bild
  aus einer Probe einen echten Zuschauer zeigen.
- **Versionsnummer 3.6**, weil sich Seiten in OBS nur bei neuer Nummer
  selbst neu laden.
Von Isor: der Baustein „Eigener Chat" steht seit Langem in der ROADMAP.
Von Claude: dass er jetzt an der Reihe war.

## 2026-12-27 — Emotes der Zuschauer erscheinen im Chat als Bild

**Was:** Im Chat werden alle Emotes als Bild gezeigt, auch die fremder
Kanäle und Twitchs eigene. Sie laden live von Twitch und werden nicht
gespeichert; lädt eins nicht, steht das Wort da. Löst den Punkt „Nur
Emotes des eigenen Kanals sind Bilder" aus dem vorigen Eintrag ab. Die
Leitplanke „Eigene oder lizenzierte Bilder" hat dafür eine Ausnahme.
**Warum:** Isor selbst benutzt keine fremden Emotes, seine Zuschauer
aber wahrscheinlich schon, sie bringen sie aus anderen Kanälen mit. Der
Chat zeigt nur, was sie geschrieben haben; geschmückt wird das Overlay
damit nicht.
**Bekannte Unsicherheit:** Laut Design-Team zählt Twitchs
Entwickler-Vertrag die allgemeinen Emotes nicht zum ausdrücklich
freigegebenen Material. Ein Verbot der Anzeige im Chat wurde nicht
gefunden; Claude konnte den Vertragstext am selben Tag nicht öffnen.
Von Isor: die Entscheidung. Von Claude: der Wortlaut der Ausnahme.

## 2026-12-27 — Eigener Chat zurückgestellt

**Was:** Der eigene Chat bleibt ausgeschaltet im Code, der Umstieg in OBS
und die Emotes als Bild (voriger Eintrag) werden nicht gebaut. Im Bild
steht weiter Twitchs Chat-Seite. Als Nächstes kommt die Verbindung
(Version 3.7).
**Warum:** Isor liest den Chat im Popout von Twitch und sieht keinen
Bedarf für einen eigenen. Der Auslöser vom 2026-12-24 war vor allem der
alte Kanalname in OBS, und der ist behoben (LOG, 2026-12-24).
**Wieder aufnehmen:** wenn Isor Twitchs Chat im Bild stört.
Von Isor: die Frage nach dem Nutzen und das Ja. Von Claude: der
Vorschlag, ihn zurückzustellen.
