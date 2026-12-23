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
