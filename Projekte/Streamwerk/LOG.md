# LOG.md — Chronik Streamwerk

Ownership: Nur was wann passiert ist — datierte Ereignisse, älteste
oben. Eine **Chronik**: Einträge werden nie geändert oder gekürzt, nur
ergänzt. Was als Nächstes kommt, steht in der ROADMAP dieser Schicht;
warum Streamwerk so gebaut ist, in den DECISIONS; die Lern-Rubriken
stehen in `Kern/LERNLOG.md`.
Format: Ereignisse als `- JJJJ-MM-TT — Ereignis (1–3 Sätze)`.

- 2026-12-22 — Streamwerk gebaut bis V 0.0003, noch ohne eigene Schicht:
  Zentrale, Quest-HUD, Szenen, Alerts und Kontrollpult. Der Bericht
  dazu steht im STREAMLOG unter „2026-12-22 (abends) — Streamwerk:
  eigenes System statt Twitch-Widgets".
- 2026-12-22 — Schicht angelegt, nachts in einer neuen Session:
  DECISIONS, ROADMAP und LOG unter `Projekte/Streamwerk/`, Marke
  `PROJEKT_STREAMWERK` in `Kern/PFADE.md`. Die offenen Code-Punkte aus
  dem STREAMLOG sind in die ROADMAP dieser Schicht übernommen.
- 2026-12-22 — Statistik-Sammler und eigenes Fenster gebaut, in
  derselben Session: Die Zentrale schreibt je Stream eine Messdatei und
  läuft jetzt als `Streamwerk.exe` mit eigenem Fenster. Beides als
  zweite Instanz auf einem Nebenport geprobt, Isors laufende Zentrale
  blieb dabei unberührt; der erste eigene Start und der erste eigene
  Stream stehen aus (ROADMAP dieser Schicht).
- 2026-12-22 — Umstieg und neue Oberfläche, kurz vor Mitternacht: Isors
  alte Zentrale auf sein Ja beendet, Streamwerk läuft seither aus der
  exe. Dazu die Oberfläche mit Seitenleiste (Übersicht, Streams, Alerts)
  und die erste Fassung der Auswertung gebaut; alle Seiten im Browser
  durchgesehen, OBS meldete sich mit sechs Overlay-Seiten an.
- 2026-12-23 — Last gemessen und Entwickler-Vertrag gelesen: Streamwerk
  braucht im Leerlauf 0,05 % der CPU und rund 290 MB. Zwei Stellen
  rechtlich bereinigt (keine Namen mehr in Dateien, Testmodus als
  Wegwerf-Ordner), Probe-Bau ohne Fehler, noch nicht gelaufen. Die
  Probe-Datei des fremden Streams liegt im Lösch-Archiv. Isor hat
  Streamwerk um 09:50 erstmals selbst gestartet.
- 2026-12-23 — Erste Regelprüfung und Behebung, mittags: Der
  Prüf-Agent meldete neun Funde, der wichtigste ein möglicher Absturz
  bei hängender Twitch-Abfrage. Die Funde 1 bis 8 sind auf Isors Ja
  behoben (DECISIONS dieser Schicht), `LEITPLANKEN.md` trägt neu die
  Regel „Zugang stündlich prüfen". Bau ohne Warnung, Probe auf dem
  Nebenport, Türkontrolle mit neun Anfragen geprüft, Streamwerk läuft
  seit 13:44 mit dem Neubau. Der zweite Prüflauf fand keinen Weg eines
  Namens auf die Platte, meldete aber zehn weitere Punkte; sie liegen
  bei Isor, geändert ist dazu nichts. Nebenbei nachgelesen: OBS sendet
  1280×720 mit 6000 kbps.
- 2026-12-23 — Zweite Behebungsrunde, früher Nachmittag: Neun Punkte
  des zweiten Prüflaufs auf Isors Ja behoben (DECISIONS dieser
  Schicht). Bau ohne Warnung, Probe auf dem Nebenport, Aufräumen alter
  Probe-Dateien mit erfundenen Dateien geprüft, Streamwerk läuft seit
  14:14 mit dem Neubau. Nicht auslösbar und deshalb ungeprüft: hängende
  Abfrage, entzogene Anmeldung, stündliche Prüfung. Offen bei Isor: der
  Weg für Alert-Ton und Alert-Einstellungen.
- 2026-12-23 — Ereigniszeiten auf die Minute, nachmittags: Isors
  Entscheidung zum letzten Fund umgesetzt, Bau ohne Warnung, Streamwerk
  neu gestartet. Ungeprüft bis zum ersten echten Ereignis in einem
  eigenen Stream. Nebenbei geklärt: Twitchs Meldung „Bitrate zu hoch"
  passt zu 6000 kbps Video plus 160 kbps Ton; ein Test mit 5700 ist
  vorgeschlagen, nicht gemacht.
- 2026-12-23 — Meldungen statt Abfragen, nachmittags: Isors Vorschlag
  umgesetzt (DECISIONS dieser Schicht → „Twitch meldet, Streamwerk
  fragt nur noch das Nötige"). Bau ohne Warnung; in der Probe nahm
  Twitch alle zwölf Abos an, das Hauptfenster wechselte 5 Sekunden nach
  dem Start auf den 5-Minuten-Takt. Ungeprüft bis zum ersten eigenen
  Stream: ob die Meldung „Stream läuft" die Aufzeichnung rechtzeitig
  startet. Isor hat zuvor um 15:50 die Test-Knöpfe durchgedrückt.
- 2026-12-23 — Schnitt vor dem nächsten Baustein, später Nachmittag:
  OBS-Aufbau gelesen und mit Isor geklärt, wer was entscheidet. Der
  Baustein „Alert-Blatt mit Ton" steht mit allen Entscheidungen in der
  ROADMAP dieser Schicht, gebaut ist davon nichts. Isor schneidet die
  Session bei 68 % Kontext.
- 2026-12-23 — Alert-Blatt und OBS-Umbau, abends: Schritte 1, 2 und 4
  des Bausteins gebaut. Eigene Seite `alerts.html`, auf dem Nebenport
  geprobt; Ton-Ordner mit sechs MP3 aus dem gekauften Paket, von Git
  ausgenommen; OBS-Sammlung „Streamwerk" per Skript umgebaut und in OBS
  je Szene geprüft, Ausgabe 1920×1080 bei 5800 kbps. OBS hat die
  Sammlung um 17:19 selbst gespeichert, der Umbau stand darin.
- 2026-12-23 — Zwischenspeicher-Fehler gefunden und behoben, abends:
  OBS zeigte zweimal einen alten Stand (erst das „LIVE"-Schild, dann
  die Alert-Logik), obwohl die Zentrale den neuen auslieferte. Isor
  fand den zweiten Fall beim Durchdrücken der Test-Knöpfe: Abo und Bits
  kamen klein unten statt mittel oben. Behoben mit „no-cache" in der
  Zentrale und einmal „Cache aktualisieren" an der Quelle in OBS; die
  Probe im frischen Browser hatte den Fehler nicht gezeigt.
- 2026-12-23 — Drei Alert-Stufen und Kamera-Rahmen, abends: Stufe
  „mittel" gebaut, Aufteilung nach Isor, auf dem Nebenport und in OBS
  geprüft. Abzeichen am Kamera-Rahmen entfernt, „LIVE" bei 1476 links
  im Rahmen. Streamwerk zweimal neu gebaut und neu gestartet, zuletzt
  17:28, jeweils ohne Warnung. Offen geblieben: Schritt 3 (Ton) und
  Schritt 5 (Prüf-Agent). Isor schneidet die Session bei 76 % Kontext.
- 2026-12-23 — Abend-Doku zurückgeholt, abends: Im Harness-Repo hatte
  der Commit „Update V 0.0131" die Doku des Abends wieder entfernt
  (sieben Dateien, Stand danach zeilengleich mit 0.0130). Auf Isors Ja
  aus dem Commit davor zurückgeholt, nichts committet.
- 2026-12-23 — Alert-Regel je Meldungsart und Ton, abends: Auf Isors
  „mach so, wie du denkst" entschieden und gebaut (DECISIONS dieser
  Schicht). Bau ohne Warnung. Auf dem Nebenport per Bildschirmfoto
  geprüft: alle drei Größen oben und unten, Bits mit 50 und 150, Stil
  „Figur", Szene „Start", Regel-Tabelle im Fenster. Gemessen: der Ton
  startet mit der gewählten Datei bei 80 % und ist 1 s nach dem Ende
  der Meldung still. Töne über die Tabelle zugeordnet, exe nach `app\`
  veröffentlicht. Streamwerk und OBS waren die ganze Zeit aus, der Ton
  in OBS ist also ungeprüft. Beim Test lief ein Ton einmal rund 5 s
  über Isors PC-Ausgabe.
- 2026-12-23 — Dritte Regelprüfung, abends: Der Prüf-Agent las den
  ganzen Bestand gegen `LEITPLANKEN.md`: ein Fund bei „Maß halten",
  fünf Randfälle, zwölf Regeln halten, die Herkunft der Bilder war
  nicht prüfbar. Fund und zwei Randfälle am Code nachgeprüft. Geändert
  ist nichts, die Punkte stehen in der ROADMAP dieser Schicht.
- 2026-12-23 — Fund „Maß halten" behoben, abends: Auf Isors Ja wartet
  die Zentrale nach einer gescheiterten Runde den laufenden Takt
  (DECISIONS dieser Schicht). Bau ohne Fehler, exe nach `app\`
  veröffentlicht um 18:32. Nicht gestartet und nicht geprobt: OBS lief
  inzwischen, und der Fehlerfall lässt sich nicht gezielt auslösen.
- 2026-12-23 — Isors Test und Design-Runde, abends: Isor hat
  Alert-Regel und Ton geprüft: Regel-Tabelle im Fenster, Test-Knöpfe
  laufen, Ton in OBS gehört. Seine zwei Funde: Die kleine Meldung deckt
  in Start, Pause und Ende das Bild, und „LIVE" steht auch offline im
  Bild. Daraus und aus den Randfällen der dritten Regelprüfung vier
  Einträge in den DECISIONS dieser Schicht, zwei neue bekannte Stände
  in `LEITPLANKEN.md`. Am Code nichts geändert. Danach Wechsel des
  Abschnitts zu Development.
- 2026-12-23 — Fünf Blöcke gebaut, abends: Kleine Meldung in Start,
  Pause und Ende unter dem Ticker (gemessen 130 bis 830, 954 bis 1038),
  Mittel und Groß dort immer oben. „LIVE"-Schild folgt der neuen Angabe
  „auf Sendung": offline unsichtbar, im Beobachtungsmodus sichtbar.
  Spalte „Animation" mit Haken nur bei „Ziel gestartet" und „Ziel
  erreicht". Zwei Sorten Runden: vier Messzeilen im Abstand von 30,2 s,
  die Ereignis-Runde 5 s nach dem Start schrieb keine. Alte Protokolle:
  eine drei Tage alte Probe-Datei war nach dem Start weg, eine frische
  blieb. Chat und Quests getauscht (Quests 24 bis 724, Chat 748 bis
  1438), Chat-Quelle in Zocken und Dev per Skript von 50/882 nach
  774/882. Bau jedes Mal ohne Warnung, exe nach `app\` veröffentlicht.
  Isor hatte Streamwerk und OBS dafür geschlossen. Ungeprüft: alles in
  OBS selbst und die Wege über echte Twitch-Meldungen.
- 2026-12-23 — Vierte Regelprüfung und Umbau, abends: Der Prüf-Agent
  las die fünf Blöcke gegen `LEITPLANKEN.md`: kein Fund, elf Regeln
  halten, aber zwei Fehler und mehrere Randfälle in der neuen
  Runden-Schleife und im Löschen der Protokolle; am Code nachgeprüft.
  Auf Isors Wahl umgebaut zu zwei getrennten Schleifen (DECISIONS
  dieser Schicht). Bau ohne Warnung. Probe auf dem Nebenport: im
  Beobachtungsmodus Messzeilen bei 0, 33,4 und 63,6 s (die Meldung
  „Leitung steht" weckte die Stream-Schleife einmal), die erste ohne
  Follower-Zahl, weil die Kanal-Schleife noch nicht geantwortet hatte;
  offline wechselte der Takt 3 s nach dem Start von 30 auf 300 s. Zwei
  drei Tage alte Nebenport-Protokolle waren nach dem Start weg, das
  gleich alte Vorgänger-Protokoll der Hauptinstanz blieb. Drei Sätze in
  `LEITPLANKEN.md` nachgezogen. Isors Streamwerk lief währenddessen mit
  der exe von 19:34, die neue liegt noch nicht in `app\`.
- 2026-12-23 — Gegenlesen des Umbaus, abends: Ein zweiter Prüf-Agent
  las die zwei Schleifen: ein Fund bei „Maß halten", dreizehn
  Randfälle, sonst hält der Umbau. Auf Isors Ja drei Stellen behoben
  (DECISIONS dieser Schicht), Bau ohne Warnung. Probe auf dem Nebenport:
  Zustand kommt an, ein drei Tage altes Nebenport-Protokoll war nach
  dem Start weg, eine gleich alte Datei ohne Portnummer blieb. Isors
  Streamwerk lief bis zum Session-Ende, in `app\` liegt deshalb weiter
  die exe von 19:34.
- 2026-12-23 — Neue exe und Isors Blick, gegen 21:00 in einer neuen
  Session: Streamwerk regulär geschlossen, exe mit den zwei Schleifen
  nach `app\` veröffentlicht (Bau ohne Warnung) und neu gestartet; im
  Protokoll steht der Takt der Stream-Schleife, sechs Seiten verbanden
  sich von selbst wieder. Isors Blick in OBS und ins Fenster: Chat im
  Rahmen, kleine Meldung unter dem Ticker, Spalte „Animation" samt
  Scrollen im schmalen Fenster und das „LIVE"-Schild passen. Die
  Bits-Stufen ab 1000 und ab 2000 hatte er um 20:09 selbst ausgelöst
  (Test-Bits 1111 und 2222 im Protokoll), auch sie passen.
- 2026-12-23 — OBS-Fernsteuerung Stufe 1, gegen 21:30: `ObsRemote.cs`
  neu, Anschluss in `HubHost.cs`, `OverlayClients.cs`, `StreamState.cs`,
  `live.js`, `app.html`, `app.js` (DECISIONS dieser Schicht). Bau ohne
  Warnung. Probe auf dem Nebenport: bei ausgeschalteter Fernsteuerung
  meldet der Status „off". Danach auf Isors Ja OBS geschlossen, den
  Schalter in OBS' Einstellungsdatei per Skript eingeschaltet
  (Passwortschutz blieb an), exe nach `app\` veröffentlicht. Echter
  Fall: OBS um 21:31:39 zuerst gestartet, die Probe-Instanz verband
  sich um 21:31:42 und las die Szene „Ende"; Streamwerk um 21:32:12
  gestartet, verbunden um 21:32:13, um 21:32:19 sechs Quellen neu
  geladen, danach 6 Overlays verbunden und kein weiteres Neuladen. Die
  Zentrale belegte danach 37 MB. Ungeprüft: Passwort abgelehnt, in OBS
  beendete Sitzung, eine Quelle, die leer bleibt.
- 2026-12-23 — Neutrales Gutachten, gegen 21:00 bis 21:30: Ein
  unabhängiger Agent las den ganzen Code ohne Claudes Urteil: kein
  Verstoß gegen `LEITPLANKEN.md`, acht Fehler-Punkte, zehn
  Entwurfs-Schwächen, fünf Nähte für das Ziel „Steuerzentrale". Die
  Befunde stehen in `_HARNESS_Streamwerk_Gutachten.md` in der
  Repo-Wurzel, mit dem Stand der Nachprüfung je Punkt. Entschieden ist
  dazu noch nichts.
- 2026-12-23 — Erstes Viererpaket aus dem Gutachten gebaut, gegen
  21:40: auf Isors Wahl alle vier. Alert-Leitung als eigene Zeile im
  Fenster (`TwitchEvents.cs`, `HubHost.cs`, `StreamState.cs`,
  `app.html`, `app.js`). Alert-Schlange läuft nach einem Fehler weiter
  und nimmt nur bekannte Arten (`alerts.js`). Ein abgelaufener
  Countdown wird beim Start verworfen (`HubHost.cs`). Ein Schreibfehler
  der Stream-Datei bleibt im Recorder und wird getrennt gemeldet
  (`StreamRecorder.cs`). Bau ohne Warnung. Probe auf dem Nebenport im
  Beobachtungsmodus: Alert-Leitung „steht" nach 3 s; Stream-Datei 32 s
  gesperrt, währenddessen „Twitch ok" weiter wahr und „Statistik wird
  nicht geschrieben" gemeldet, danach wieder gut, eine Messzeile
  verloren. Im Browser: nach einer unbekannten Art und nach einer
  absichtlich zerstörten Meldung erschien die nächste Meldung. Nicht
  auslösbar und ungeprobt: der verworfene Countdown. exe nach `app\`
  veröffentlicht und um 21:42 gestartet; OBS lief weiter, keine Quelle
  wurde neu geladen.
- 2026-12-23 — Regelprüfung der OBS-Fernsteuerung, bis gegen 21:45:
  Der Prüf-Agent las Stufe 1 gegen `LEITPLANKEN.md`: kein
  Regelverstoß, keine Verklemmung, kein Weg für das Passwort nach
  außen. Ein Fund mittleren Gewichts (eine Vorschau oder ein
  Browser-Tab mit derselben Seite verdeckt eine leere OBS-Quelle) und
  sechs kleine. Am Code noch nichts dazu geändert.
- 2026-12-23 — Vier Punkte der Regelprüfung behoben, gegen 21:50: auf
  Isors Wahl. Eine Seite meldet sich nur noch, wenn sie in OBS läuft
  (`window.obsstudio`), und nur solche Seiten zählen als Overlay und
  als „verbunden" (`live.js`, `OverlayClients.cs`, `HubHost.cs`); die
  Kennung „Fenster" in `app.html` entfällt damit. Der Neulade-Zähler
  überlebt Verbindungsabbrüche, eine abgelehnte Anfrage bricht die
  Runde nicht mehr ab, jeder Fehlerweg schreibt eine Protokollzeile,
  neuer Zustand „gestört" (`ObsRemote.cs`, `app.js`). Satz zum
  OBS-Passwort in `LEITPLANKEN.md` bei „Schlüssel geheim". Bau ohne
  Warnung. Echter Fall erneut: OBS um 21:48:13 zuerst, Streamwerk um
  21:48:36, um 21:48:42 sechs Quellen neu geladen, danach 6 Overlays.
  Gegenprobe: HUD zusätzlich in einem Browser-Tab geöffnet, die Seite
  verband sich, die Zahl blieb bei 6, kein weiteres Neuladen. Nicht auf
  dem Nebenport geprobt, weil der Weg nur mit OBS-Quellen des eigenen
  Ports läuft; Isor war offline. Ungeprobt bleiben „gestört",
  abgelehntes Passwort und beendete Sitzung.
- 2026-12-23 — **Weihnachtsversion: entworfen, Generator für die
  Schmuck-Ebene gebaut (Block 1 von 5).** Entwurf: fünf Knowledge-Seiten
  (OBS fernsteuern · Seite erkennt OBS · lokale Schnittstelle sperren ·
  Bild-Differenz als Schmuck-Ebene · Aufträge an ein Bildwerkzeug),
  Vorlagen-Fotos des Layouts, Aufträge 21 bis 23, ChatGPT-Ergebnisse
  einsortiert (`06_Stream\Grafik`). Bau: `weihnachten_ebene.py` in
  `06_Stream\Grafik\Werkzeuge` erzeugt `Weihnachten_Ebene_Szene_v1.png`
  und `Weihnachten_Ebene_HUD_v1.png`. Drei Sorten Pixel: festes Stück
  (deckend, Löcher gefüllt), dünne Linie (so durchsichtig wie gemalt),
  Lichtschein (hellt nur auf, im Grünkanal gemessen). Rahmenlinien
  bleiben bei der Seite; Schnee darf von oben und von der Seite in ein
  lebendes Feld hängen. **Geprüft:** gegen das ChatGPT-Bild gerechnet
  (Abweichung über 45 nur an Rahmenlinien und im großen Bildrahmen, beides
  gewollt), Ausschnitte in voller Größe neben dem Original, HUD über
  gelbem Testgrund. Drei Rückmeldungen von Isor eingearbeitet: Flecken
  (fehlender Lichtschein, Loch im Hut), abgeschnittener Schnee am
  Quest-Feld, gelbe Strichreste unter dem Schnee in der Startszene.
  Ursache der Strichreste: ChatGPT zeichnet die Oberkanten der Felder
  rund 3 Pixel tiefer als die Seite. Farbtests dagegen haben Lämpchen
  und Schleife beschädigt und wurden zurückgenommen; es gilt eine feste
  Regel (im Streifen an der Oberkante jedes Felds darf nur Schnee in
  der Ebene stehen). **Nicht geprüft:** in der Seite, in OBS, Szenen Pause und
  Ende. Am Streamwerk-Code ist noch nichts geändert.
- 2026-12-24 — **Weihnachtsversion: Blöcke 2 bis 4 gebaut, in der
  Nacht bis gegen 00:45.** Zentrale: Einstellung `Look` (`HubSettings.cs`,
  Log-Zeile in `HubHost.cs`). Seiten: `look.js` neu, Ebene, Stücke,
  Licht- und Schneekästen in `scene.html` und `hud.html`, Regeln in
  `hud.css`, Schalter „Overlay" in `app.html` und `app.js`. Look-Ordner
  `overlay\assets\looks\christmas` (2,0 MB, vom Generator geschrieben,
  dazu `look.css` von Hand). **Geprüft:** Bau mit 0 Warnungen; Probe
  auf Port 5511: „christmas" wird angenommen, ein unbekannter Wert fällt
  auf „normal", die Seiten zeigen den Look pixelgleich zur Vorschau
  über die Adresse, die Karte „Overlay" zeigt die Wahl; die
  Einstellungsdatei danach bytegleich zurückgespielt, Probe beendet.
  Normaler Look auf allen vier Seiten gegen die Fotos von vor dem
  Umbau: 0 abweichende Pixel. Bewegung im echten Browser gemessen:
  Lampen im Wechsel, Kugeln und Schneemann drehen, 70 Flocken.
  **Nicht geprüft:** in OBS, Last in OBS, die neue Fassung im Ordner
  `app` (Isors Fenster lief die ganze Zeit mit der alten). Ab dem
  Schalter ohne Erklärteil gebaut, auf Isors Ansage („mach einfach").
- 2026-12-24 — **Regelprüfung des Looks, gegen 01:00.** Prüf-Agent
  gegen `LEITPLANKEN.md`: kein Verstoß. Fünf Hinweise, vier behoben:
  Look-Namen aus Adresse, Speicher und Zentrale gehen nur noch als
  schlichte Namen durch (sie werden Teil einer Datei-Adresse) ·
  ausgeschnittene Stücke bleiben unsichtbar, bis ihre Stil-Datei sie
  gesetzt hat, und `look.js` läuft in `scene.html` vor dem Skript der
  Seite (kein Aufblitzen von Stück oder Bild) · Kommentar in
  `HubSettings.cs` berichtigt · das Geschenk am großen Bildrahmen war
  links gerade abgeschnitten, es wird jetzt über drei enge Kästen
  gehalten. Nicht behoben, weil nur mit einer alten Fassung der Zentrale
  möglich: Der Schalter meldet „Gespeichert", obwohl die alte Zentrale
  den Look verwirft. Danach alle vier Seiten neu fotografiert und am
  Bild geprüft.
- 2026-12-24 — **Lichtflächen des Looks verkleinert, gegen 01:20.**
  Die drei Kästen für Lampenschein und Laterne waren je so groß wie das
  ganze Bild. Der Generator gibt ihnen jetzt Platz und Größe ihrer
  Lampen (`scene.css`, `hud.css` im Look-Ordner), die Regel in
  `overlay\hud.css` legt keine Größe mehr fest. Im HUD belegen die
  drei Kästen zusammen noch 3,8 % der früheren Fläche. **Geprüft** im
  echten Browser: Maße und laufende Animation ausgelesen, Lampen und
  Laterne leuchten an ihren Plätzen, die zwei Lampengruppen stehen
  gegenläufig. **Nicht geprüft:** die Last in OBS, vorher wie nachher.
- 2026-12-24 — **Last des Looks in OBS gemessen, gegen 00:40 nach der
  Rechneruhr, vor dem ersten Stream.** Gemessen an Isors laufendem OBS und Streamwerk
  (Hauptport), je 20 Sekunden: Prozessorzeit von OBS und seinen
  Browser-Seiten, dazu die Auslastung der Grafikkarte durch diese
  Prozesse. Den Schalter „Overlay" hat Claude mit Isors Ja über die
  Kontrollpult-Seite umgestellt, die Szene hat Isor in OBS gewählt.
  **Szene Start:** Weihnachten 4,6 % des Prozessors (16 Kerne), Seiten
  48 % eines Kerns, Grafikkarte im Mittel 3,0 %; Normal 3,2 %, Seiten
  25 %, Grafikkarte 1,5 %; Wiederholung mit Weihnachten 4,6 %, Seiten
  46 %, Grafikkarte 3,3 %. **Szene Zocken:** Weihnachten 2,5 %, Seiten
  13 %, OBS selbst 27 % eines Kerns, Grafikkarte 2,7 %; Normal 1,2 %,
  Seiten 0,7 %, OBS selbst 19 %, Grafikkarte 2,3 %. Der Look kostet in
  beiden Szenen rund 1,4 Prozentpunkte des Prozessors. Danach steht der
  Schalter wieder auf Weihnachten. **Nicht gemessen:** mit laufendem
  Spiel · OBS' Zahl der verpassten Frames · der Stand vor dem
  Verkleinern der Lichtflächen. Die Zocken-Werte sind je eine Messung.
  Das Messskript lag nur im Session-Ordner, nicht im Repo.
- 2026-12-24 — **OBS-Fernsteuerung Stufe 2 und Befehls-Eingang gebaut,
  gegen 01:00 nach der Rechneruhr.** Alle vier Blöcke in einem Zug, auf
  Isors Ansage („alle Blöcke nach und nach, dann Bescheid"). Neu:
  `HubCommands.cs` (eine Adresse `POST /api/command`, feste Liste von
  vier Befehlen, Probe-Sperre, je Befehl eine Zeile im Protokoll ohne
  Werte). `ObsRemote.cs` hält die Szenenliste (einmal beim Verbinden,
  danach auf OBS' Meldungen) und schaltet eine Szene. `StreamState.cs`
  trägt die Liste zu den Seiten. `HubHost.cs`: die Adressen für
  Countdown, Test-Alert und Beenden sind weg, ihre Arbeit hängt an den
  Befehlen. Fenster: Karte „Szenen" als erste Karte der Übersicht,
  Countdown, Test-Knöpfe und „Streamwerk beenden" laufen über die neue
  Adresse (`app.html`, `app.js`, `app.css`). **Geprüft:** Bau mit 0
  Warnungen. Probe auf Port 5511 neben Isors laufendem Streamwerk: die
  Liste kommt in OBS' Reihenfolge an (Start, Ende, Pause, Zocken, Dev,
  gegen OBS' eigene Szenendatei verglichen), die laufende Szene ist
  hervorgehoben; Schalten wird der Probe verweigert, mit Satz im
  Fenster und Zeile im Protokoll, OBS blieb auf seiner Szene;
  unbekannter Befehl, unlesbarer Inhalt und falscher Wert werden
  abgelehnt; Countdown an und aus, Test-Alert und Beenden laufen; die
  drei alten Adressen antworten mit 404, eine fremde Herkunft mit 403.
  In der Seite mit nachgestelltem Zustand geprüft: ohne OBS bleiben die
  fünf Knöpfe grau stehen, eine ältere Zentrale bekommt den Hinweis
  „neu starten". Die Einstellungsdatei war danach bytegleich.
  **Nicht geprüft:** das echte Schalten einer Szene (geht nur auf dem
  Hauptport) · OBS' Meldungen zu neuen, gelöschten und umbenannten
  Szenen · die neue exe im Ordner `app`. Isors Fenster läuft noch mit
  der alten exe und hat die neue Seite schon geladen; bis zum Neustart
  zeigen Szenen, Countdown, Test und Beenden dort den Hinweis auf die
  ältere Zentrale.
- 2026-12-24 — **Regelprüfung des Befehls-Eingangs, gegen 01:15 nach
  der Rechneruhr.** Prüf-Agent gegen `LEITPLANKEN.md`, nur gelesen. Ein
  Fund als Belastung bei „Keine Namen auf der Platte": Die Art eines
  Test-Alerts kommt als freier Text aus der Anfrage und steht so im
  Protokoll (`SendTestAlertAsync` und `HandleEventAsync` in
  `HubHost.cs`); die alte Adresse hatte dieselbe Lücke, das Fenster
  selbst schickt nur feste Arten. Alle übrigen Regeln ohne Fund. Dazu
  fünf Fehler, keiner hält die Zentrale an: ein Fehlersatz verdeckt die
  Countdown-Anzeige bis zum nächsten gelungenen Klick · der Fehlersatz
  der Szenen-Karte bleibt stehen, bis wieder geklickt wird · scheitert
  „Streamwerk beenden", steht der Grund nur im Hinweis am Knopf · eine
  Szenenmeldung kann von der Antwort auf die Listenfrage überholt
  werden, dann ist kurz der falsche Knopf hervorgehoben · ein
  Sonderzeichen-Rest im Befehl kann statt einer Ablehnung einen
  Serverfehler geben. Am Code gegengelesen: der Fund und die ersten
  drei Fehler stimmen, die letzten beiden sind möglich, nicht
  nachgestellt. Geändert ist nichts, die Punkte liegen bei Isor.
- 2026-12-24 — **Sechs Punkte der Regelprüfung behoben, neue exe im
  Ordner `app`, gegen 01:05 nach der Rechneruhr.** Auf Isors Ja („mach
  alles"). Test-Alert nimmt nur noch die Arten, die einen Alert haben
  (`HubSettings.IsAlertKind`, `HubHost.cs`) · der Fehlersatz am
  Countdown verschwindet nach 6 Sekunden · der Fehlersatz der
  Szenen-Karte verschwindet, sobald OBS eine andere Szene meldet oder
  die Verbindung wechselt · scheitert „Streamwerk beenden", steht der
  Grund sichtbar unter dem Knopf (`app.html`, `app.js`) · eine
  Szenenmeldung, die die Antwort auf die Listenfrage überholt, behält
  recht (`ObsRemote.cs`, Zähler `_sceneStamp`) · ein Befehl mit
  kaputtem Zeichen gilt als unlesbar (`HubCommands.cs`). **Geprüft:**
  Bau mit 0 Warnungen; Probe auf Port 5511: freie Art mit Zeilenumbruch
  abgelehnt, „cheer" und „goaldone" laufen, kaputtes Zeichen gibt die
  Ablehnung „unlesbar", der Szenen-Satz bleibt bei fremden Neuigkeiten
  stehen und verschwindet beim Szenenwechsel (nachgestellter Zustand),
  Beenden über den Befehl sauber, Einstellungsdatei bytegleich.
  **Nicht geprüft:** der Countdown-Satz und der Satz unter dem
  Beenden-Knopf (lassen sich nur mit einer scheiternden Zentrale
  auslösen) · der überholte Listen-Fall (nicht auslösbar) · der
  Prüf-Agent hat die Korrekturen nicht gegengelesen. Isor hatte
  Streamwerk inzwischen geschlossen; danach `dotnet publish` nach
  `app`. Die neue exe ist noch nicht gestartet worden.
- 2026-12-24 — **Isors Test der Szenen-Knöpfe.** Neue exe aus `app`
  gestartet, die Szenen am echten OBS geschaltet. Isors Bericht: „ok
  klappt". Einzelheiten hat er nicht genannt.
- 2026-12-24 — **Gutachten, zweites Viererpaket entschieden, gegen
  01:08 nach der Rechneruhr.** b3, b4, b5 und b7 werden gebaut
  (DECISIONS, „Gutachten, zweites Viererpaket"). Alle vier vorher am
  Code gegengelesen.
- 2026-12-24 — **Seiten wandern beim Bau mit (b7), gegen 01:11 nach
  der Rechneruhr.** `Streamwerk.Hub.csproj` kopiert `overlay` beim
  `publish` neben die exe, `HubConfig.cs` wählt den Ordner
  (`PagesFolder`), `HubHost.cs` zeigt Seiten und Töne von dort und
  schreibt die Herkunft ins Protokoll. **Geprüft:** Bau ohne Fehler;
  ein Probe-Bau in einen Wegwerf-Ordner auf Port 5511 meldet „eigene
  Kopie" und liefert eine Datei, die es nur in der Kopie gibt; der Bau
  aus den Quellen meldet „Arbeitsordner" und kennt die Datei nicht;
  die Tonliste kommt an. Einstellungsdatei bytegleich. **Nicht
  geprüft:** der Bau nach `app` selbst (Isors Streamwerk lief) und
  damit die Overlays in OBS aus der Kopie.
- 2026-12-24 — **Stand für den ersten Stream eingefroren, gegen 01:14
  nach der Rechneruhr.** Auf Isors Wahl („jetzt einfrieren"): der von
  ihm getestete Stand plus „Seiten wandern mit" liegt in `app`, samt
  `app\overlay`. Gebaut in einen Zwischenordner, solange sein
  Streamwerk lief, und nach dem Schließen hineinkopiert; die Kopie der
  Seiten ist gleich dem Arbeitsordner von 01:11. Was danach gebaut
  wurde, ist nicht darin. **Nicht geprüft:** der Start aus `app` und
  die Overlays in OBS.
- 2026-12-24 — **Isors Meldung: „Streamwerk beenden" ging nicht.**
  Nicht nachgestellt. Das Hauptprotokoll zeigt um 01:13:25 den Befehl
  `hub.stop` als ausgeführt und zwei Sekunden später das Ende. In einer
  Probe auf Port 5511 beendet der Knopf mit zwei echten Klicks. Der
  Knopf fragt nach dem ersten Klick 4 Sekunden lang „Wirklich
  beenden?". Offen ist, was Isor gesehen hat.
- 2026-12-24 — **Sende-Grenze, Countdown und Alert-Schlange gebaut (b3,
  b4, b5), gegen 01:18 nach der Rechneruhr.** `OverlayClients.cs`
  (3 Sekunden je Nachricht, dann Trennen mit Zeile im Protokoll),
  `HubSettings.cs`, `StreamState.cs`, `HubHost.cs`, `scene.html`,
  `app.js` (Countdown im Zustand, Entwurfsdatei), `alerts.js`,
  `live.js`, `app.html` (Grenze 20, „überspringen", „verwerfen").
  **Geprüft:** Bau mit 0 Warnungen. Probe auf Port 5511: von 25
  Test-Alerts erschienen 21, einer nach dem anderen per „überspringen";
  „verwerfen" leert Bild und Schlange; der Countdown kommt im Zustand
  an, die Startszene zählt ihn, die Einstellungsdatei enthält ihn nach
  dem Speichern nicht mehr, kein Entwurf bleibt liegen; eine
  nachgebaute Seite, die nichts mehr annimmt, hielt eine Sendung 3,0
  Sekunden auf und wurde getrennt, danach lief alles weiter. Isors
  Einstellungsdatei danach aus der Sicherung zurückgespielt.
  **Nicht geprüft:** in OBS · „überspringen" bei einem großen Alert mit
  Video · keine Regelprüfung durch einen Agenten · nichts davon liegt
  in `app`.
- 2026-12-24 — **Drei kleine Gutachten-Punkte gebaut (a4, a5, a8),
  gegen 01:21 nach der Rechneruhr.** `app.js` (Fenster zeigt „Live"
  nach „auf Sendung", Zahlen erst, wenn Twitchs Liste sie liefert),
  `quests.js` und `goals.html` (eine Zeile ohne Ziel fällt auf den
  Strich zurück), `HubConfig.cs`, `HubHost.cs`, `MainWindow.cs`,
  `config.example.json` (Feld `channel` weg, eigener Satz für eine
  unlesbare Konfiguration). **Geprüft:** Bau mit 0 Warnungen; im
  Fenster mit nachgestelltem Zustand alle vier Fälle von „auf Sendung"
  und Liste; im HUD ein nachgestellt verschwundenes Abo-Ziel.
  **Nicht geprüft:** der neue Satz bei unlesbarer Konfiguration (hätte
  Isors Konfigurationsdatei gebraucht) · am echten Stream.
- 2026-12-24 — **Offene Randfälle entschieden, gegen 01:22 nach der
  Rechneruhr.** Vier erledigt, die übrigen bleiben bekannter Stand
  (DECISIONS, „Offene Randfälle"). Gebaut wurde dafür nichts.
- 2026-12-24 — **Zweite Regelprüfung, über alles Uncommittete, gegen
  01:23 nach der Rechneruhr.** Prüf-Agent gegen `LEITPLANKEN.md`, nur
  gelesen: kein Verstoß, alle Regeln einzeln ohne Fund. Fünf Randfälle,
  am Code gegengelesen, vier behoben: zwei Speicherungen der
  Einstellungen zugleich (eine Sperre in `HubHost.cs`, Speicher und
  Datei wechseln zusammen) · ein Bau in die Repo-Wurzel hätte den
  Seitenordner gelöscht (der Kopierschritt in `Streamwerk.Hub.csproj`
  rührt dann nichts an) · eine Seite an einer Zentrale ohne Countdown
  rechnete mit einem leeren Wert (`scene.html`) · ein übersprungener
  großer Alert konnte nach einer langsamen Video-Abfrage noch in den
  Kasten des nächsten schreiben (`alerts.js`, die Abfrage steht jetzt
  vor dem Befüllen). Nicht behoben, als bekannter Stand: Ein Bau nach
  `app`, während Streamwerk läuft und sich nur Seiten geändert haben,
  tauscht die Seiten unter dem laufenden Programm.
- 2026-12-24 — **Übersicht und Reiter „Einstellungen", erste Fassung,
  gegen 01:26 nach der Rechneruhr.** `app.html`, `app.js`,
  `HubHost.cs` (DECISIONS, „Erste Fassung: Übersicht ohne
  Zuschauerzahl"). **Geprüft:** Bau mit 0 Warnungen, Test-Bau kopiert
  49 von 49 Seitendateien. Probe auf Port 5511: vier Reiter, keine
  Zuschauer-Kachel, Countdown von 1 Std 2 Min 3 Sek läuft und geht aus,
  eine Zeit von null gibt den Satz „Trag zuerst eine Zeit ein"; zwei
  große Alerts und ein kleiner erscheinen nacheinander und lassen sich
  einzeln überspringen. Einstellungsdatei bytegleich. **Nicht
  geprüft:** zwei Speicherungen zugleich und der Bau in die
  Repo-Wurzel (beides hätte Isors Dateien berührt) · in OBS · nichts
  davon liegt in `app`. **Beinahe-Fehler:** Ein Prüfaufruf von Claude
  hätte ein leeres Paket an die Einstellungs-Adresse der Probe
  geschickt und damit Isors Einstellungsdatei auf Standard gesetzt,
  denn die Probe teilt sich die Datei mit dem Hauptprogramm. Die
  Rechteprüfung der App hat den Aufruf abgelehnt, bevor etwas lief.
- 2026-12-24 — **Gesichert, gegen 01:40 nach der Rechneruhr.** Auf
  Isors Zuruf. Zwei Störungen eingetragen (`Kern/STOERUNGEN.md`:
  geschätzte Uhrzeiten, Prüfaufruf an die Probe), zwei Glossar-Zeilen
  nachgezogen (Fernsteuerung, Befehls-Eingang). Die Frage nach einer
  Wissensseite zur Lastmessung ist gestellt und unbeantwortet.
- 2026-12-24 — **Nacht-Test „Version 3.0" begonnen, gegen 01:40 nach
  der Rechneruhr.** Auftrag und Regeln in DECISIONS, „Test: über Nacht
  automatisch von Version 1.0 auf Version 3.0".
- 2026-12-24 — **Version 1.0 committet und abgelegt, gegen 01:43 nach
  der Rechneruhr.** Isor hat „Update V 0.0010" mit dem Etikett `v1.0`
  committet und gepusht. Daneben liegt `releases\v1.0` (Programm, 65
  Quelldateien, Kopie der Einstellungen).
- 2026-12-24 — **Erste Runde des Prüf-Teams auf Version 1.0.** Drei
  Agenten, nur gelesen: Produkt, Fehler, Aufbau und Tempo. Kein Fund
  als „schwer für den Stream" eingestuft. Kurzfassungen in
  `releases\NACHT-NOTIZEN.md` im Streamwerk-Repo.
- 2026-12-24 — **Sieben neue Twitch-Rechte, gegen 01:50 nach der
  Rechneruhr.** Entwickler-Vertrag neu gelesen, Stand unverändert.
  Isor hat die Anmeldung der Probe im Browser bestätigt (DECISIONS,
  „Sieben neue Twitch-Rechte"). Zwei Zeilen in `LEITPLANKEN.md`.
- 2026-12-24 — **Version 3.0, Zentrale, gegen 02:15 nach der
  Rechneruhr.** Neu im Streamwerk-Repo: `JsonStore.cs` (eine Probe
  schreibt eigene Dateien), `HubStage.cs` (Bühne), `HubDeck.cs` (Deck
  und Abläufe), `HubTwitch.cs` (Chat, Titel, Marker, Clip, Abstimmung,
  Vorhersage, Kanalpunkte), `Hotkey.cs`; stark geändert:
  `OverlayClients.cs` (Themen), `HubCommands.cs` (Katalog),
  `TwitchEvents.cs` (21 Themen, Doppel-Schutz, Umzug ohne Lücke),
  `ObsRemote.cs` (Werte von OBS), `MainWindow.cs` (Tastenkürzel).
  Entscheidungen in DECISIONS, „Version 3.0: Aufbau und Umfang".
  **Geprüft** auf Port 5511: Bau mit 0 Warnungen · 55 Befehle im
  Katalog · Bühne im Alert-Blatt (Bauchbinde, Laufschrift, Zähler, Uhr,
  Rad mit Gewinner, Konfetti) · Werte von OBS gelesen · Twitch nahm
  alle 21 Themen an · drei Chat-Testzeilen gesendet und gelesen,
  `!bugs` antwortet mit dem Zählerstand · Schreiben aus gibt
  „chat-write-off" · Marker und Clip offline geben „not-live" ·
  Tastenkürzel Strg+Alt+F24 löst die Taste aus, ein blanker Buchstabe
  wird abgelehnt · Ablauf bis zum Ende mit Warten auf den Countdown,
  zweiter Start abgelehnt, Abbruch am abgelehnten Schritt.
  **Nicht geprüft:** Titel setzen, Abstimmung, Vorhersage, Kanalpunkte
  (bräuchten echte Aktionen auf dem Kanal) · Mikrofon und Aufnahme
  umschalten (die Probe darf OBS nicht steuern) · Ordner öffnen ·
  Töne des Soundboards · alles in OBS · nichts davon liegt in `app`.
- 2026-12-24 — **Stillstand von 02:31 bis 09:43 nach der Rechneruhr.**
  Sieben Stunden des Nacht-Auftrags fehlen (`Kern/STOERUNGEN.md`,
  „Nacht-Auftrag stand sieben Stunden still").
- 2026-12-24 — **Version 3.0, Fenster, gegen 09:45 nach der
  Rechneruhr** (geschrieben vor dem Stillstand, geprüft danach). Das
  Fenster ist neu: `overlay/app.html` und Module unter `overlay/app/`
  (`core.js`, `health.js`, `main.js`, `palette.js`, neun Seiten).
  `overlay/app.js` und `overlay/app.css` sind entfernt, sie stehen im
  Etikett `v1.0`. Dazu `demo.js` und `demo.meta.js` (erfundene Daten
  für Fotos). **Geprüft:** alle neun Seiten laden ohne Skriptfehler ·
  gegen die Probe gespeichert: neue Deck-Taste, Zähler,
  Laufschrift-Zeile, Chat-Befehl, Ablauf mit Schritt, Alert-Regel ·
  die Probe schrieb nur `*.5511.local.json`, `settings.local.json`
  blieb bytegleich · 18 Fotos mit erfundenen Daten. **Gefunden und
  behoben:** Eine neue Taste bekam die Kennung einer bestehenden, die
  Zentrale benannte darauf alle folgenden um (`HubDeck.cs`,
  `HubStage.cs`). **Nicht geprüft:** im eingebauten Fenster des
  Programms (nur im Browser der Session) · Tastenkürzel aufnehmen per
  echter Tastatur · mit schmalem Fenster bedient.
- 2026-12-24 — **`releases\v3.0` gebaut, gegen 09:47 nach der
  Rechneruhr.** Veröffentlichter Bau samt `overlay\app`. **Geprüft:**
  einmal auf Port 5511 gestartet, meldet Version 3.0 und 55 Befehle,
  liefert Seite, Module und Stilblatt aus, danach beendet. **Nicht
  geprüft:** Start auf dem Hauptport.
- 2026-12-24 — **Prüfrunde 2 und ihre Korrekturen, 09:47 bis 09:57
  nach der Rechneruhr.** Vier Agenten, nur lesend: Design,
  Fehler in der Zentrale, Fehler im Fenster, Regeln. Jeder Fund wurde
  vor dem Beheben am Original nachgelesen. **Gefunden und behoben:**
  ein Chat-Wort konnte über einen Ablauf OBS steuern (`HubDeck.cs`) ·
  der Editor der Bühne setzte Zählerstände und Sichtbarkeit zurück
  (`HubStage.cs`, `app/core.js`) · eine Abstimmung überschrieb eine
  laufende Vorhersage (`HubTwitch.cs`, je ein eigener Zustand) ·
  abgelehnte Twitch-Themen wurden nach einem Umzug nicht mehr neu
  angefragt (`TwitchEvents.cs`) · eine Probe hätte neben der echten
  Zentrale in den Chat geantwortet · „Belohnung verknüpfen" verschwand
  beim Speichern · Sternenregen zeigte ein Siebtel der Sterne · ein
  doppelter Stilname malte Balken auf drei Seiten · Statusleiste
  schnitt „LIVE" ab · Tasten zeigen, was gerade an ist · stummes
  Mikrofon steht groß auf dem Kontrollpult · zwei neue Dateimuster in
  `.gitignore` (`*.local.json.draft`, `*.local.json.broken`).
  **Geprüft** auf Port 5511: Bau mit 0 Warnungen · alle neun Seiten
  ohne Skriptfehler · Laufschrift bleibt an, Zähler bleibt bei 5, wenn
  der Editor mit altem Stand speichert · zwei Chat-Testzeilen: Ablauf
  mit OBS-Schritt aus dem Chat abgelehnt („read-only"), Ablauf ohne
  OBS läuft · 18 Fotos neu · `releases\v3.0` neu gebaut und einmal
  gestartet · `settings.local.json` bytegleich zur Sicherung.
  **Nicht geprüft:** Abstimmung neben Vorhersage und der Umzug der
  Twitch-Leitung (nur gelesen, nicht ausgelöst) · alles aus dem
  Eintrag „Version 3.0, Zentrale" bleibt ungeprüft.
  **Nicht behoben:** Tasten verlieren nach einem Klick auf der Bühne
  den Tastatur-Fokus · Löschen kurz nach einer Meldung der Zentrale
  kann ins Leere gehen · „Zeigen" binnen einer halben Sekunde nach dem
  Tippen nimmt den alten Text · Ordner-Knöpfe fragen nur live nach.
  Chat-Testzeilen dieser Session insgesamt: 5. Die Probe-Dateien
  liegen im Scratchpad der Session, nicht mehr im Repo.
- 2026-12-24 — **Zwei offene Fragen von Isor beantwortet.**
  „Streamwerk beenden" funktioniert, die Meldung von oben („Isors
  Meldung: ‚Streamwerk beenden' ging nicht") ist damit erledigt; Isor
  sagt, er habe das schon früher gemeldet. Eine Knowledge-Seite zur
  Last-Messung in OBS: vorerst nicht. Offen bleibt sein Blick auf den
  Wortlaut von „Bot ohne Spam" (`LEITPLANKEN.md`). Isor meldet
  außerdem, dass ihn der Umfang von Version 3.0 überwältigt: Er weiß
  nicht mehr, was was ist.
- 2026-12-24 — **Version 3.5: Fenster umgebaut, 10:05 bis 10:50 nach
  der Rechneruhr.** Auftrag von Isor nach seinem ersten Blick auf 3.0:
  schöner, übersichtlicher, leichter, nichts soll überfordern. Die
  Entscheidungen dazu stehen in `DECISIONS.md` („Version 3.5:
  Bedienung und Aussehen"). **Gebaut**, alles im Fenster
  (`overlay\app`): Karten ohne Rahmen, Rahmen nur noch für einen
  Zustand · drei Knopf-Stufen · Karten, die zugeklappt eine Zeile
  zeigen (`fold` in `app/core.js`) · Kontrollpult neu, mit „Deine
  Tasten", Countdown und „Gerade im Bild" · Bühne als sechs
  Zuklapp-Karten · „Chat & Twitch" in „Jetzt" und „Einrichten"
  geteilt · Check zeigt nur noch, wo man schauen muss · Seitenleiste
  mit „Mehr" · „Bauchbinde" heißt „Textschild" · „Streamwerk beenden",
  Adressen und Ordner stehen unter Einstellungen · Version meldet 3.5.
  **Dabei gefunden und behoben:** Der Knopf „Mikro stumm" oben im
  Fenster tat in 3.0 nichts (ein Name in `app/main.js` war doppelt
  vergeben).
- 2026-12-24 — **Version 3.5, Prüfrunde 1 und ihre Korrekturen, 10:35
  bis 10:50 nach der Rechneruhr.** Vier Agenten, nur lesend: Design,
  Fehler im Fenster, Fehler in der Zentrale, Regeln. Design-Urteil:
  „ruhig und klar" 6 von 10, „fertiges Produkt" 5 von 10 (vor dem
  Umbau 4 und 6,5). Jeder Fund wurde vor dem Beheben am Original
  nachgelesen. **Gefunden und behoben, Fenster:** das Wort „null" auf
  Check und Kontrollpult (neue Funktion `fill` in `app/core.js`, auf
  allen Seiten eingesetzt) · „Alles bereit", obwohl OBS nicht
  verbunden war · „Im Stream ausblenden" bei der Abstimmung blendete
  die Vorhersage aus · jede Chatzeile baute die Karten auf „Jetzt" neu
  und konnte einen Klick schlucken · die Leiste oben wurde alle halbe
  Sekunde neu gebaut, ein Klick auf „Mikro stumm" ging dabei verloren
  · eine gesendete Chatzeile blieb im Feld · ein Chat-Befehl
  verschwand, wenn sein Wort beim Tippen kurz leer war (das Speichern
  wartet jetzt und sagt warum) · die Marker-Notiz wurde ein zweites
  Mal mitgeschickt · Tasten doppelt auf dem Kontrollpult · Rohwörter
  wie „confetti" in Listen. **Gefunden und behoben, Zentrale:** ein
  Aussetzer von Twitch beim Start führte zu einer unnötigen neuen
  Anmeldung (`TwitchAuth.cs`) · ein Tagesziel verlor seinen Haken,
  wenn man seinen Text korrigierte (`HubStage.cs`) · eine verspätete
  Meldung holte eine beendete Abstimmung zurück (`HubTwitch.cs`) · der
  Gewinner des Zufallsrads ging bei jedem Speichern verloren.
  **Gefunden und behoben, Regeln:** eine Kanalpunkte-Belohnung konnte
  eine Zeile in den Chat schreiben, jetzt lehnt die Zentrale das ab ·
  ein Ablauf konnte 20 Chatzeilen senden, jetzt höchstens 3 · die
  Befehlssuche öffnete Ordner ohne Rückfrage, auch live · eine Probe
  mit `--watch` ohne Nebenport galt für den Chat nicht als Probe · die
  Beispiel-Streams zeigten Namen an den Marken. **Geprüft:** Bau mit 0
  Warnungen · kurze Probe auf Port 5511 ohne Tastenkürzel: alle neun
  Seiten ohne Skriptfehler und ohne „null", Countdown in der Leiste
  läuft im selben Knoten weiter, Schalter auf der Bühne erscheinen und
  verschwinden mit dem Inhalt, ein Chat-Befehl ohne Wort wird nicht
  gespeichert und danach mit Wort gespeichert und wieder gelöscht ·
  alle neun Seiten mit Beispieldaten ohne Skriptfehler · 23 Fotos neu.
  **Nicht geprüft:** Kanalpunkte, Abstimmung, Vorhersage, Titel
  setzen, Anmeldung bei gestörtem Netz (alles nur gelesen, nichts
  ausgelöst) · 3.5 im eigenen Programmfenster und auf dem Hauptport ·
  alles in OBS. **Nicht behoben, bekannt:** ein fehlgeschlagenes
  Speichern der Anmeldung kann sie in einem seltenen Fall kosten ·
  eine gelöschte Zähler-Kennung kann im selben Speichern neu vergeben
  werden. **Von Claude entschieden, Isor sieht es noch an:** Eine
  Belohnung schreibt nie in den Chat. Das ist die strenge Lesart von
  „Bot ohne Spam".
- 2026-12-24 — **Version 3.5, Prüfrunde 2 und ihre Korrekturen, 10:51
  bis 10:56 nach der Rechneruhr.** Wieder vier Agenten, nur lesend.
  Design-Urteil: „ruhig und klar" 7 von 10, „fertiges Produkt" 6 von
  10. Zentrale: kein schwerer und kein mittlerer Fund. **Gefunden und
  behoben, Regeln:** Das Ausschalten des Schreibens hielt wartende
  Zeilen nicht auf (`HubTwitch.cs`, wird nach dem Warten noch einmal
  gefragt) · ein Chat-Wort konnte über einen Ablauf bis zu vier Zeilen
  auslösen, jetzt lehnt die Zentrale einen Ablauf mit Chatzeile für
  Chat und Kanalpunkte ab · die Antwort einer Regel kam auch, wenn ihr
  Befehl abgelehnt wurde · die Rückfrage vor dem Öffnen eines Ordners
  konnte sich mit derselben Eingabetaste selbst bestätigen
  (`app/palette.js`) und gilt jetzt auch, wenn OBS sendet oder
  aufnimmt. **Gefunden und behoben, Fenster:** die Liste der Abläufe
  blieb auf „läuft" stehen · ein Chat-Wort, das die Zentrale verwirft
  („!rad", nur Satzzeichen), wurde als gespeichert gemeldet · zwei
  neue Belohnungen mit gleichem Namen sperrten das Speichern · auch
  „Einrichten" wurde bei jeder Chatzeile neu gebaut. **Gefunden und
  behoben, Zentrale (Kleinigkeiten):** eine Probe auf dem Hauptport
  schrieb ihr erzwungenes „Schreiben aus" in die echte Datei · ein vom
  Rad genommener eigener Eintrag kam beim Speichern zurück · eine
  unlesbare Stream-Datei leerte die ganze Liste · ein gesperrtes
  Protokoll konnte eine Schleife beenden (`HubLog.cs`). **Design, 14
  von 15 Punkten umgesetzt:** unter anderem kürzere Sätze auf
  „Einrichten" und im Check, nur noch ein goldener Knopf je Ansicht,
  „min" und „Strg" einheitlich, Kanalpunkte ohne Knöpfe, wenn der
  Kanal keine hat. Nicht umgesetzt: die halb sichtbare letzte Zeile in
  der Befehlssuche bleibt, sie zeigt, dass die Liste weitergeht.
  **Geprüft:** Bau mit 0 Warnungen · Probe auf Port 5511: neun Seiten
  ohne Skriptfehler, ein Tagesziel behält seinen Haken, wenn sein Text
  korrigiert wird · mit Beispieldaten: Eingabetaste in der
  Befehlssuche öffnet die Rückfrage und bestätigt sie nicht, „!rad"
  als Wort wird mit Begründung nicht gespeichert, „Einrichten" tauscht
  seine Knöpfe ohne Änderung nicht aus · 23 Fotos neu. **Nicht
  geprüft:** die Chat-Sperren selbst (keine Chatzeile gesendet, nur
  gelesen) · alles aus dem Eintrag zu Runde 1 bleibt ungeprüft. **Von
  Claude entschieden, Isor sieht es noch an:** Ein Ablauf, den ein
  Chat-Wort oder eine Belohnung startet, schreibt nicht in den Chat.
  Ein Ablauf auf Isors eigenen Tastendruck darf es, mit höchstens drei
  Zeilen. Offen für Isor bleibt außerdem: Zuschauer können, wenn er es
  selbst so einrichtet, Titel, Abstimmung oder Vorhersage auslösen.
- 2026-12-24 — **Version 3.5, Prüfrunde 3 und ihre Korrekturen, 10:58
  bis 11:05 nach der Rechneruhr.** Drei Agenten, nur lesend: Design,
  Fehler im Fenster, Zentrale samt Regeln. Design-Urteil: „ruhig und
  klar" 7 von 10, „fertiges Produkt" 7 von 10. Kein schwerer Fund.
  **Gefunden und behoben:** eine Chat-Regel mit dem Befehl „Zeile in
  den Chat schreiben" und einer Antwort schrieb zwei Zeilen
  (`HubTwitch.cs`) · das Ausschalten des Schreibens kam nicht an,
  solange eine unfertige Regel das Speichern zurückhielt
  (`app/pages/twitch.js`, das Ausschalten geht jetzt sofort einzeln
  raus) · „Einrichten" konnte nach einer Korrektur der Zentrale an
  einer alten Kopie hängen, Getipptes ging dann verloren · nach einem
  fehlgeschlagenen Speichern nahm die nächste Meldung der Zentrale die
  Eingabe weg (`app/core.js`) · die Befehlsliste wurde nur einmal
  geholt, jetzt nach jedem Wiederverbinden. **Design:** die Seite
  Alerts ist jetzt eine einzige Liste, jedes Ereignis hat seine
  Einstellungen und sein eigenes „Testen" · ein laufender Countdown
  bietet zuerst +1 und −1 an, der Neustart ist ein stiller Knopf · im
  schmalen Fenster steht unter jedem Zeichen der Seitenleiste das Wort
  · Kurzformen wie „Tode +1" statt „Zähler ändern · Tode, 1" · die
  OBS-Adressen zeigen nur noch Namen und „Kopieren". **Geprüft, mit
  sechs Chat-Testzeilen auf der Probe** (Schreiben dort von Hand
  eingeschaltet, danach alles zurückgestellt): ein Chat-Wort, das
  einen Ablauf mit Chatzeile starten will, wird abgelehnt („read-only")
  und bekommt keine Antwort, der Zähler im Ablauf blieb stehen · eine
  Regel mit Zähler und Antwort schreibt genau eine Zeile · eine Regel
  mit dem Chat-Befehl und einer Antwort schreibt genau eine Zeile ·
  drei Zeilen auf einmal, dann Schreiben aus: eine ging raus, zwei
  wurden verworfen („chat-write-off"). Chat-Testzeilen dieser Session
  insgesamt: 11. **Außerdem geprüft:** Bau mit 0 Warnungen · neun
  Seiten mit Beispieldaten ohne Skriptfehler · 29 Fotos, sechs davon
  neu vom schmalen Fenster · `releases\v3.5` um 11:05 mit diesem Stand
  neu gebaut, noch nicht gestartet. **Nicht geprüft:** Kanalpunkte
  (bräuchte eine echte Einlösung) · der Test-Knopf je Zeile auf der
  Alerts-Seite nur mit Beispieldaten, nicht gegen ein Overlay in OBS.
- 2026-12-24 — **Version 3.5, Prüfrunde 4 und ihre Korrekturen, 11:05
  bis 11:08 nach der Rechneruhr.** Zwei Agenten, nur lesend: Design
  mit 29 Fotos (sechs neu vom schmalen Fenster), dazu Fehler und
  Regeln in einem. Design-Urteil: „ruhig und klar" 8 von 10, „fertiges
  Produkt" 7 von 10, auf die Frage „heute Abend senden?" ein Ja. Kein
  schwerer Fehler. **Gefunden und behoben:** „Einstellungen" war in
  der schmalen Seitenleiste abgeschnitten · im schmalen Fenster rutschte
  die OBS-Karte über „Du bist live" · Kontrollpult meldete „Prozessor
  hoch", der Check nicht (`app/health.js`, jetzt dieselbe Grenze) ·
  „Kein Overlay verbunden" sagt jetzt, was zu tun ist, und hat einen
  Knopf zu den Adressen · ein Ablauf mit Chatzeile, den ein Zuschauer
  starten soll, tat still nichts: das Fenster warnt jetzt schon beim
  Auswählen · „Tode +0" stand da, wo die Zentrale 1 zählt · ein
  fehlgeschlagenes Speichern wird neu versucht, sobald die Zentrale
  sich meldet · die Rückfrage vor „Ordner öffnen" kommt jetzt immer,
  außer OBS meldet sicher, dass es weder sendet noch aufnimmt.
  **Nicht umgesetzt:** das Wort „Hören" neben jedem „Testen" auf der
  Alerts-Seite (wären wieder zwanzig Knöpfe mit Wort, das Zeichen hat
  einen Hinweistext). **Geprüft:** Bau mit 0 Warnungen · neun Seiten
  mit Beispieldaten ohne Skriptfehler · der Hinweis erscheint beim
  Ablauf mit Chatzeile und nicht beim anderen · 29 Fotos neu ·
  `releases\v3.5` gegen 11:08 neu gebaut. **Nicht geprüft:** dieser
  Stand lief noch nicht als Probe.
- 2026-12-24 — **Version 3.5, Prüfrunde 5 und ihre Korrekturen, 11:10
  bis 11:14 nach der Rechneruhr.** Drei Agenten, nur lesend, diesmal
  auf Stellen, die bisher keiner ganz gelesen hatte: die übrigen
  Dateien der Zentrale (OBS-Leitung, Twitch-Ereignisse, Seiten-
  Verbindungen, Start und Ende), die Overlay-Seiten in OBS, und ein
  Durchgang durch 14 Handgriffe eines Stream-Abends. Kein schwerer
  Fehler in Zentrale und Overlays. Der Durchgang fand fünf Stellen,
  an denen Isor live wahrscheinlich hängen geblieben wäre.
  **Gefunden und behoben, Handgriffe:** „Alles bereit, du kannst live
  gehen" stand da, obwohl das Mikrofon stumm, kein Overlay verbunden
  oder die Alert-Leitung nicht aufgebaut war (`app/health.js`, alle
  drei sind jetzt auch vor dem Stream ein Hinweis) · die leuchtende
  Taste „Bin gleich zurück" nahm das Textschild beim zweiten Druck
  nicht wieder weg (`HubStage.cs`, eine Taste oder ein Tastenkürzel
  schaltet ihr Schild jetzt um) · „Alles ausblenden" ließ Abstimmung
  und Vorhersage stehen (`HubStage.cs`, `HubTwitch.cs`) · „Alert
  überspringen" rutschte bei vielen Einblendungen unter den
  Fensterrand, steht jetzt fest im Kopf der Karte · ein Zähler, der
  nicht im Bild ist, gab keinen Beleg für den Tastendruck: der Stand
  steht jetzt auf der Taste · eine neue Taste kam nie aufs
  Kontrollpult: es zeigt jetzt die ersten 12 statt 8, das Deck sagt
  das · „Chat & Twitch" öffnet immer mit „Jetzt" · der Knopf
  „Adressen" im Check öffnet die Karte gleich mit · steht die Szene
  „Ende" im Bild, erinnert das Kontrollpult daran, den Stream in OBS
  zu stoppen · die Mikrofon-Warnung wartet nicht mehr auf Twitchs
  verspätetes „live", es reicht, dass OBS sendet. **Gefunden und
  behoben, Zentrale:** das Verbinden zu Twitchs Ereignisleitung hatte
  keine Zeitgrenze und konnte für immer hängen (`TwitchEvents.cs`, 15
  Sekunden) · ein fehlgeschlagenes Speichern der Anmeldung konnte sie
  Stunden später kosten (`TwitchAuth.cs`, der Fund stand seit Runde 1
  offen) · eine langsame Antwort von OBS riss die ganze OBS-Leitung
  ab (`ObsRemote.cs`) · ein von Twitch entzogenes Thema wurde nur
  protokolliert, jetzt zeigt der Check es als fehlend. **Gefunden und
  behoben, Overlays:** ein langer Name in der unteren Laufzeile lief
  aus dem Rahmen (`hud.css`, `quests.js`, die Bits stehen jetzt vor
  dem Namen) · mehr als vier Zähler liefen unter das Rad (`stage.css`)
  · der Ladebalken behielt nach dem Löschen eine Restbreite
  (`scene.html`) · Funken nach einem ausgeblendeten Rad (`stage.js`).
  **Geprüft** auf Port 5511: Bau mit 0 Warnungen · neun Seiten ohne
  Skriptfehler · Textschild-Taste: erster Druck zeigt, zweiter nimmt
  weg · Zähler-Taste zeigt 0, nach dem Druck 1 · „Alles ausblenden"
  nimmt Laufschrift und Schild weg · mit Beispieldaten: 12 Tasten,
  „Was tun?" führt zum Check, „Adressen" öffnet die Karte · 29 Fotos
  neu, das Overlay-Bild zeigt die neue Laufzeile · `releases\v3.5`
  gegen 11:14 neu gebaut. **Nicht geprüft:** „Alles ausblenden" mit
  einer echten Abstimmung · die Zeitgrenze der Ereignisleitung und das
  Speichern der Anmeldung (nur gelesen) · die Overlay-Änderungen in
  OBS selbst. **Nicht behoben, bewusst:** bleibt die Zentrale stehen,
  bleiben Schild und Abstimmung im Bild, bis sie wieder läuft · die
  Balken der Abstimmung springen statt zu gleiten · langer Zusatztext
  im kleinen Alert. **Für Isor zum Nachsehen in OBS:** Spielt der Ton
  eines Alerts doppelt, ist an zwei Browser-Quellen der Ton an (Fund
  des Prüfers, in OBS nicht nachgesehen).
- 2026-12-24 — **Version 3.5, Prüfrunde 6 und ihre Korrekturen, 11:15
  bis 11:20 nach der Rechneruhr.** Zwei Agenten, nur lesend: Design
  mit den neuen Fotos, dazu Fehler und Regeln für alles, was Runde 5
  geändert hat. Design-Urteil: „ruhig und klar" 7 von 10 (einen Punkt
  weniger, wegen der zwölf Tasten), „fertiges Produkt" 8 von 10,
  „heute senden?" ja. Kein schwerer Fehler. **Gefunden und behoben:**
  zwölf Tasten machten das Kontrollpult schwer: sie sind jetzt
  niedriger und passen wieder ins Fenster, im schmalen Fenster stehen
  acht · das Kontrollpult sagt offline, dass man in OBS live geht ·
  „Marker" und „Clip" sind offline grau · die Werte der OBS-Karte
  enden in einer Linie · die Korrektur der Laufzeile aus Runde 5
  wirkte nicht, lange Namen liefen weiter aus dem Rahmen (`hud.css`) ·
  die zweite Zähler-Zeile aus Runde 5 lag unter der Abstimmung
  (`stage.js`, die Abstimmung rückt jetzt nach unten) · eine langsame
  OBS-Antwort beim Neuladen einer Quelle riss weiter die Leitung ab
  (`ObsRemote.cs`, zwei weitere Stellen) · ein entzogenes Twitch-Thema
  konnte von einer laufenden Nachfrage wieder als „da" überschrieben
  werden (`TwitchEvents.cs`) · der Drei-Sekunden-Abstand zwischen
  Chatzeilen zählt jetzt ab dem Versuch, nicht erst ab der Antwort.
  **Geprüft:** Bau mit 0 Warnungen · im Overlay-Bild bei 1920 × 1080
  nachgestellt: zwei Namen mit je 25 Zeichen enden mit Punkten im
  Rahmen, fünf Zähler stehen in zwei Zeilen, die Abstimmung beginnt
  darunter und das Rad wird nicht berührt · 29 Fotos neu ·
  `releases\v3.5` um 11:19 neu gebaut. **Nicht geprüft:** dieser Stand
  lief nicht als Probe · die Overlays in OBS selbst.
- 2026-12-24 — **Version 3.5, Prüfrunde 7 und ihre Korrekturen, 11:21
  bis 11:27 nach der Rechneruhr.** Zwei Agenten, nur lesend, mit zwei
  neuen Blickwinkeln: ein Lektor für alle deutschen Texte im Fenster
  und ein Vergleich mit Version 1.0 (was OBS lädt, Dateien auf der
  Platte, Anmeldung, Start). **Vergleich mit 1.0:** kein schwerer
  Fund. Alle Adressen der Overlays, die Leitung zu den Seiten, die
  alten Befehle und die Dateien von 1.0 sind verträglich, 1.0 liest
  seine Dateien auch nach einem Lauf von 3.5. Ein mittlerer Fund:
  Seiten der gebauten Fassung luden sich in OBS nie neu, nach einem
  Wechsel der Version zeigte OBS also weiter die alten Seiten.
  **Behoben:** eine Seite lädt sich jetzt selbst neu, sobald eine
  andere Version antwortet als die, von der sie kam (`live.js`). Das
  gilt erst für Seiten aus 3.5. **Folge für heute:** Die Seiten, die
  jetzt in OBS stehen, kommen aus 3.0 und laden sich beim Wechsel auf
  3.5 nicht von selbst neu. Nach dem Start von 3.5 also einmal OBS
  neu starten oder die Browser-Quellen aktualisieren. **Lektor:** 31
  Punkte, die echten Fehler alle behoben: doppelte Klammern an
  Feldern der Befehlssuche · falsche Versprechen („der nächste
  Messpunkt kommt gleich" bei alten Streams, „!rad" ohne den Hinweis,
  dass der Chat mitmachen dürfen muss, „Der Look bleibt" beim
  Zurücksetzen) · „Zentrale" heißt im Fenster jetzt überall
  „Streamwerk" · „Mikro" heißt überall „Mikrofon" · Tastennamen auf
  Deutsch (Umschalt, Leertaste, Bild auf) · „Strg+K" einheitlich ·
  „Nebenport", „Layout", „Soundboard" ersetzt · lange Sätze geteilt.
  Bewusst gelassen: „Bug gefixt" und „Rad drehen" auf den Tasten,
  „Höchstwert", „Neu: 5 min" (kein Platz für mehr), der Satz über die
  12 Tasten (kam aus der Design-Runde). **Geprüft:** Bau mit 0
  Warnungen · Probe auf 5511: neun Seiten ohne Skriptfehler · das
  Neuladen bei anderer Version mit Attrappen im Browser durchgespielt
  (gleiche Version: kein Neuladen, 3.5 gegen 1.0, 1.0 gegen 3.5 und
  3.5 gegen 3.0: je ein Neuladen) · 29 Fotos neu, zwei angesehen ·
  `releases\v3.5` um 11:26 neu gebaut. **Nicht geprüft:** das Neuladen
  mit zwei echten Fassungen und in OBS.
- 2026-12-24 — **Version 3.5, Prüfrunde 8 und ihre Korrekturen, 11:27
  bis 11:32 nach der Rechneruhr.** Zwei Agenten, nur lesend: Design
  mit den neuen Fotos, dazu Fehler in den Änderungen der Runden 6 und
  7 und in Dateien, die noch keine Runde gelesen hatte (Alert-Schlange
  im Overlay, vier Fensterseiten, `OverlayClients.cs`,
  `StreamRecorder.cs`). Design-Urteil: „ruhig und klar" 8 von 10,
  „fertiges Produkt" 8 von 10, „heute senden?" ja. Kein schwerer und
  kein mittlerer Fehler, die ungelesenen Dateien sind ohne Fund.
  **Behoben:** die Tasten „Marker setzen" und „Clip erstellen" sahen
  offline bereit aus: sie sind jetzt blasser und tragen „nur live",
  bleiben aber klickbar, weil Twitch einen Start spät meldet ·
  „Taste löschen" fragt jetzt nach · während ein Countdown läuft, ist
  „Neu: 5 min" weg (ein falscher Klick hätte ihn neu gestartet) · ein
  laufender Ablauf zeigt ein Schild „läuft" statt eines grauen Knopfs ·
  die kurze Alert-Liste zeigt nur noch „Testen", der Knopf zum
  Probehören kommt mit „Mehr Spalten" · der Satz „Live gehst du in
  OBS" ist heller · im schmalen Fenster fällt bei den Streams die
  Spalte „Zeit" weg · ein Haken an einem Tagesziel wartet, bis eine
  geänderte Reihenfolge gespeichert ist · die Abstimmung gleitet statt
  zu springen · ein kurzer Name in der Laufzeile wird nicht mehr
  wegen eines langen daneben gekürzt. **Geprüft:** Probe auf 5511:
  neun Seiten ohne Skriptfehler, die Frage vor dem Löschen erscheint
  und „Abbrechen" lässt die Taste stehen · 29 Fotos neu, zwei
  angesehen · `releases\v3.5` um 11:32 neu gebaut. **Nicht geprüft:**
  die blassen Tasten mit echten Daten (die Probe hat keine solche
  Taste, nur die Beispieldaten) · die Overlay-Änderungen in OBS.
- 2026-12-24 — **Version 3.5, Prüfrunde 9 und ihre Korrekturen, 11:33
  bis 11:37 nach der Rechneruhr.** Zwei Agenten, nur lesend: der Abend
  in 13 Schritten (vor dem Stream, live gehen, währenddessen, Ende),
  dazu die Stil-Regeln im Code über alle 45 geänderten Dateien.
  **Stil-Regeln:** keine Objekt-Initialisierer, nichts Geheimes, keine
  fremden Pakete oder Adressen, kein Zuschauername in Datei, Protokoll
  oder Browser-Speicher. Gefunden und behoben: zwei deutsche Wörter in
  Kommentaren, vier zu lange Kommentare, eine tote Funktion, zwei
  unbenutzte Importe. **Abend-Durchgang, behoben:** nennt OBS kein
  Mikrofon, hieß es trotzdem „Alles bereit": das ist jetzt eine
  Warnung · ein Spiel, das Twitch nicht kennt, bekam den Satz „Das
  gibt es gerade nicht": jetzt „Twitch kennt dieses Spiel nicht.
  Nichts wurde geändert." · zwischen „Stream starten" in OBS und der
  Meldung von Twitch stand „Offline": jetzt „OBS sendet", oben und im
  Kontrollpult · „Statistik aus" erschien in den ersten Minuten zu
  Unrecht · die OBS-Karte nennt jetzt auch zu späte Bilder und eine
  gestörte Verbindung zu Twitch, wie der Check · der Rat „Bitrate
  senken" ging im Stream gar nicht, er heißt jetzt abwarten und
  Downloads stoppen · „Alles ausblenden" steht immer da, auch bei
  einem Eintrag, stoppt einen Ton und beendet einen laufenden Ablauf ·
  der Test-Alert sagt, wo man schaut, wenn er nicht ankommt.
  **Bewusst gelassen:** eine Taste aus dem Spiel gibt keinen Ton als
  Beweis · nach „Titel senden" zeigt die Karte offline den neuen Titel
  nicht, und bei einem ungenauen Spielnamen nimmt Twitch den ersten
  Treffer, ohne dass das Fenster ihn nennt · kein Hinweis „Schild noch
  im Bild" nach einer Pause · die Zahl verlorener Bilder zählt seit
  Stream-Beginn, die Warnung bleibt also länger als das Problem.
  **Geprüft:** Bau mit 0 Warnungen · Probe auf 5511: neun Seiten ohne
  Skriptfehler, der Check nennt bei Isors OBS kein fehlendes Mikrofon,
  „Alles ausblenden" erscheint bei einem Eintrag und räumt ihn weg ·
  die gebaute Fassung `releases\v3.5` lief um 11:33 einmal als Probe
  (Version 3.5, 55 Befehle, alle Adressen antworten) · um 11:37 neu
  gebaut. **Nicht geprüft:** „OBS sendet" und die Statistik-Marke,
  weil dafür ein echter Stream laufen müsste · das Spiel, das Twitch
  nicht kennt (Titel setzen ist als Test nicht erlaubt).
- 2026-12-24 — **Version 3.5, Prüfrunde 10 und ihre Korrekturen, 11:38
  bis 11:42 nach der Rechneruhr.** Zwei Agenten, nur lesend: Design mit
  den neuen Fotos, dazu Fehler und Regeln in den Änderungen der Runden
  8 und 9. Design-Urteil: „ruhig und klar" 8 von 10, „fertiges
  Produkt" 8 von 10, „heute senden?" ja. Kein schwerer Fehler, keine
  Regel verletzt. **Behoben:** ein Tastenkürzel, das Windows nicht
  hergibt, sah auf dem Kontrollpult normal aus: es trägt jetzt wie im
  Deck eine orange Marke mit Raute · die Marke „Statistik aus" konnte
  nach der Korrektur aus Runde 9 praktisch nie erscheinen: sie hört
  jetzt auch auf die Meldung, dass die Statistik-Datei nicht
  geschrieben wird · „Taste löschen" löschte nach der Rückfrage
  nichts, wenn inzwischen gespeichert worden war (neue Taste anlegen
  und gleich löschen): die Taste wird jetzt an ihrem Platz im
  aktuellen Stand gesucht · „Alles ausblenden" beendet den Ton jetzt
  in der Zentrale, also auch über eine Taste oder die Befehlssuche ·
  antwortet Twitch bei der Spielsuche gar nicht, heißt es „Twitch ist
  nicht erreichbar" statt „kennt dieses Spiel nicht" · die Zahl der
  Follower in der Laufzeile wird nicht mehr wegen eines langen Namens
  gekürzt · „Abbrechen, Punkte zurück" ist leiser als „Gewonnen hat" ·
  „Ablauf läuft" heißt auf beiden Seiten gleich. **Bewusst gelassen:**
  ein laufender Ablauf endet nur über den Knopf „Alles ausblenden" im
  Fenster, nicht über die Taste (ein Ablauf darf selbst „Alles
  ausblenden" enthalten) · wer sein Mikrofon nur als Quelle in einer
  Szene hat, bekäme die Warnung dauerhaft (bei Isors OBS nicht der
  Fall). **Geprüft:** Bau mit 0 Warnungen · Probe auf 5511: Taste
  anlegen, sofort löschen, Rückfrage, die Taste ist weg (17, 18, 17),
  neun Seiten ohne Skriptfehler, 55 Befehle · 29 Fotos neu ·
  `releases\v3.5` um 11:42 neu gebaut. **Nicht geprüft:** die orange
  Marke am Kürzel mit echten Daten (nur Beispieldaten) · der Ton-Stopp
  bei „Alles ausblenden" mit einem echten Ton im Overlay.
- 2026-12-24 — **Version 3.5, Prüfrunde 11 und ihre Korrekturen, 11:43
  bis 11:49 nach der Rechneruhr.** Zwei Agenten, nur lesend: eine Prüfung
  gegen Isors Klage vom Morgen („zu viel, ich weiß nicht mehr, was was
  ist") und eine Fehlersuche in den letzten Änderungen und in Dateien
  der Zentrale, die noch keine Runde gelesen hatte (`Hotkey.cs`,
  `JsonStore.cs`, `HubCommands.cs`, `HubSettings.cs`, `TwitchApi.cs`,
  `MainWindow.cs`). **Urteil zur Klage:** weitgehend beantwortet, die
  Seiten sind im Grundzustand ruhig, am schwersten ist „Alerts" (20
  Auswahlfelder, aber selten besucht). Kein schwerer Fehler.
  **Behoben:** „Mehr" in der Seitenleiste blieb nach einem Besuch für
  immer offen: jetzt nur, wenn Isor es selbst aufklappt · das
  Kontrollpult hat oben einen Satz, wofür es da ist, „Deck" und
  „Alerts" haben klarere · „Befehl suchen" heißt „Suchen", weil
  „Befehl" im Fenster vier Dinge meinte · die Laufschrift nennt sich
  zugeklappt „Band oben" · Schließen fragte in den ersten Minuten
  eines Streams nicht nach, weil Twitch den Start spät meldet: jetzt
  zählt auch, dass OBS sendet · stürzt die Seite im Fenster ab, lädt
  das Fenster sie neu (höchstens fünfmal) · eine Datei, die beim Start
  kurz gesperrt ist, wird fünfmal gelesen statt sofort durch Vorgaben
  ersetzt · schlägt die genaue Spielsuche fehl, wird nicht mehr still
  der erste Treffer der unscharfen Suche gesetzt · wer live ein
  Tastenkürzel aufnimmt, wird gewarnt, dass ein vergebenes Kürzel
  dabei seine Taste auslöst. **Eigener Fehler in dieser Runde:** ein
  Zwischenstand der Laufzeile im Overlay machte den Trennstrich zu
  einem breiten Balken. Aufgefallen beim Ansehen im Bild, vor dem Bau,
  und zurückgenommen. Der Endstand ist in drei Fällen im Bild geprüft
  (normal, kurzer Name neben langem, zwei lange). **Geprüft:** Bau
  mit 0 Warnungen · Probe auf 5511: „Mehr" klappt nach dem Besuch
  wieder zu und bleibt nach eigenem Klick offen, neun Seiten ohne
  Skriptfehler · 29 Fotos neu · `releases\v3.5` um 11:49 neu gebaut.
  **Nicht geprüft:** die Rückfrage beim Schließen und das Neuladen
  nach einem Absturz (beides braucht einen echten Stream oder einen
  echten Absturz) · das mehrfache Lesen einer gesperrten Datei.
- 2026-12-24 — **Version 3.5 fertig gebaut, Chat in OBS nachgezogen,
  11:50 bis 11:58 nach der Rechneruhr.** Isor meldet den Schnitt: der
  Stream geht bald los. **Prüfrunde 12** (ein Agent, nur lesend, las
  die Änderungen aus Runde 11, die sich vor dem Stream nicht testen
  lassen): Rückfrage beim Schließen, Neuladen nach einem Absturz und
  das mehrfache Lesen einer Datei sind am Code schlüssig, kein
  Stillstand zwischen den Sperren. Ein Fund, der den Normalfall im
  Stream trifft: bei einem Follower-Namen ab 14 Zeichen wurde die
  Follower-Zahl daneben abgeschnitten. Nachgemessen und bestätigt.
  **Behoben:** die Laufzeile ist jetzt ein Raster, ein kurzer Text
  behält seine Breite, nur ein langer Name endet mit Punkten
  (`hud.css`). In 13 Fällen im Bild geprüft, auch auf der
  Szenen-Seite · ein zweiter Klick aufs X während des Beendens fragt
  nicht noch einmal. **Endbau:** `releases\v3.5` um 11:52, einmal als
  Probe auf 5511 gestartet: Version 3.5, 55 Befehle, alle
  Overlay-Adressen antworten, neun Fensterseiten ohne Skriptfehler.
  Probe beendet, der Seiten-Server für die Fotos beendet. **Chat in
  OBS, auf Isors Frage:** In der Szenensammlung „Streamwerk" fehlte
  die Chat-Quelle in Start, Pause und Ende ganz. Dazu war die Seite
  der Chat-Quelle 886 breit und die Szenen schnitten rechts 244 ab,
  lange Chat-Zeilen hätten also ihr Ende verloren. Isor wählte „per
  Skript" und schloss Streamwerk 3.0 und OBS. Den Platz des Chats in
  Dev und Zocken hatte er kurz davor selbst zurechtgerückt (770/875
  und 781/880), das blieb unangetastet. Geändert: Chat-Seite 642
  breit, kein Zuschnitt rechts · neue Quelle „Chat Szenen" (554 × 296,
  oben 42 abgeschnitten, nur geladen, solange eine ihrer Szenen
  gezeigt wird) in Start, Pause und Ende bei 1208/716, über der
  Szenen-Seite und unter den Alerts. Sicherung der Sammlung davor:
  `releases\obs-sicherung\szenen.vor-chat.local.json` im
  Streamwerk-Repo (von git ausgenommen). Das Skript lief zuerst auf
  einer Kopie: außer der Chat-Quelle und den fünf Szenen änderte sich
  nichts. **Nicht geprüft:** alles in OBS selbst, also ob der Chat in
  den drei Szenen erscheint und im Rahmen sitzt, und ob lange Zeilen
  jetzt umbrechen · Version 3.5 auf dem Hauptport und im eigenen
  Fenster.
- 2026-12-24 — **Fünf Weihnachts-Töne für die Alerts, mittags.** Auf
  Isors Wunsch kurz vor dem Stream. Per Skript selbst erzeugt, nichts
  heruntergeladen: Glockenspiel-Töne und Schlittenglocken aus
  Sinus-Schwingungen (`Weihnacht-Klingeln`, `-Glockenspiel`,
  `-Schlitten`, `-Jingle`, `-Stille-Nacht`, je 1,8 bis 5,4 s, WAV).
  Die zwei Melodien sind die ersten Takte von „Jingle Bells" (1857)
  und „Stille Nacht" (1818), beide gemeinfrei. Abgelegt in
  `overlay\assets\sounds` und im Ton-Ordner der laufenden 3.5. Die
  laufende 3.5 listet sie. **Geprüft:** nur gemessen (Pegel, sauberer
  Anfang und Schluss, die Melodie-Töne an der richtigen Stelle).
  **Nicht geprüft:** der Klang selbst. Claude kann nicht hören, Isor
  hört Probe. Die Zuordnung zu den Alerts wählt Isor im Fenster.
- 2026-12-24 — **Weihnachts-Töne, zweite Fassung, und zugewiesen,
  mittags.** Isor fand die ersten Töne nicht schön und bat um Töne,
  die zu den einzelnen Alerts passen. Neu erzeugt mit weichem
  Celesta-Klang (FM), einer großen Glocke, leisen Schlittenglocken,
  einem warmen Akkord darunter und einem Hall aus vielen leisen
  Echos. Sieben Töne, die fünf alten Namen sind überschrieben (die
  erste Fassung liegt nur noch im Arbeitsordner der Session), neu
  dazu `Weihnacht-Raid` (Anfang von „Deck the Halls") und
  `Weihnacht-Ziel` (Anfang von „Joy to the World", 1839). Auf Isors
  Zuruf im laufenden 3.5 zugewiesen, über die Einstell-Adresse des
  Fensters, nur die Ton-Felder geändert: Follower Klingeln · Abo
  Glockenspiel · Abo verlängert Stille Nacht · Abos verschenkt
  Jingle · Raid Raid · Ziel erreicht Ziel · Bits 1 und 100 Schlitten,
  1000 Glockenspiel, 2000 Jingle · „Ziel gestartet" bleibt stumm.
  Vorher standen dort für Abos verschenkt und Abo verlängert
  `Subscriber-Brave-Brave`, für Raid `Raid-Brave-Brave`, für Ziel
  erreicht `Donation-Brave-Brave`. **Nicht geprüft:** der Klang,
  Claude kann nicht hören.
- 2026-12-24 — **Weihnachts-Töne wieder abgewählt, kurz vor dem
  Stream.** Isors Urteil nach dem Anhören: unangenehm und teils zu
  hoch, bei mehreren Alerts hintereinander zu anstrengend. Auf seinen
  Zuruf wieder die gewohnten Töne zugewiesen: Follower
  `Follow-Brave-Brave` · Abo, Abo verlängert und Abos verschenkt
  `Subscriber-Brave-Brave` · Raid `Raid-Brave-Brave` · Ziel erreicht
  `Donation-Brave-Brave` · alle Bits-Stufen `Cheer-Brave-Brave` ·
  „Ziel gestartet" stumm. Eigener Fehler dabei: zuerst die
  Programm-Vorgabe eingesetzt, die „kein Ton" heißt. Dadurch waren
  für weniger als eine Minute alle Alerts stumm, vor dem Stream,
  gleich bemerkt und behoben. Die sieben Weihnachts-Dateien liegen
  noch im Ton-Ordner und in der Auswahl. **Offen:** ob Isor sie
  behalten will, und falls später neue Töne: tiefer, kürzer, ohne
  Melodie, und am Ohr geprüft statt nur gemessen.
- 2026-12-24 — **Alert-Lautstärke in OBS angeglichen, kurz vor dem
  Stream.** Isor hatte die Alerts in Zocken auf angenehm gestellt und
  bemerkt, dass Start, Pause und Ende nicht mitziehen. Grund: zwei
  OBS-Quellen mit je eigenem Regler (`Streamwerk Alerts` für Zocken
  und Dev, `Streamwerk Alerts Szene` für Start, Pause, Ende). Auf
  Isors Zuruf in OBS selbst gesetzt, über „Erweiterte
  Audioeigenschaften": `Streamwerk Alerts Szene` von −18,5 dB auf
  −41,0 dB, den Wert, den `Streamwerk Alerts` in dem Moment hatte.
  Sonst nichts geändert, der Haken „Nur aktive Quellen" steht wieder.
  **Merkposten:** Zwei Regler für dieselbe Sache laufen wieder
  auseinander, sobald Isor einen verstellt. Ob es bei zwei Quellen
  bleiben muss, ist nach dem Stream zu klären.
- 2026-12-24 — **OBS-Quelle umbenannt: `Streamwerk Alerts Szene`
  heißt jetzt `Alerts Szene`.** Der vorige Eintrag traf Isors Frage
  nicht ganz: Er suchte den Alert-Regler in Start, Pause und Ende im
  Audiomixer und fand ihn nicht, weil OBS den langen Namen zu
  „Stream... Szene" kürzte. Der Regler war in allen fünf Szenen da.
  Nach Rückfrage (Klickfeld) umbenannt, in OBS selbst. Der neue Name
  steht im Mixer ungekürzt. Im Streamwerk-Code hängt nichts an dem
  Namen (gesucht in cs, js, json, md). Ältere Einträge nennen die
  Quelle noch beim alten Namen.
- 2026-12-24 — **Erster eigener Stream: Start erkannt.** Um 12:56:13
  kam Twitchs Meldung „Stream läuft", die Aufzeichnung startete, der
  Takt ging auf 30 s (Protokoll von Version 3.5 aus `releases\v3.5`).
  Davor lief der Countdown über 600 s ab 12:54:37.
- 2026-12-24 — **Chat-Quellen in OBS: Kopfzeile nicht mehr per CSS
  ausgeblendet, im laufenden Stream.** Isors Meldung: Der Chat geht in
  OBS nicht ganz. Befund: Das eigene CSS der Quellen `Chat` und
  `Chat Szenen` blendete Twitchs Kopfzeile aus (40 px, an der Seite
  gemessen), und der Zuschnitt in den Szenen nahm oben zusätzlich
  42 px weg. Twitch füllt den Chat von oben, also fielen die ersten
  ein bis zwei Zeilen weg. Auf Isors Go (Klickfeld „Jetzt ändern") in
  beiden Quellen aus der zweiten CSS-Zeile `.stream-chat-header, `
  gestrichen, es bleibt `.chat-input { display: none !important; }`.
  Platz, Größe und Zuschnitt sind unverändert. Gesetzt über OBS'
  Fernsteuer-Anschluss mit einem Wegwerf-Skript, weil sich OBS'
  Knöpfe im Hintergrund nicht bedienen ließen. Der Stream lief weiter.
  Beleg: Bild der Quelle `Chat Szenen` aus OBS, die Kopfzeile steht
  wieder in den obersten 40 px. **Nicht geprüft:** die Quelle `Chat`
  in Zocken und Dev (außerhalb ihrer Szene liefert OBS ein leeres
  Bild).
- 2026-12-24 — **Chat in OBS bleibt leer: Twitchs Chat-Seite verbindet
  sich nicht.** Isors Testzeile nach der CSS-Änderung kam im Rahmen
  nicht an, das Bild der Quelle `Chat Szenen` zeigt Kopfzeile und eine
  leere Liste. Die CSS-Änderung war damit richtig, aber nicht die
  Hauptursache. Gegenprobe in Claudes eigenem Browser, unangemeldet:
  Dieselbe Adresse bleibt dauerhaft bei „Verbindung zum Chat" und
  zeigt keine Zeile, auch nach abgelehnter Cookie-Abfrage. Eine
  unangemeldete Lese-Verbindung zu Twitchs Chat-Server aus derselben
  Seite heraus klappte dagegen sofort (Antwort „Welcome, GLHF!"). Das
  Netz ist also frei, die Seite selbst baut die Verbindung nicht auf.
  OBS' Protokoll nennt zu den Chat-Quellen keinen Fehler. **Nicht
  geprüft:** die Statuszeile in OBS selbst, sie liegt im ausgeblendeten
  Eingabefeld. Der Schluss von Claudes Browser auf OBS ist eine
  Annahme. **Offen:** wie der Chat ins Bild kommt, Isors Entscheidung.
- 2026-12-24 — **Chat in OBS läuft: die Quellen zeigten auf den alten
  Kanalnamen.** Isors Frage, ob die Adresse der Quelle falsch ist, traf
  es: In `Chat` und `Chat Szenen` stand `isor_dev`, der Kanal heißt
  seit der Umbenennung `rosidev` (so ist auch Streamwerk angemeldet).
  Der Schluss im vorigen Eintrag war damit falsch: Die Seite verbindet
  sich unangemeldet sehr wohl, nur nicht mit einem Kanal, den es nicht
  mehr gibt. Claude hatte die Adresse zweimal gelesen und den Namen
  nicht gegen den Kanal gehalten. Auf Isors Ja im laufenden Stream
  geändert, wieder über OBS' Fernsteuer-Anschluss: Adresse in beiden
  Quellen auf `rosidev` · dazu eine CSS-Zeile, die die Rangliste der
  Geschenk-Abos unter der Kopfzeile ausblendet (71 px, sie hätte gut
  ein Viertel des Rahmens belegt; nur wirksam, wenn es die Rangliste
  gibt). Beleg: Bild der Quelle `Chat Szenen` und OBS-Vorschau der
  Szene Start, die Begrüßungszeile steht oben im Rahmen. **Nicht
  geprüft:** die Quelle `Chat` in Zocken und Dev · eine Zeile eines
  Zuschauers · lange Zeilen am rechten Rand. **Offen:** ob Isor die
  Rangliste im Rahmen haben will.
- 2026-12-24 — **Erster eigener Stream durchgelaufen: 10 h 34 min,
  Version 3.5, Weihnachtsversion.** Nach dem Stream aus den
  Protokollen gelesen, nichts geändert.
  *OBS* (`2026-12-24 12-11-39.txt`): Start 12:55:56, Stopp 23:30:28 ·
  2 284 282 Bilder ausgegeben · 1 082 verzögert durch Render-Verzug
  (0,0 %) · 1 759 vom Encoder ausgelassen (0,1 %) · keine Zeile zu
  Bildern, die das Netz verloren hat (OBS schreibt sie nach Claudes
  Kenntnis nur, wenn es welche gab).
  *Streamwerk* (`streamwerk.log`, Datei
  `2026-12-24_1255_319879920997.jsonl`): Start über Twitchs Meldung
  12:56:13 · 1 Startzeile, 1 261 Messpunkte, größter Abstand 30,6 s,
  also keine Lücke · Zuschauer 0 bis 4, im Schnitt 2,05 · Follower 62
  am Anfang und am Ende · stündliche Token-Prüfung elfmal „ok" (13:25
  bis 23:25) · Ende: Twitchs Meldung „offline" 23:30:46, „stream
  ended, file complete" 23:32:16, danach wieder Abfrage alle 300 s.
  *Erste echte Twitch-Meldung:* ein Abo um 16:12:55, vier Sekunden
  später die Ziel-Meldung; in der Stream-Datei steht das Abo mit
  16:12, auf die Minute, wie vorgesehen.
  *OBS-Sammlung:* `Streamwerk.json` wurde beim Beenden gespeichert,
  beide Chat-Quellen stehen dort auf `rosidev`. In der unbenutzten
  Sammlung `Neuer_Versuch.json` steht der alte Name noch einmal.
  *Nebenbefund:* Die Chat-Quellen schreiben bei jedem Laden Fehler
  „unauthenticated" ins OBS-Protokoll (Twitchs Seite fragt Dinge ab,
  die nur angemeldet gehen). Der Chat lief trotzdem, Annahme: harmlos.
  **Nicht geprüft:** ob der Alert zum Abo im Bild und im Ton richtig
  und nur einmal kam · die Quelle `Chat` in Zocken und Dev · die Last
  neben dem Spiel als Zahl aus OBS' Statistik-Fenster (die drei Zahlen
  oben sind die Summe über den ganzen Stream). Alle drei sind Isors
  Blick aus dem Stream.
- 2026-12-24 — **Alert zur ersten echten Twitch-Meldung: einmal, mit
  Bild und Ton.** Isors Antwort nach dem Stream auf die Frage zum Abo
  von 16:12. Twitchs eigene Alert-Quelle war in allen fünf Szenen
  ausgeblendet. Der Verdacht auf einen doppelten Alert-Ton aus
  Version 3.5 hat sich bei dieser einen Meldung nicht gezeigt.
  **Nicht geprüft:** Follow, Cheer und Raid als echte Meldung.
- 2026-12-26 — **Werkstatt-Monitor, erste Fassung mit der Karte.**
  Erster Baustein des Teams-Laufs (DECISIONS dieser Schicht →
  „2026-12-26 — Test: Agenten-Teams bauen Streamwerk, Isor schaut live
  zu"). Neu: `SourceMap.cs`, `HubWorkshop.cs`, `werkstatt.html`,
  `overlay\app\workshop`, `tools\werkstatt_melden.py`, Anschluss in
  `HubHost.cs`. Prüfung ohne Korrekturrunde bestanden, Bau mit 0
  Warnungen, rund 36 Minuten, 3 Agenten.
- 2026-12-27 — **Werkstatt-Monitor, das Büro.** Zweiter Baustein, 12
  Agenten, rund 2,8 Mio. Token. Neu: `WorkshopOffice.cs` und
  `overlay\app\workshop\office`; zwei Symbole in `core.js`. Die erste
  Prüfung hielt an: Der Benutzername kam über Pfade in anderer
  Schreibweise ins Bild. Behoben, nach der Korrektur bestanden beide
  Prüfer ohne sperrenden Fund. Bau mit 0 Warnungen, Dauerlauf von 12
  Minuten mit 11 Figuren ohne Fehler. Die Zuschau-Zentrale auf Port
  5511 zeigt das Büro seit dem Morgen, per Bildschirmfoto geprüft.
  **Offen:** Isors Blick · nichts davon liegt in `app` oder in einem
  Release.
  *Kleine Funde, nicht behoben:* ein bestimmtes Sonderzeichen (U+FFFE)
  im Namen ergibt Fehler 500 statt 400 · Namen wie „Design-0" liest die
  Seite anders als die Zentrale · nach 100 Meldungen in 2 Sekunden
  braucht das Bild 60 bis 90 Sekunden bis zum richtigen Stand · Schilder
  verdecken sich im Gedränge kurz. Rund siebeneinhalb Stunden des Laufs
  waren Stillstand (`Kern/STOERUNGEN.md`, 2026-12-26).
- 2026-12-27 — **Eigener Chat gebaut und geprüft, Version 3.6.** Dritter
  Baustein des Teams-Laufs, 9 Agenten, 47 Minuten, rund 2,1 Mio. Token
  (DECISIONS dieser Schicht → „2026-12-27 — Eigener Chat statt Twitchs
  Chat-Seite"). Neu: `HubChat.cs`, `ChatLine.cs`, `chat.html`,
  `chat.css`, `chat.js`, im Fenster der Reiter „Chat im Bild" mit
  Vorschau und Test-Knöpfen. Beide Prüfer ohne sperrenden Fund, keine
  Korrekturrunde, Bau mit 0 Warnungen. Gemessen: Eine gelöschte Zeile
  ist nach höchstens 1,6 ms an die Seite gemeldet, 300 Zeilen in 4,7 s
  ergeben 11 Nachrichten. Mit ausgeschaltetem Rahmen sehen HUD und
  Szenen Pixel für Pixel aus wie vorher. Zwei Bilder davon hat Claude
  selbst angesehen, HUD und Fenster.
  **Nicht geprüft:** echte Zeilen und echte Löschungen von Twitch ·
  alles in OBS · ob ein eigenes Emote als Bild lädt.
  *Kleine Funde, nicht behoben:* Eine Zeile nur aus unsichtbaren Zeichen
  erscheint als leerer Eintrag · bei einem abgelehnten Bot-Namen wird die
  Kopfzeile der Karte eng.
- 2026-12-27 — **Teams-Lauf auf Isors Wunsch angehalten, Baustein 4
  ohne Prüfung.** Isors Grund: kein Überblick mehr, und die Uni geht
  vor. Fertig und geprüft sind drei von fünf Bausteinen (Monitor, Büro,
  Chat). Baustein 4 „Verlässlich verbunden" (Version 3.7) ist gebaut:
  Start ohne Netz, neu anmelden im Fenster ohne Neustart, Leitung zu
  Twitch verbindet sich selbst wieder. Der Entwickler meldet 438 Proben
  ohne Fehler, alle nur gegen ein nachgebautes Twitch. Angehalten wurde
  während der Zusammenführung. Der Stand baut mit 0 Warnungen, das hat
  Claude nach dem Anhalten selbst geprüft.
  **Nicht geschehen:** die Zusammenführung zu Ende · beide neutralen
  Prüfer · ein Start mit der echten Anmeldung · ein Blick ins echte
  Programmfenster · Baustein 5.
  *Aufgehoben:* Plan, Berichte, nachgebautes Twitch und Proben liegen in
  den Sitzungsnotizen der App
  (`side-session-notes\local_1e1b322f-…\streamwerk-baustein-4`).
